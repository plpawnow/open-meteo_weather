import voluptuous as vol
from homeassistant import config_entries
from homeassistant.const import CONF_NAME
from homeassistant.core import callback
from .const import *
def fields(values,hass,with_name):
 d={vol.Required("latitude",default=values.get("latitude",hass.config.latitude)):vol.All(vol.Coerce(float),vol.Range(min=-90,max=90)),vol.Required("longitude",default=values.get("longitude",hass.config.longitude)):vol.All(vol.Coerce(float),vol.Range(min=-180,max=180)),vol.Required(CONF_MODEL,default=values.get(CONF_MODEL,"auto")):vol.In(MODELS),vol.Required(CONF_ADVANCED_GROUPS,default=values.get(CONF_ADVANCED_GROUPS,[])):[vol.In(GROUPS)],vol.Required(CONF_FORECAST_DAYS,default=values.get(CONF_FORECAST_DAYS,DEFAULT_FORECAST_DAYS)):vol.All(vol.Coerce(int),vol.Range(min=1,max=16)),vol.Required(CONF_HOURLY_HOURS,default=values.get(CONF_HOURLY_HOURS,DEFAULT_HOURLY_HOURS)):vol.All(vol.Coerce(int),vol.Range(min=12,max=384)),vol.Required(CONF_SCAN_INTERVAL,default=values.get(CONF_SCAN_INTERVAL,DEFAULT_SCAN_INTERVAL)):vol.All(vol.Coerce(int),vol.Range(min=5,max=120))}
 if with_name:d={vol.Required(CONF_NAME,default="Open-Meteo Weather"):str,**d}
 return vol.Schema(d)
class Flow(config_entries.ConfigFlow,domain=DOMAIN):
 VERSION=1
 async def async_step_user(self,user_input=None):
  if user_input:
   title=user_input.pop(CONF_NAME); await self.async_set_unique_id(f"{user_input['latitude']:.4f},{user_input['longitude']:.4f}"); self._abort_if_unique_id_configured(); return self.async_create_entry(title=title,data=user_input)
  return self.async_show_form(step_id="user",data_schema=fields({},self.hass,True))
 @staticmethod
 @callback
 def async_get_options_flow(entry):return Options()
class Options(config_entries.OptionsFlow):
 async def async_step_init(self,user_input=None):
  if user_input:return self.async_create_entry(title="",data=user_input)
  return self.async_show_form(step_id="init",data_schema=fields({**self.config_entry.data,**self.config_entry.options},self.hass,False))
