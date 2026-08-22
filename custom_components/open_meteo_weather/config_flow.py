from __future__ import annotations
import voluptuous as vol
from homeassistant import config_entries
from homeassistant.const import CONF_NAME
from homeassistant.core import callback
from homeassistant.helpers import selector
from .const import *
def schema(defaults,hass=None,include_location=True):
 d={vol.Required(CONF_ADVANCED_GROUPS,default=defaults.get(CONF_ADVANCED_GROUPS,[])): selector.SelectSelector(selector.SelectSelectorConfig(options=list(GROUPS),multiple=True,mode=selector.SelectSelectorMode.LIST)),vol.Required(CONF_MODEL,default=defaults.get(CONF_MODEL,"auto")):vol.In(MODELS),vol.Required(CONF_FORECAST_DAYS,default=defaults.get(CONF_FORECAST_DAYS,DEFAULT_FORECAST_DAYS)):vol.All(vol.Coerce(int),vol.Range(min=1,max=16)),vol.Required(CONF_HOURLY_HOURS,default=defaults.get(CONF_HOURLY_HOURS,DEFAULT_HOURLY_HOURS)):vol.All(vol.Coerce(int),vol.Range(min=12,max=384)),vol.Required(CONF_SCAN_INTERVAL,default=defaults.get(CONF_SCAN_INTERVAL,DEFAULT_SCAN_INTERVAL)):vol.All(vol.Coerce(int),vol.Range(min=5,max=120))}
 if include_location:
  d={vol.Required(CONF_NAME,default=defaults.get(CONF_NAME,DEFAULT_NAME)):str,vol.Required(CONF_LATITUDE,default=defaults.get(CONF_LATITUDE,hass.config.latitude)):selector.NumberSelector(selector.NumberSelectorConfig(min=-90,max=90,step="any",mode=selector.NumberSelectorMode.BOX)),vol.Required(CONF_LONGITUDE,default=defaults.get(CONF_LONGITUDE,hass.config.longitude)):selector.NumberSelector(selector.NumberSelectorConfig(min=-180,max=180,step="any",mode=selector.NumberSelectorMode.BOX)),**d}
 return vol.Schema(d)
class OpenMeteoWeatherConfigFlow(config_entries.ConfigFlow,domain=DOMAIN):
 VERSION=2
 async def async_step_user(self,user_input=None):
  if user_input is not None:
   await self.async_set_unique_id(f"{user_input[CONF_LATITUDE]:.4f},{user_input[CONF_LONGITUDE]:.4f}"); self._abort_if_unique_id_configured(); return self.async_create_entry(title=user_input.pop(CONF_NAME),data=user_input)
  return self.async_show_form(step_id="user",data_schema=schema({},self.hass))
 @staticmethod
 @callback
 def async_get_options_flow(config_entry): return OpenMeteoOptionsFlow(config_entry)
class OpenMeteoOptionsFlow(config_entries.OptionsFlow):
 async def async_step_init(self,user_input=None):
  if user_input is not None:return self.async_create_entry(title="",data=user_input)
  values={**self.config_entry.data,**self.config_entry.options}
  base=dict(schema(values,self.hass,False).schema); base={vol.Required(CONF_LATITUDE,default=values[CONF_LATITUDE]):selector.NumberSelector(selector.NumberSelectorConfig(min=-90,max=90,step="any",mode=selector.NumberSelectorMode.BOX)),vol.Required(CONF_LONGITUDE,default=values[CONF_LONGITUDE]):selector.NumberSelector(selector.NumberSelectorConfig(min=-180,max=180,step="any",mode=selector.NumberSelectorMode.BOX)),**base}
  return self.async_show_form(step_id="init",data_schema=vol.Schema(base))
