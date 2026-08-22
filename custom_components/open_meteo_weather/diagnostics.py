from homeassistant.components.diagnostics import async_redact_data
from .const import DOMAIN
async def async_get_config_entry_diagnostics(hass,entry):
 c=hass.data[DOMAIN][entry.entry_id]
 return {"config":async_redact_data({**entry.data,**entry.options},{"latitude","longitude"}),"status":{"last_success":c.last_success,"last_error":c.last_error,"response_time_ms":c.response_time_ms,"using_stale_data":c.using_stale_data,"cache_saved_at":c.cache_saved_at},"api_metadata":{k:c.data.get(k) for k in ("elevation","generationtime_ms","utc_offset_seconds","timezone","timezone_abbreviation")}}
