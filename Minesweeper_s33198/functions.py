from typing import Any, Callable


def check_bounds(func):
    def wrapper(self, x, y, *args, **kwargs):
        if( 0 <= x < self.size and 0 <= y < self.size and not self.bombs_array[x][y]):
            return func(self, x, y, *args, **kwargs)
        return None
    return wrapper

def check_tkinter_bounds(func: object) -> Callable[..., Any | None]:
    def wrapper(self, x, y, *args, **kwargs):
        if 0 <= x < self.size and 0 <= y < self.size and not self.bombs_array[x][y] and not self.showed_tab[x][y]:
            return func(self, x, y, *args, **kwargs)
        return None
    return wrapper

def Is_Game_Over(func):
    def wrapper(self, *args, **kwargs):
        if(self.tab.end):
            return None
        else:
            return func(self, *args, **kwargs)
    return wrapper


