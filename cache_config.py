"""
Cache configuration utilities for EduPage Dashboard.

This module provides different cache backends for development and production.
"""

import os

def get_cache_config():
    """
    Get appropriate cache configuration based on environment.
    
    For development: Uses in-memory cache
    For production: Uses Redis if available, falls back to in-memory
    """
    
    if os.getenv('DEBUG', 'True') == 'True':
        # Development: Simple in-memory cache
        return {
            'default': {
                'BACKEND': 'django.core.cache.backends.locmem.LocMemCache',
                'LOCATION': 'unique-snowflake',
                'TIMEOUT': 600,  # 10 minutes
            }
        }
    else:
        # Production: Try Redis, fallback to in-memory
        redis_url = os.getenv('REDIS_URL')
        
        if redis_url:
            # Redis is available
            return {
                'default': {
                    'BACKEND': 'django_redis.cache.RedisCache',
                    'LOCATION': redis_url,
                    'OPTIONS': {
                        'CLIENT_CLASS': 'django_redis.client.DefaultClient',
                    },
                    'TIMEOUT': 600,  # 10 minutes
                }
            }
        else:
            # Fallback to in-memory cache
            return {
                'default': {
                    'BACKEND': 'django.core.cache.backends.locmem.LocMemCache',
                    'LOCATION': 'unique-snowflake',
                    'TIMEOUT': 600,
                }
            }
