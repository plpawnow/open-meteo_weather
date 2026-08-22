from homeassistant.components.binary_sensor import BinarySensorEntity,BinarySensorDeviceClass
from homeassistant.const import EntityCategory
from .const import DOMAIN,CONF_MODEL,MODELS
from .entity import Entity
async def async_setup_entry(hass,entry,add):c=hass.data[DOMAIN][entry.entry_id];add([Daylight(c,entry),Problem(c,entry)])
class Daylight(Entity,BinarySensorEntity):
 _attr_name="Daylight";_attr_icon="mdi:weather-sunny"
 def __init__(self,c,e):super().__init__(c,e);self._attr_unique_id=f"{e.entry_id}_daylight"
 @property
 def is_on(self):return self.coordinator.value("is_day")==1
class Problem(Entity,BinarySensorEntity):
 _attr_name="API Problem";_attr_icon="mdi:api";_attr_device_class=BinarySensorDeviceClass.PROBLEM;_attr_entity_category=EntityCategory.DIAGNOSTIC
 def __init__(self,c,e):super().__init__(c,e);self._attr_unique_id=f"{e.entry_id}_api_problem"
 @property
 def is_on(self):return self.coordinator.using_stale_data or not self.coordinator.last_update_success
 @property
 def extra_state_attributes(self):return {"api_connected":self.coordinator.last_update_success,"using_stale_data":self.coordinator.using_stale_data,"last_success":self.coordinator.last_success,"last_error":self.coordinator.last_error,"response_time_ms":self.coordinator.response_time_ms,"cache_saved_at":self.coordinator.cache_saved_at,"weather_model":MODELS.get(self.entry.options.get(CONF_MODEL,self.entry.data.get(CONF_MODEL,"auto")),"Automatic / Best Match")}
