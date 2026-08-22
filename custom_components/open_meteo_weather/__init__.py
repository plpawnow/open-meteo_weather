from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from .const import DOMAIN
from .coordinator import OpenMeteoCoordinator
PLATFORMS=["sensor","weather","binary_sensor"]
async def async_setup_entry(hass:HomeAssistant,entry:ConfigEntry)->bool:
 coordinator=OpenMeteoCoordinator(hass,entry); await coordinator.async_config_entry_first_refresh(); hass.data.setdefault(DOMAIN,{})[entry.entry_id]=coordinator
 await hass.config_entries.async_forward_entry_setups(entry,PLATFORMS); entry.async_on_unload(entry.add_update_listener(_reload)); return True
async def async_unload_entry(hass,entry):
 ok=await hass.config_entries.async_unload_platforms(entry,PLATFORMS)
 if ok:hass.data[DOMAIN].pop(entry.entry_id)
 return ok
async def _reload(hass,entry):await hass.config_entries.async_reload(entry.entry_id)
