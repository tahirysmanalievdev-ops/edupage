import logging
from django.http import JsonResponse, HttpResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from django.core.cache import cache
from django.template.loader import render_to_string
from .edupage_utils import EduPageManager

logger = logging.getLogger(__name__)


@require_http_methods(['GET'])
def dashboard(request):
    """Render the main dashboard page."""
    return HttpResponse(render_to_string('dashboard/index.html'))


@require_http_methods(['GET'])
@csrf_exempt
def get_timetable(request):
    """
    API endpoint to fetch the user's timetable for the next 7 days.
    Results are cached for 10 minutes.
    """
    cache_key = 'edupage_timetable'
    cached_data = cache.get(cache_key)

    if cached_data:
        return JsonResponse({
            'status': 'success',
            'data': cached_data,
            'cached': True,
        })

    try:
        manager = EduPageManager.get_instance()
        timetable_data = manager.get_timetable(days=7)

        # Cache the result
        cache.set(cache_key, timetable_data, 600)  # 10 minutes

        return JsonResponse({
            'status': 'success',
            'data': timetable_data,
            'cached': False,
        })

    except ValueError as e:
        error_msg = str(e)
        logger.error(f'Timetable ValueError: {error_msg}')
        return JsonResponse({
            'status': 'error',
            'message': f'Configuration error: {error_msg}',
            'type': 'missing_credentials',
            'hint': 'Please check your .env file has valid EDU_USER, EDU_PASS, and EDU_SUBDOMAIN',
        }, status=400)
    except Exception as e:
        error_msg = str(e)
        logger.error(f'Timetable error: {error_msg}', exc_info=True)
        return JsonResponse({
            'status': 'error',
            'message': f'Failed to fetch timetable: {error_msg}',
            'type': 'unknown_error',
        }, status=500)


@require_http_methods(['GET'])
@csrf_exempt
def get_homework(request):
    """
    API endpoint to fetch homework assignments for the whole week.
    Results are cached for 10 minutes.
    """
    cache_key = 'edupage_homework'
    cached_data = cache.get(cache_key)

    if cached_data:
        return JsonResponse({
            'status': 'success',
            'data': cached_data,
            'cached': True,
        })

    try:
        manager = EduPageManager.get_instance()
        homework_data = manager.get_homework(tomorrow_only=False)

        # Cache the result
        cache.set(cache_key, homework_data, 600)  # 10 minutes

        return JsonResponse({
            'status': 'success',
            'data': homework_data,
            'cached': False,
        })

    except ValueError as e:
        error_msg = str(e)
        logger.error(f'Homework ValueError: {error_msg}')
        return JsonResponse({
            'status': 'error',
            'message': f'Configuration error: {error_msg}',
            'type': 'missing_credentials',
            'hint': 'Please check your .env file has valid EDU_USER, EDU_PASS, and EDU_SUBDOMAIN',
        }, status=400)
    except Exception as e:
        error_msg = str(e)
        logger.error(f'Homework error: {error_msg}', exc_info=True)
        return JsonResponse({
            'status': 'error',
            'message': f'Failed to fetch homework: {error_msg}',
            'type': 'unknown_error',
        }, status=500)


@require_http_methods(['POST'])
@csrf_exempt
def refresh_cache(request):
    """
    Endpoint to manually refresh the cache.
    Clears cached data so fresh data is fetched on next request.
    """
    try:
        cache.delete('edupage_timetable')
        cache.delete('edupage_homework')
        cache.delete('edupage_grades')
        return JsonResponse({
            'status': 'success',
            'message': 'Cache refreshed successfully',
        })
    except Exception as e:
        logger.error(f'Error refreshing cache: {str(e)}')
        return JsonResponse({
            'status': 'error',
            'message': 'Failed to refresh cache',
        }, status=500)


@require_http_methods(['GET'])
@csrf_exempt
def get_grades(request):
    """
    API endpoint to fetch student grades organized by subject.
    Results are cached for 30 minutes (grades change less frequently).
    """
    cache_key = 'edupage_grades'
    cached_data = cache.get(cache_key)

    if cached_data:
        return JsonResponse({
            'status': 'success',
            'data': cached_data,
            'cached': True,
        })

    try:
        manager = EduPageManager.get_instance()
        grades_data = manager.get_grades()

        # Cache the result longer - grades don't change as frequently
        cache.set(cache_key, grades_data, 1800)  # 30 minutes

        return JsonResponse({
            'status': 'success',
            'data': grades_data,
            'cached': False,
        })

    except ValueError as e:
        error_msg = str(e)
        logger.error(f'Grades ValueError: {error_msg}')
        return JsonResponse({
            'status': 'error',
            'message': f'Configuration error: {error_msg}',
            'type': 'missing_credentials',
            'hint': 'Please check your .env file has valid EDU_USER, EDU_PASS, and EDU_SUBDOMAIN',
        }, status=400)
    except Exception as e:
        error_msg = str(e)
        logger.error(f'Grades error: {error_msg}', exc_info=True)
        return JsonResponse({
            'status': 'error',
            'message': f'Failed to fetch grades: {error_msg}',
            'type': 'unknown_error',
        }, status=500)



