"""The Toshiba TV IR component."""

from homeassistant import config_entries, core
from homeassistant.const import Platform

from .const import CONF_INFRARED_ENTITY_ID
from .remote import TvRemote

PLATFORMS = [Platform.MEDIA_PLAYER]


async def async_setup_entry(
    hass: core.HomeAssistant, entry: config_entries.ConfigEntry
) -> bool:
    """Set up platform from a ConfigEntry."""
    data = {**entry.data, **entry.options}
    entry.runtime_data = TvRemote(hass, data.get(CONF_INFRARED_ENTITY_ID))
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)

    return True


async def async_unload_entry(
    hass: core.HomeAssistant, entry: config_entries.ConfigEntry
) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
