from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from .const import DOMAIN
class OpenMeteoEntity(CoordinatorEntity):
 _attr_has_entity_name=True
 def __init__(self,c,e):
  super().__init__(c); self.entry=e; self._attr_device_info=DeviceInfo(identifiers={(DOMAIN,e.entry_id)},name=e.title,manufacturer="Open-Meteo",model="Weather Forecast API",configuration_url="https://open-meteo.com/en/docs")
