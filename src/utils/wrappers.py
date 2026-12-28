"""Within this document the wrap functions used to turn features on and or off have been stored"""

import time

def capslock(func):
    """Decorator which casts the string output of a function into all caps"""
    def wrapper(self, *args, **kwargs):
        if self._caps:
            return func(self, *args, **kwargs).upper()
        else:
            return func(self, *args, **kwargs)
    return wrapper
    
def sleeper(func):
    """Decorator which delays the execution of a function by a second when triggered"""
    def wrapper(self, *args, **kwargs):
        if self._delay:
            time.sleep(1)
        return func(self, *args, **kwargs)
    return wrapper