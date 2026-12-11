"""Toshiba TV infrared commands."""

from .codes.toshiba.ct_90326 import ToshibaCT90326Code as Code

# Command names are the lower-cased remote key names without the KEY_ prefix.
COMMANDS = {code.name.removeprefix("KEY_").lower(): code.to_command() for code in Code}
