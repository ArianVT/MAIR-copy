"""Within this document the classes used to colour the CLI output are stored"""

from enum import Enum
from typing import NamedTuple
from dataclasses import dataclass

reset_color = "\033[0m"

class RGB_Color(NamedTuple):
    """Used to generate rgb colours in the CLI output"""
    red: int
    green: int
    blue: int

class Foreground_Color(Enum):
    """Used to generate the foreground color"""
    black   = 30
    red     = 31
    green   = 32
    yellow  = 33
    blue    = 34
    magenta = 35
    cyan    = 36
    white   = 37
    bright_black    = 90
    bright_red      = 91
    bright_green    = 92
    bright_yellow   = 93
    bright_blue     = 94
    bright_magenta  = 95
    bright_cyan     = 96
    bright_white    = 97

class Background_Color(Enum):
    """Used to generate the background color"""
    black   = 40
    red     = 41
    green   = 42
    yellow  = 43
    blue    = 44
    magenta = 45
    cyan    = 46
    white   = 47
    bright_black    = 100
    bright_red      = 101
    bright_green    = 102
    bright_yellow   = 103
    bright_blue     = 104
    bright_magenta  = 105
    bright_cyan     = 106
    bright_white    = 107

class Font_Effects(Enum):
    """Used to add effects to the CLI output"""
    bold        = 1
    italic      = 3
    underline   = 4

@dataclass
class CLI_Color:
    """Dataclass used to generate font and background colours."""
    foreground_color: Foreground_Color | RGB_Color = None
    background_color: Background_Color | RGB_Color = None
    font_effect: Font_Effects = None

    def _get_foreground_color_code(self) -> str:
        if self.foreground_color is None:
            return ""
        elif type(self.foreground_color) == Foreground_Color:
            return str(self.foreground_color.value)
        else:
            return "38;2;" + str(self.foreground_color.red) + ";" \
                + str(self.foreground_color.green) + ";" \
                + str(self.foreground_color.blue)
    
    def _get_background_color_code(self) -> str:
        if self.background_color is None:
            return ""
        elif type(self.background_color) == Background_Color:
            return str(self.background_color.value)
        else:
            return "48;2;" + str(self.background_color.red) + ";" \
                + str(self.background_color.green) + ";" \
                + str(self.background_color.blue)

    def color(self) -> str:
        """Generates the colour code for the CLI."""
        color_code = "\033["
        color_code += str(self.font_effect.value) if self.font_effect is not None else ""
        color_code += ';' if self.font_effect is not None and self.foreground_color is not None else ""
        color_code += self._get_foreground_color_code()
        color_code += ';' if self.foreground_color is not None and self.background_color is not None else ""
        color_code += self._get_background_color_code()
        color_code += "m"
        return color_code