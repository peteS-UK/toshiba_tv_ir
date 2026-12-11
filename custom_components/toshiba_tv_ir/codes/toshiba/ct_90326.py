"""Infrared codes for the Toshiba CT-90326 TV remote (NEC, device 64)."""

from enum import Enum, unique

from infrared_protocols.commands import Command
from infrared_protocols.commands.nec import NECCommand

TV_ADDRESS = 64


@unique
class ToshibaCT90326Code(Enum):
    """Commands for the Toshiba CT-90326 remote."""

    KEY_0 = 0
    KEY_1 = 1
    KEY_2 = 2
    KEY_3 = 3
    KEY_4 = 4
    KEY_5 = 5
    KEY_6 = 6
    KEY_7 = 7
    KEY_8 = 8
    KEY_9 = 9
    KEY_SUBTITLE = 12
    KEY_MUTE = 16
    KEY_POWER = 18
    KEY_CYCLEWINDOWS = 20
    KEY_TIME = 21
    KEY_INFO = 22
    KEY_TEXT = 23
    KEY_UP = 25
    KEY_VOLUMEUP = 26
    KEY_CHANNELUP = 27
    KEY_DOWN = 29
    KEY_VOLUMEDOWN = 30
    KEY_CHANNELDOWN = 31
    KEY_OK = 33
    KEY_RIGHT = 64
    KEY_LEFT = 66
    KEY_EXIT = 67
    KEY_EPG = 69
    KEY_RED = 72
    KEY_GREEN = 73
    KEY_YELLOW = 74
    KEY_BLUE = 75
    KEY_MENU = 91
    KEY_BACK = 100

    def to_command(self, repeat_count: int = 0) -> Command:
        """Build the infrared command."""
        return NECCommand(
            address=TV_ADDRESS,
            command=self.value,
            repeat_count=repeat_count,
        )
