from dataclasses import dataclass
from datetime import datetime
from homeassistant.components.sensor import SensorEntity,SensorEntityDescription,SensorDeviceClass,SensorStateClass
from homeassistant.const import EntityCategory
from .const import *
from .entity import Entity
@dataclass(frozen=True,kw_only=True)
class D(SensorEntityDescription): convert:str|None=None
META={
"temperature_2m":("Temperature","°C",SensorDeviceClass.TEMPERATURE),"relative_humidity_2m":("Relative Humidity","%",SensorDeviceClass.HUMIDITY),"dew_point_2m":("Dew Point","°C",SensorDeviceClass.TEMPERATURE),"apparent_temperature":("Apparent Temperature","°C",SensorDeviceClass.TEMPERATURE),"precipitation_probability":("Precipitation Probability","%",None),"precipitation":("Precipitation","mm",SensorDeviceClass.PRECIPITATION),"rain":("Rain","mm",SensorDeviceClass.PRECIPITATION),"showers":("Showers","mm",SensorDeviceClass.PRECIPITATION),"snowfall":("Snowfall","cm",None),"pressure_msl":("Sea Level Pressure","hPa",SensorDeviceClass.ATMOSPHERIC_PRESSURE),"surface_pressure":("Surface Pressure","hPa",SensorDeviceClass.ATMOSPHERIC_PRESSURE),"cloud_cover":("Cloud Cover","%",None),"cloud_cover_low":("Low Cloud Cover","%",None),"cloud_cover_mid":("Mid Cloud Cover","%",None),"cloud_cover_high":("High Cloud Cover","%",None),"visibility":("Visibility","km",None),"wind_speed_10m":("Wind Speed at 10 m","km/h",SensorDeviceClass.WIND_SPEED),"wind_speed_80m":("Wind Speed at 80 m","km/h",SensorDeviceClass.WIND_SPEED),"wind_speed_120m":("Wind Speed at 120 m","km/h",SensorDeviceClass.WIND_SPEED),"wind_speed_180m":("Wind Speed at 180 m","km/h",SensorDeviceClass.WIND_SPEED),"wind_direction_10m":("Wind Direction at 10 m","°",None),"wind_direction_80m":("Wind Direction at 80 m","°",None),"wind_direction_120m":("Wind Direction at 120 m","°",None),"wind_direction_180m":("Wind Direction at 180 m","°",None),"wind_gusts_10m":("Wind Gusts","km/h",SensorDeviceClass.WIND_SPEED),"temperature_80m":("Temperature at 80 m","°C",SensorDeviceClass.TEMPERATURE),"temperature_120m":("Temperature at 120 m","°C",SensorDeviceClass.TEMPERATURE),"temperature_180m":("Temperature at 180 m","°C",SensorDeviceClass.TEMPERATURE),"uv_index":("UV Index",None,None),"uv_index_clear_sky":("Clear Sky UV Index",None,None),"sunshine_duration":("Sunshine Duration","s",SensorDeviceClass.DURATION),"shortwave_radiation":("Shortwave Radiation","W/m²",SensorDeviceClass.IRRADIANCE),"direct_radiation":("Direct Radiation","W/m²",SensorDeviceClass.IRRADIANCE),"diffuse_radiation":("Diffuse Radiation","W/m²",SensorDeviceClass.IRRADIANCE),"direct_normal_irradiance":("Direct Normal Irradiance","W/m²",SensorDeviceClass.IRRADIANCE),"global_tilted_irradiance":("Global Tilted Irradiance","W/m²",SensorDeviceClass.IRRADIANCE),"terrestrial_radiation":("Terrestrial Radiation","W/m²",SensorDeviceClass.IRRADIANCE),"cape":("CAPE","J/kg",None),"lifted_index":("Lifted Index",None,None),"convective_inhibition":("Convective Inhibition","J/kg",None),"boundary_layer_height":("Boundary Layer Height","m",SensorDeviceClass.DISTANCE),"total_column_integrated_water_vapour":("Total Column Water Vapour","kg/m²",None),"wet_bulb_temperature_2m":("Wet Bulb Temperature","°C",SensorDeviceClass.TEMPERATURE),"freezing_level_height":("Freezing Level Height","m",SensorDeviceClass.DISTANCE),"snow_depth":("Snow Depth","m",SensorDeviceClass.DISTANCE)}
def desc(k):
 n,u,dc=META[k];return D(key=k,name=n,native_unit_of_measurement=u,device_class=dc,state_class=SensorStateClass.MEASUREMENT,entity_category=EntityCategory.DIAGNOSTIC if k in ("api_response_time","weather_model","last_success") else None,convert="m_to_km" if k=="visibility" else None)
