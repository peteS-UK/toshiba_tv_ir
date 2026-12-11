"""Media player platform for the Toshiba TV IR integration."""

from __future__ import annotations

import probatio
from homeassistant import config_entries, core
from homeassistant.components.media_player import MediaPlayerEntity
from homeassistant.components.media_player.const import (
    MediaPlayerDeviceClass,
    MediaPlayerEntityFeature,
    MediaPlayerState,
)
from homeassistant.const import CONF_NAME
from homeassistant.helpers import config_validation as cv
from homeassistant.helpers import entity_platform
from homeassistant.helpers.device_registry import DeviceInfo

from .const import DOMAIN, MANUFACTURER, MODEL, SERVICE_SEND_COMMAND

SUPPORT = (
    MediaPlayerEntityFeature.TURN_ON
    | MediaPlayerEntityFeature.TURN_OFF
    | MediaPlayerEntityFeature.VOLUME_STEP
    | MediaPlayerEntityFeature.VOLUME_MUTE
)


async def async_setup_entry(
    hass: core.HomeAssistant,
    config_entry: config_entries.ConfigEntry,
    async_add_entities,
) -> None:
    async_add_entities(
        [
            Device(
                config_entry.data[CONF_NAME],
                config_entry.runtime_data,
            )
        ]
    )

    platform = entity_platform.async_get_current_platform()
    platform.async_register_entity_service(
        SERVICE_SEND_COMMAND,
        {
            probatio.Required("command"): cv.string,
        },
        Device.send_command.__name__,
    )


class Device(MediaPlayerEntity):
    """Represent a Toshiba TV controlled over infrared."""

    _attr_assumed_state = True
    _attr_device_class = MediaPlayerDeviceClass.TV
    _attr_has_entity_name = True
    _attr_name = None
    _attr_should_poll = False
    _attr_supported_features = SUPPORT

    def __init__(self, name, remote):
        self._attr_state = MediaPlayerState.OFF
        self._attr_is_volume_muted = False
        self._attr_unique_id = f"{DOMAIN}_" + name.replace(" ", "_").replace(
            "-", "_"
        ).replace(":", "_")
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, str(self._attr_unique_id))},
            name=name,
            manufacturer=MANUFACTURER,
            model=MODEL,
        )
        self._remote = remote

    async def send_command(self, command):
        await self._send_remote_command(command)

    async def _send_remote_command(self, command):
        await self._remote.send(command, self._context)

    async def async_turn_on(self) -> None:
        """Turn the TV on (the remote has a single power toggle)."""
        await self._send_remote_command("power")
        self._attr_state = MediaPlayerState.ON
        self.async_schedule_update_ha_state()

    async def async_turn_off(self) -> None:
        """Turn the TV off (the remote has a single power toggle)."""
        await self._send_remote_command("power")
        self._attr_state = MediaPlayerState.OFF
        self.async_schedule_update_ha_state()

    async def async_volume_up(self) -> None:
        """Send volume up command."""
        await self._send_remote_command("volumeup")

    async def async_volume_down(self) -> None:
        """Send volume down command."""
        await self._send_remote_command("volumedown")

    async def async_mute_volume(self, mute: bool) -> None:
        """Send mute command (the remote has a single mute toggle)."""
        await self._send_remote_command("mute")
        self._attr_is_volume_muted = mute
        self.async_schedule_update_ha_state()
