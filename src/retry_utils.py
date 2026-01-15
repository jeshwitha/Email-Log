"""
Retry logic utilities for API failures
"""
import time
from functools import wraps
from googleapiclient.errors import HttpError


def retry_on_failure(max_attempts=3, delay=2, backoff=2):
    """
    Decorator to retry function on failure with exponential backoff
    
    Args:
        max_attempts: Maximum number of retry attempts
        delay: Initial delay between retries (seconds)
        backoff: Multiplier for delay after each retry
    
    Returns:
        Decorated function with retry logic
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            attempt = 1
            current_delay = delay
            
            while attempt <= max_attempts:
                try:
                    return func(*args, **kwargs)
                except HttpError as e:
                    if attempt == max_attempts:
                        print(f"Failed after {max_attempts} attempts: {e}")
                        raise
                    
                    # Check if error is retryable (5xx errors or rate limits)
                    status_code = e.resp.status
                    if status_code >= 500 or status_code == 429:
                        print(f"Attempt {attempt}/{max_attempts} failed: {e}")
                        print(f"Retrying in {current_delay} seconds...")
                        time.sleep(current_delay)
                        current_delay *= backoff
                        attempt += 1
                    else:
                        # Non-retryable error
                        raise
                except Exception as e:
                    if attempt == max_attempts:
                        print(f"Failed after {max_attempts} attempts: {e}")
                        raise
                    
                    print(f"Attempt {attempt}/{max_attempts} failed: {e}")
                    print(f"Retrying in {current_delay} seconds...")
                    time.sleep(current_delay)
                    current_delay *= backoff
                    attempt += 1
            
            return None
        
        return wrapper
    return decorator
