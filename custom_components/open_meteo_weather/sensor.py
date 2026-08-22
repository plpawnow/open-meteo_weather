from dataclasses import dataclass
from homeassistant.components.sensor import SensorEntity,SensorEntityDescription,SensorStateClass
from homeassistant.const import EntityCategory
from .const import *
from .entity import OpenMeteoEntity
@dataclass(frozen=True,kw_only=True)
class Desc(SensorEntityDescription): source:str="hourly"
UNITS={"temperature_2m":"°C","relative_humidity_2m":"%","dew_point_2m":"°C","apparent_temperature":"°C","precipitation_probability":"%","precipitation":"mm","rain":"mm","showers":"mm","snowfall":"cm","pressure_msl":"hPa","surface_pressure":"hPa","cloud_cover":"%","cloud_cover_low":"%","cloud_cover_mid":"%","cloud_cover_high":"%","visibility":"m","wind_speed_10m":"km/h","wind_speed_80m":"km/h","wind_speed_120m":"km/h","wind_speed_180m":"km/h","wind_direction_10m":"°","wind_direction_80m":"°","wind_direction_120m":"°","wind_direction_180m":"°","wind_gusts_10m":"km/h","temperature_80m":"°C","temperature_120m":"°C","temperature_180m":"°C","uv_index":"UV index","uv_index_clear_sky":"UV index","sunshine_duration":"s","shortwave_radiation":"W/m²","direct_radiation":"W/m²","diffuse_radiation":"W/m²","direct_normal_irradiance":"W/m²","global_tilted_irradiance":"W/m²","terrestrial_radiation":"W/m²","cape":"J/kg","lifted_index":None,"convective_inhibition":"J/kg","boundary_layer_height":"m","total_column_integrated_water_vapour":"kg/m²","wet_bulb_temperature_2m":"°C","freezing_level_height":"m","snow_depth":"m"}
CORE=tuple(Desc(key=k,translation_key=k,native_unit_of_measurement=UNITS.get(k),state_class=SensorStateClass.MEASUREMENT) for k in HOURLY_BASE_VARIABLES if k not in ("weather_code","is_day"))
ADV={v:Desc(key=v,translation_key=v,native_unit_of_measurement=UNITS.get(v),state_class=SensorStateClass.MEASUREMENT) for vals in GROUPS.values() for v in vals}
async def async_setup_entry(hass,entry,add):
 c=hass.data[DOMAIN][entry.entry_id]; groups=entry.options.get(CONF_ADVANCED_GROUPS,entry.data.get(CONF_ADVANCED_GROUPS,[])); desc=list(CORE)+[ADV[v] for g in groups for v in GROUPS[g]]
 desc += [Desc(key="api_response_time",translation_key="api_response_time",native_unit_of_measurement="ms",entity_category=EntityCategory.DIAGNOSTIC,state_class=SensorStateClass.MEASUREMENT),Desc(key="weather_model",translation_key="weather_model",entity_category=EntityCategory.DIAGNOSTIC),Desc(key="last_success",translation_key="last_success",entity_category=EntityCategory.DIAGNOSTIC)]
 add([OpenMeteoSensor(c,entry,d) for d in desc])
class OpenMeteoSensor(OpenMeteoEntity,SensorEntity):
 def __init__(self,c,e,d):super().__init__(c,e);self.entity_description=d;self._attr_unique_id=f"{e.entry_id}_{d.key}"
 @property
 def native_value(self):
  k=self.entity_description.key
  if k=="api_response_time":return self.coordinator.response_time_ms
  if k=="weather_model":return self.entry.options.get(CONF_MODEL,self.entry.data.get(CONF_MODEL,"auto"))
  if k=="last_success":return self.coordinator.last_success
  current=self.coordinator.data.get("current",{})
  if k in current:return current[k]
  hourly=self.coordinator.data.get("hourly",{}); values=hourly.get(k,[]); times=hourly.get("time",[]); current_time=current.get("time")
  try:index=times.index(current_time)
  except (ValueError,TypeError):index=0
  return values[index] if index<len(values) else None
