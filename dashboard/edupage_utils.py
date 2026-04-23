"""
EduPage API utilities and helper functions.

This module encapsulates all EduPage API interactions.
"""

import os
import logging
from datetime import datetime, timedelta
from typing import Optional, List, Dict, Any
from edupage_api import Edupage
from edupage_api.timeline import EventType

logger = logging.getLogger(__name__)


class EduPageManager:
    """Manager class for EduPage API interactions."""

    _instance: Optional['EduPageManager'] = None
    _edupage: Optional[Edupage] = None

    def __new__(cls):
        """Singleton pattern - only one instance."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    @classmethod
    def get_instance(cls) -> 'EduPageManager':
        """Get or create the EduPageManager instance."""
        return cls()

    def authenticate(self) -> Edupage:
        """
        Authenticate with EduPage using environment variables.
        
        Returns:
            Edupage: Authenticated EduPage instance
            
        Raises:
            ValueError: If credentials are missing or authentication fails
        """
        if self._edupage is not None:
            return self._edupage

        try:
            username = os.getenv('EDU_USER')
            password = os.getenv('EDU_PASS')
            subdomain = os.getenv('EDU_SUBDOMAIN')

            if not all([username, password, subdomain]):
                missing = []
                if not username:
                    missing.append('EDU_USER')
                if not password:
                    missing.append('EDU_PASS')
                if not subdomain:
                    missing.append('EDU_SUBDOMAIN')
                raise ValueError(f'Missing credentials: {", ".join(missing)}')

            edupage = Edupage()
            edupage.login_auto(username, password)
            
            self._edupage = edupage
            logger.info('Successfully authenticated with EduPage')
            return edupage

        except ValueError as e:
            logger.error(f'Authentication error: {str(e)}')
            raise
        except Exception as e:
            logger.error(f'EduPage authentication failed: {str(e)}')
            raise ValueError(f'Failed to authenticate with EduPage: {str(e)}')

    def get_timetable(self, days: int = 7) -> List[Dict[str, Any]]:
        """
        Get timetable for the next N days.
        
        Args:
            days: Number of days to fetch (default: 7)
            
        Returns:
            List of dictionaries with timetable data
        """
        try:
            edupage = self.authenticate()
            timetable_data = []

            today = datetime.now().date()
            
            for day_offset in range(days):
                date = today + timedelta(days=day_offset)
                try:
                    lessons = edupage.get_my_timetable(date)
                    day_lessons = [self._format_lesson(lesson) for lesson in lessons]

                    timetable_data.append({
                        'date': str(date),
                        'day_name': date.strftime('%A'),
                        'lessons': day_lessons,
                    })
                except Exception as e:
                    logger.warning(f'Error fetching timetable for {date}: {str(e)}')
                    timetable_data.append({
                        'date': str(date),
                        'day_name': date.strftime('%A'),
                        'lessons': [],
                        'error': 'Could not fetch lessons',
                    })

            return timetable_data

        except Exception as e:
            logger.error(f'Error in get_timetable: {str(e)}')
            raise

    def get_homework(self, tomorrow_only: bool = False) -> List[Dict[str, Any]]:
        """
        Get homework assignments from last 30 days.
        
        Args:
            tomorrow_only: If True, only return homework due tomorrow. If False, get all homework.
            
        Returns:
            List of dictionaries with homework data
        """
        try:
            edupage = self.authenticate()
            notifications = edupage.get_notifications()

            # Filter for homework notifications
            homework_list = list(filter(
                lambda x: x.event_type == EventType.HOMEWORK,
                notifications
            ))

            # Filter by timestamp: only keep homework from last 30 days
            cutoff_date = datetime.now() - timedelta(days=3)
            filtered_homework = []
            
            for hw in homework_list:
                try:
                    # Check if timestamp is within last 30 days
                    if hasattr(hw, 'timestamp') and hw.timestamp:
                        hw_time = hw.timestamp if isinstance(hw.timestamp, datetime) else datetime.fromisoformat(str(hw.timestamp).replace('Z', '+00:00'))
                        if hw_time >= cutoff_date:
                            filtered_homework.append(hw)
                    else:
                        # If no timestamp, include it to be safe
                        filtered_homework.append(hw)
                except Exception as e:
                    logger.warning(f'Error filtering homework by timestamp: {str(e)}')
                    # Include on parse error to be safe
                    filtered_homework.append(hw)

            homework_data = []
            tomorrow_date = (datetime.now() + timedelta(days=1)).date()

            for hw in filtered_homework:
                try:
                    hw_dict = self._parse_homework(hw)
                    
                    if tomorrow_only:
                        # Compare as date objects
                        due_date_str = hw_dict.get('due_date')
                        if due_date_str:
                            try:
                                due_date_obj = datetime.strptime(due_date_str, '%Y-%m-%d').date()
                                if due_date_obj == tomorrow_date:
                                    hw_dict['is_due_tomorrow'] = True
                                    homework_data.append(hw_dict)
                            except ValueError:
                                pass
                    else:
                        # Include all homework, sorted by due date
                        homework_data.append(hw_dict)
                        
                except Exception as e:
                    logger.warning(f'Error parsing homework: {str(e)}')
                    continue

            # Sort by due date if not filtering
            if not tomorrow_only:
                homework_data.sort(key=lambda x: x.get('due_date') or '9999-12-31')

            return homework_data

        except Exception as e:
            logger.error(f'Error in get_homework: {str(e)}')
            raise

    @staticmethod
    def _format_lesson(lesson) -> Dict[str, Any]:
        """
        Format a lesson object into a clean dictionary.
        
        Args:
            lesson: Lesson object from EduPage API
            
        Returns:
            Formatted lesson dictionary
        """
        try:
            return {
                'period': lesson.period,
                'subject': lesson.subject.name if lesson.subject else 'Unknown Subject',
                'teacher': lesson.teachers[0].name if lesson.teachers else 'No Teacher',
                'classroom': lesson.classrooms[0].name if lesson.classrooms else 'Unknown',
                'start_time': str(lesson.start_time) if hasattr(lesson, 'start_time') else '',
                'end_time': str(lesson.end_time) if hasattr(lesson, 'end_time') else '',
            }
        except Exception as e:
            logger.warning(f'Error formatting lesson: {str(e)}')
            return {
                'period': 'Unknown',
                'subject': 'Unknown Subject',
                'teacher': 'No Teacher',
                'classroom': 'Unknown',
                'start_time': '',
                'end_time': '',
            }

    @staticmethod
    def _parse_homework(hw) -> Dict[str, Any]:
        """
        Parse homework notification object with proper field hierarchy.
        Priority: direct fields → hw.text → oldVals as fallback
        
        Args:
            hw: Homework notification object from EduPage API
            
        Returns:
            Parsed homework dictionary
        """
        try:
            # Initialize defaults
            hw_title = None
            due_date = None
            
            # Try to get title: prefer direct fields first
            if hasattr(hw, 'title') and hw.title:
                hw_title = hw.title
            # Fallback to hw.text
            elif hasattr(hw, 'text') and hw.text:
                hw_title = hw.text
            # Last resort: oldVals
            else:
                additional_data = hw.additional_data if hasattr(hw, 'additional_data') else None
                if additional_data and isinstance(additional_data, dict):
                    old_vals = additional_data.get('oldVals')
                    if old_vals and isinstance(old_vals, dict):
                        hw_title = old_vals.get('title')
            
            # Default title if nothing found
            if not hw_title:
                hw_title = 'Untitled Homework'
            
            # Clean up title
            if isinstance(hw_title, str):
                hw_title = hw_title.replace('\n', ' ').strip()
            else:
                hw_title = str(hw_title).replace('\n', ' ').strip()
            
            # Try to get due date: prefer direct fields first
            if hasattr(hw, 'due_date') and hw.due_date:
                try:
                    if isinstance(hw.due_date, str):
                        due_date = datetime.strptime(hw.due_date, '%Y-%m-%d')
                    elif isinstance(hw.due_date, datetime):
                        due_date = hw.due_date
                    else:
                        due_date = datetime.fromisoformat(str(hw.due_date))
                except Exception:
                    pass
            
            # Fallback to oldVals for due date
            if not due_date:
                additional_data = hw.additional_data if hasattr(hw, 'additional_data') else None
                if additional_data and isinstance(additional_data, dict):
                    old_vals = additional_data.get('oldVals')
                    if old_vals and isinstance(old_vals, dict):
                        due_date_str = old_vals.get('date')
                        if due_date_str:
                            try:
                                due_date = datetime.strptime(due_date_str, '%Y-%m-%d')
                            except (ValueError, TypeError):
                                pass
            
            # Get timestamp safely
            timestamp_str = None
            if hasattr(hw, 'timestamp') and hw.timestamp:
                try:
                    if isinstance(hw.timestamp, datetime):
                        timestamp_str = str(hw.timestamp)
                    else:
                        timestamp_str = str(hw.timestamp)
                except Exception:
                    pass
            
            return {
                'title': hw_title,
                'due_date': str(due_date.date()) if due_date else None,
                'timestamp': timestamp_str,
            }
        except Exception as e:
            logger.warning(f'Error parsing homework: {str(e)}')
            return {
                'title': 'Homework',
                'due_date': None,
                'timestamp': None,
            }

    def get_grades(self) -> List[Dict[str, Any]]:
        """
        Get grades organized by subject.
        
        Returns:
            List of subject dictionaries with grades
        """
        try:
            edupage = self.authenticate()
            raw = edupage.get_grades()

            cleaned = []
            for g in raw:
                if not hasattr(g, "grade_n") and not hasattr(g, "percent"):
                    continue
                cleaned.append(g)
            grades = cleaned

            # Organize grades by subject
            grades_by_subject = {}
            for grade in grades:
                subject_name = grade.subject_name or 'Unknown Subject'
                if subject_name not in grades_by_subject:
                    grades_by_subject[subject_name] = []
                
                grades_by_subject[subject_name].append(self._format_grade(grade))

            # Convert to list format
            result = []
            for subject_name in sorted(grades_by_subject.keys()):
                result.append({
                    'subject': subject_name,
                    'grades': grades_by_subject[subject_name],
                })

            return result

        except Exception as e:
            logger.error(f'Error in get_grades: {str(e)}')
            raise

    @staticmethod
    def _format_grade(grade) -> Dict[str, Any]:
        """
        Format a grade object into a clean dictionary.
        Handles None values and multiple grade formats safely.
        
        Args:
            grade: Grade object from EduPage API
            
        Returns:
            Formatted grade dictionary with safe JSON-serializable values
        """
        try:
            # Initialize safe defaults
            title = 'Unknown Grade'
            grade_value = 'N/A'
            grade_type = 'unknown'
            timestamp = None
            
            # Extract title safely
            if hasattr(grade, 'title') and grade.title:
                title = str(grade.title).strip()
            
            # Extract timestamp safely
            if hasattr(grade, 'date_time') and grade.date_time:
                try:
                    timestamp = str(grade.date_time)
                except Exception:
                    timestamp = None
            
            # Determine grade value and type - handle all None cases
            grade_n = getattr(grade, 'grade_n', None)
            max_points = getattr(grade, 'max_points', None)
            percent = getattr(grade, 'percent', None)
            
            # Safely convert numeric values
            try:
                grade_n = float(grade_n) if grade_n is not None else None
            except (ValueError, TypeError):
                grade_n = None
                
            try:
                max_points = float(max_points) if max_points is not None else None
            except (ValueError, TypeError):
                max_points = None
                
            try:
                percent = float(percent) if percent is not None else None
            except (ValueError, TypeError):
                percent = None
            
            # Determine grade format based on available data
            if max_points and max_points > 0 and grade_n is not None and max_points != 100:
                # Points-based grade (e.g., "8/10")
                grade_value = f"{grade_n:.1f}/{max_points:.0f}"
                grade_type = "points"
            elif percent is not None and percent >= 0:
                # Percentage-based grade (e.g., "85%")
                grade_value = f"{percent:.1f}%"
                grade_type = "percentage"
            elif grade_n is not None and grade_n > 0:
                # Numeric grade (e.g., "1", "2.5")
                grade_value = f"{grade_n:.1f}"
                grade_type = "numeric"
            else:
                # No valid grade data
                grade_value = 'N/A'
                grade_type = 'unknown'

            return {
                'title': title,
                'value': grade_value,
                'type': grade_type,
                'timestamp': timestamp,
            }
        except Exception as e:
            logger.warning(f'Error formatting grade: {str(e)}')
            # Return safe fallback with all non-None values
            return {
                'title': 'Unknown Grade',
                'value': 'N/A',
                'type': 'unknown',
                'timestamp': None,
            }

def safe_float(x):
    try:
        return float(x) if x is not None else None
    except:
        return None