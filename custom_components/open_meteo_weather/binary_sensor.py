from homeassistant.components.binary_sensor import BinarySensorEntity,BinarySensorDeviceClass
from homeassistant.const import EntityCategory
from .const import DOMAIN
from .entity import OpenMeteoEntity
async def async_setup_entry(hass,entry,add):add([Daylight(hass.data[DOMAIN][entry.entry_id],entry),ApiProblem(hass.data[DOMAIN][entry.entry_id],entry)])
class Daylight(OpenMeteoEntity,BinarySensorEntity):
 _attr_translation_key="daylight";_attr_icon="mdi:weather-sunny"
 def __init__(self,c,e):super().__init__(c,e);self._attr_unique_id=f"{e.entry_id}_daylight"
 @property
 def is_on(self):return self.coordinator.data.get("current",{}).get("is_day")==1
class ApiProblem(OpenMeteoEntity,BinarySensorEntity):
 _attr_translation_key="api_problem";_attr_device_class=BinarySensorDeviceClass.PROBLEM;_attr_entity_category=EntityCategory.DIAGNOSTIC
 def __init__(self,c,e):super().__init__(c,e);self._attr_unique_id=f"{e.entry_id}_api_problem"
 @property
 def is_on(self):return self.coordinator.using_stale_data or not self.coordinator.last_update_success
 @property
 def extra_state_attributes(self):return {"connected":self.coordinator.last_update_success,"using_stale_data":self.coordinator.using_stale_data,"last_success":self.coordinator.last_success,"last_error":self.coordinator.last_error,"response_time_ms":self.coordinator.response_time_ms}
