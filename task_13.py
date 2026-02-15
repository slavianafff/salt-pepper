import time
from collections import OrderedDict

def cached(max_size=None, seconds=None):
    if not isinstance(max_size, int):
        max_size = None
    if not isinstance(seconds, (int, float)):
        seconds = None

    def decorator(func):
        cache = OrderedDict()

        def wrapper(*args, **kwargs):
            key = (args, tuple(sorted(kwargs.items())))
            now = time.time()

            if seconds is not None:
                expired = [k for k, (_, t) in cache.items() if now - t > seconds]
                for k in expired:
                    del cache[k]

            if key in cache:
                return cache[key][0]

            result = func(*args, **kwargs)
            cache[key] = (result, now)

            if max_size is not None and len(cache) > max_size:
                cache.popitem(last=False)

            return result
        return wrapper
    return decorator

@cached(max_size=3, seconds=10)
def slow_function(x):
    print(f"Вычисляю для {x}...")
    return x ** 2

print(slow_function(2))
print(slow_function(2))
time.sleep(15)
print(slow_function(2))