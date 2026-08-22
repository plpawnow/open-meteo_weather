from homeassistant.components.diagnostics import async_redact_data
from .const import DOMAIN
TO_REDACT={"latitude","longitude"}
async def async_get_config_entry_diagnostics(hass,entry):
 c=hass.data[DOMAIN][entry.entry_id]
 return {"config":async_redact_data({**entry.data,**entry.options},TO_REDACT),"status":{"last_success":c.last_success,"last_error":c.last_error,"response_time_ms":c.response_time_ms,"using_stale_data":c.using_stale_data,"last_update_success":c.last_update_success},"api_metadata":{k:c.data.get(k) for k in ("latitude","longitude","elevation","generationtime_ms","utc_offset_seconds","timezone","timezone_abbreviation")}}
