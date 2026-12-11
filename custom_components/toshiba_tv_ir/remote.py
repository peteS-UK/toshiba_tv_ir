"""Infrared command sender for a Toshiba TV entry."""

import asyncio

from homeassistant.components.infrared import async_send_command
from homeassistant.core import Context, HomeAssistant
from homeassistant.exceptions import ServiceValidationError

from .ir_codes import COMMANDS


class TvRemote:
    """Serialize infrared commands sent to the TV."""

    def __init__(self, hass: HomeAssistant, emitter: str | None) -> None:
        self.hass = hass
        self.emitter = emitter
        self._lock = asyncio.Lock()

    async def send(self, command: str, context: Context | None = None) -> None:
        if command not in COMMANDS:
            raise ServiceValidationError(f"Unknown command: {command}")
        if not self.emitter:
            raise ServiceValidationError("An infrared emitter is required")

        async with self._lock:
            await async_send_command(
                self.hass, self.emitter, COMMANDS[command], context=context
            )
