from datetime import datetime
from homeassistant.components.weather import WeatherEntity,WeatherEntityFeature
from homeassistant.const import UnitOfLength,UnitOfPressure,UnitOfSpeed,UnitOfTemperature
from .const import DOMAIN,ATTRIBUTION
from .entity import Entity
MAP={0:"sunny",1:"sunny",2:"partlycloudy",3:"cloudy",45:"fog",48:"fog",51:"rainy",53:"rainy",55:"pouring",56:"rainy",57:"pouring",61:"rainy",63:"rainy",65:"pouring",66:"rainy",67:"pouring",71:"snowy",73:"snowy",75:"snowy-heavy",77:"snowy",80:"rainy",81:"rainy",82:"pouring",85:"snowy",86:"snowy-heavy",95:"lightning-rainy",96:"lightning-rainy",99:"lightning-rainy"}
SEVERITY={"exceptional":10,"lightning-rainy":9,"lightning":8,"hail":7,"snowy-heavy":6,"pouring":5,"snowy-rainy":4,"snowy":4,"rainy":3,"fog":2,"windy":2,"cloudy":1,"partlycloudy":1,"sunny":0,"clear-night":0}
def at(d,k,i):
 v=d.get(k,[]);return v[i] if i<len(v) else None
async def async_setup_entry(hass,entry,add):add([Weather(hass.data[DOMAIN][entry.entry_id],entry)])
class Weather(Entity,WeatherEntity):
 _attr_name="Weather";_attr_supported_features=WeatherEntityFeature.FORECAST_DAILY|WeatherEntityFeature.FORECAST_HOURLY|WeatherEntityFeature.FORECAST_TWICE_DAILY;_attr_native_temperature_unit=UnitOfTemperature.CELSIUS;_attr_native_pressure_unit=UnitOfPressure.HPA;_attr_native_wind_speed_unit=UnitOfSpeed.KILOMETERS_PER_HOUR;_attr_native_visibility_unit=UnitOfLength.KILOMETERS;_attr_native_precipitation_unit=UnitOfLength.MILLIMETERS;_attr_attribution=ATTRIBUTION
 def __init__(self,c,e):super().__init__(c,e);self._attr_unique_id=f"{e.entry_id}_weather"
 @property
 def condition(self):return MAP.get(self.coordinator.value("weather_code"),"exceptional")
 @property
 def native_temperature(self):return self.coordinator.value("temperature_2m")
 @property
 def native_apparent_temperature(self):return self.coordinator.value("apparent_temperature")
 @property
 def native_dew_point(self):return self.coordinator.value("dew_point_2m")
 @property
 def humidity(self):return self.coordinator.value("relative_humidity_2m")
 @property
 def native_pressure(self):return self.coordinator.value("pressure_msl")
 @property
 def cloud_coverage(self):return self.coordinator.value("cloud_cover")
 @property
 def native_wind_speed(self):return self.coordinator.value("wind_speed_10m")
 @property
 def native_wind_gust_speed(self):return self.coordinator.value("wind_gusts_10m")
 @property
 def wind_bearing(self):return self.coordinator.value("wind_direction_10m")
 @property
 def native_visibility(self):
  v=self.coordinator.value("visibility");return v/1000 if v is not None else None
 @property
 def uv_index(self):return self.coordinator.value("uv_index")
 async def async_forecast_hourly(self):
  h=self.coordinator.data.get("hourly",{});return [{"datetime":t,"condition":MAP.get(at(h,"weather_code",i),"exceptional"),"native_temperature":at(h,"temperature_2m",i),"native_apparent_temperature":at(h,"apparent_temperature",i),"native_dew_point":at(h,"dew_point_2m",i),"humidity":at(h,"relative_humidity_2m",i),"native_precipitation":at(h,"precipitation",i),"precipitation_probability":at(h,"precipitation_probability",i),"native_pressure":at(h,"pressure_msl",i),"cloud_coverage":at(h,"cloud_cover",i),"native_wind_speed":at(h,"wind_speed_10m",i),"wind_bearing":at(h,"wind_direction_10m",i),"native_wind_gust_speed":at(h,"wind_gusts_10m",i),"native_visibility":at(h,"visibility",i)/1000 if at(h,"visibility",i) is not None else None,"uv_index":at(h,"uv_index",i)} for i,t in enumerate(h.get("time",[]))]
 async def async_forecast_daily(self):
  d=self.coordinator.data.get("daily",{});return [{"datetime":f"{t}T00:00:00","condition":MAP.get(at(d,"weather_code",i),"exceptional"),"native_temperature":at(d,"temperature_2m_max",i),"native_templow":at(d,"temperature_2m_min",i),"native_precipitation":at(d,"precipitation_sum",i),"precipitation_probability":at(d,"precipitation_probability_max",i),"native_wind_speed":at(d,"wind_speed_10m_max",i),"native_wind_gust_speed":at(d,"wind_gusts_10m_max",i),"wind_bearing":at(d,"wind_direction_10m_dominant",i),"uv_index":at(d,"uv_index_max",i)} for i,t in enumerate(d.get("time",[]))]
 async def async_forecast_twice_daily(self):
  hourly=await self.async_forecast_hourly(); groups={}
  for x in hourly:
   dt=datetime.fromisoformat(x["datetime"]);groups.setdefault((dt.date(),dt.hour>=12),[]).append(x)
  out=[]
  for (_,night),items in groups.items():
   temps=[x["native_temperature"] for x in items if x.get("native_temperature") is not None];probs=[x["precipitation_probability"] for x in items if x.get("precipitation_probability") is not None];condition=max((x["condition"] for x in items),key=lambda c:SEVERITY.get(c,0))
   out.append({"datetime":items[0]["datetime"],"is_daytime":not night,"condition":condition,"native_temperature":max(temps) if temps and not night else min(temps) if temps else None,"native_templow":min(temps) if temps else None,"native_precipitation":sum(x.get("native_precipitation") or 0 for x in items),"precipitation_probability":max(probs) if probs else None})
  return out
