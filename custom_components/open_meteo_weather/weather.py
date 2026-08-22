from datetime import datetime
from homeassistant.components.weather import WeatherEntity,WeatherEntityFeature
from homeassistant.const import UnitOfLength,UnitOfPressure,UnitOfSpeed,UnitOfTemperature
from .const import ATTRIBUTION,DOMAIN
from .entity import OpenMeteoEntity
MAP={0:"sunny",1:"sunny",2:"partlycloudy",3:"cloudy",45:"fog",48:"fog",51:"rainy",53:"rainy",55:"pouring",56:"rainy",57:"pouring",61:"rainy",63:"rainy",65:"pouring",66:"rainy",67:"pouring",71:"snowy",73:"snowy",75:"snowy-heavy",77:"snowy",80:"rainy",81:"rainy",82:"pouring",85:"snowy",86:"snowy-heavy",95:"lightning-rainy",96:"lightning-rainy",99:"lightning-rainy"}
def at(data,key,i):
 values=data.get(key,[]);return values[i] if i<len(values) else None
async def async_setup_entry(hass,entry,add):add([OpenMeteoWeather(hass.data[DOMAIN][entry.entry_id],entry)])
class OpenMeteoWeather(OpenMeteoEntity,WeatherEntity):
 _attr_translation_key="weather";_attr_supported_features=WeatherEntityFeature.FORECAST_DAILY|WeatherEntityFeature.FORECAST_HOURLY|WeatherEntityFeature.FORECAST_TWICE_DAILY
 _attr_native_temperature_unit=UnitOfTemperature.CELSIUS;_attr_native_pressure_unit=UnitOfPressure.HPA;_attr_native_wind_speed_unit=UnitOfSpeed.KILOMETERS_PER_HOUR;_attr_native_visibility_unit=UnitOfLength.KILOMETERS;_attr_native_precipitation_unit=UnitOfLength.MILLIMETERS;_attr_attribution=ATTRIBUTION
 def __init__(self,c,e):super().__init__(c,e);self._attr_unique_id=f"{e.entry_id}_weather"
 @property
 def cur(self):return self.coordinator.data.get("current",{})
 @property
 def condition(self):return MAP.get(self.cur.get("weather_code"),"exceptional")
 @property
 def native_temperature(self):return self.cur.get("temperature_2m")
 @property
 def native_apparent_temperature(self):return self.cur.get("apparent_temperature")
 @property
 def native_dew_point(self):
  h=self.coordinator.data.get("hourly",{});return at(h,"dew_point_2m",0)
 @property
 def humidity(self):return self.cur.get("relative_humidity_2m")
 @property
 def native_pressure(self):return self.cur.get("pressure_msl")
 @property
 def cloud_coverage(self):return self.cur.get("cloud_cover")
 @property
 def native_wind_speed(self):return self.cur.get("wind_speed_10m")
 @property
 def wind_bearing(self):return self.cur.get("wind_direction_10m")
 @property
 def native_wind_gust_speed(self):return self.cur.get("wind_gusts_10m")
 @property
 def native_visibility(self):
  h=self.coordinator.data.get("hourly",{});value=at(h,"visibility",0);return value/1000 if value is not None else None
 @property
 def uv_index(self):return at(self.coordinator.data.get("hourly",{}),"uv_index",0)
 async def async_forecast_hourly(self):
  h=self.coordinator.data.get("hourly",{});return [{"datetime":t,"condition":MAP.get(at(h,"weather_code",i),"exceptional"),"native_temperature":at(h,"temperature_2m",i),"native_apparent_temperature":at(h,"apparent_temperature",i),"native_dew_point":at(h,"dew_point_2m",i),"humidity":at(h,"relative_humidity_2m",i),"native_precipitation":at(h,"precipitation",i),"precipitation_probability":at(h,"precipitation_probability",i),"native_pressure":at(h,"pressure_msl",i),"cloud_coverage":at(h,"cloud_cover",i),"native_wind_speed":at(h,"wind_speed_10m",i),"wind_bearing":at(h,"wind_direction_10m",i),"native_wind_gust_speed":at(h,"wind_gusts_10m",i),"native_visibility":at(h,"visibility",i)/1000 if at(h,"visibility",i) is not None else None,"uv_index":at(h,"uv_index",i)} for i,t in enumerate(h.get("time",[]))]
 async def async_forecast_daily(self):
  d=self.coordinator.data.get("daily",{});return [{"datetime":f"{t}T00:00:00","condition":MAP.get(at(d,"weather_code",i),"exceptional"),"native_temperature":at(d,"temperature_2m_max",i),"native_templow":at(d,"temperature_2m_min",i),"native_precipitation":at(d,"precipitation_sum",i),"precipitation_probability":at(d,"precipitation_probability_max",i),"native_wind_speed":at(d,"wind_speed_10m_max",i),"native_wind_gust_speed":at(d,"wind_gusts_10m_max",i),"wind_bearing":at(d,"wind_direction_10m_dominant",i),"uv_index":at(d,"uv_index_max",i)} for i,t in enumerate(d.get("time",[]))]
 async def async_forecast_twice_daily(self):
  hourly=await self.async_forecast_hourly();groups={}
  for item in hourly:
   dt=datetime.fromisoformat(item["datetime"]);key=(dt.date(),dt.hour>=12);groups.setdefault(key,[]).append(item)
  out=[]
  for (_,night),items in groups.items():
   temps=[x["native_temperature"] for x in items if x.get("native_temperature") is not None];probs=[x["precipitation_probability"] for x in items if x.get("precipitation_probability") is not None]
   out.append({"datetime":items[0]["datetime"],"is_daytime":not night,"condition":max({x["condition"] for x in items},key=lambda v:sum(x["condition"]==v for x in items)),"native_temperature":max(temps) if temps and not night else min(temps) if temps else None,"native_templow":min(temps) if temps else None,"native_precipitation":sum(x.get("native_precipitation") or 0 for x in items),"precipitation_probability":max(probs) if probs else None})
  return out