async def async_setup_entry(hass,entry,add):
 c=hass.data[DOMAIN][entry.entry_id]; groups=entry.options.get(CONF_ADVANCED_GROUPS,entry.data.get(CONF_ADVANCED_GROUPS,[])); keys=[k for k in HOURLY if k not in ("weather_code","is_day")]+[v for g in groups for v in GROUPS.get(g,())]
 sensors=[Value(c,entry,desc(k)) for k in dict.fromkeys(keys)]
 sensors += [Diagnostic(c,entry,"api_response_time","API Response Time","ms"),Diagnostic(c,entry,"weather_model","Weather Model"),Diagnostic(c,entry,"last_success","Last Successful Update",device_class=SensorDeviceClass.TIMESTAMP)]
 sensors += [Daily(c,entry,"today_high","Today's High",0,"temperature_2m_max","°C",SensorDeviceClass.TEMPERATURE),Daily(c,entry,"today_low","Today's Low",0,"temperature_2m_min","°C",SensorDeviceClass.TEMPERATURE),Daily(c,entry,"tomorrow_high","Tomorrow's High",1,"temperature_2m_max","°C",SensorDeviceClass.TEMPERATURE),Daily(c,entry,"tomorrow_low","Tomorrow's Low",1,"temperature_2m_min","°C",SensorDeviceClass.TEMPERATURE),Daily(c,entry,"rain_chance_today","Rain Chance Today",0,"precipitation_probability_max","%"),Daily(c,entry,"rain_chance_tomorrow","Rain Chance Tomorrow",1,"precipitation_probability_max","%")]
 add(sensors)
class Value(Entity,SensorEntity):
 def __init__(self,c,e,d):super().__init__(c,e);self.entity_description=d;self._attr_unique_id=f"{e.entry_id}_{d.key}"
 @property
 def native_value(self):
  v=self.coordinator.value(self.entity_description.key)
  return v/1000 if v is not None and self.entity_description.convert=="m_to_km" else v
 @property
 def available(self):return super().available and self.native_value is not None
class Diagnostic(Entity,SensorEntity):
 _attr_entity_category=EntityCategory.DIAGNOSTIC
 def __init__(self,c,e,key,name,unit=None,device_class=None):super().__init__(c,e);self.key=key;self._attr_name=name;self._attr_unique_id=f"{e.entry_id}_{key}";self._attr_native_unit_of_measurement=unit;self._attr_device_class=device_class;self._attr_state_class=SensorStateClass.MEASUREMENT if key=="api_response_time" else None
 @property
 def native_value(self):
  if self.key=="api_response_time":return self.coordinator.response_time_ms
  if self.key=="weather_model":return MODELS.get(self.entry.options.get(CONF_MODEL,self.entry.data.get(CONF_MODEL,"auto")),"Automatic / Best Match")
  value=self.coordinator.last_success;return datetime.fromisoformat(value) if value else None
class Daily(Entity,SensorEntity):
 def __init__(self,c,e,key,name,index,source,unit,dc=None):super().__init__(c,e);self.index=index;self.source=source;self._attr_name=name;self._attr_unique_id=f"{e.entry_id}_{key}";self._attr_native_unit_of_measurement=unit;self._attr_device_class=dc;self._attr_state_class=SensorStateClass.MEASUREMENT
 @property
 def native_value(self):
  vals=self.coordinator.data.get("daily",{}).get(self.source,[]);return vals[self.index] if self.index<len(vals) else None
 @property
 def available(self):return super().available and self.native_value is not None
