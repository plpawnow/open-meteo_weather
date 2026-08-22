from __future__ import annotations
import asyncio, logging
from datetime import timedelta
from time import monotonic
import async_timeout
from aiohttp import ClientError
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.storage import Store
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed
from .const import *
_LOGGER=logging.getLogger(__name__)
class OpenMeteoCoordinator(DataUpdateCoordinator[dict]):
 def __init__(self,hass,entry):
  self.entry=entry; self.store=Store(hass,STORAGE_VERSION,f"{STORAGE_KEY}.{entry.entry_id}"); self.last_success=None; self.last_error=None; self.response_time_ms=None; self.using_stale_data=False
  minutes=entry.options.get(CONF_SCAN_INTERVAL,entry.data.get(CONF_SCAN_INTERVAL,DEFAULT_SCAN_INTERVAL))
  super().__init__(hass,_LOGGER,name=DOMAIN,update_interval=timedelta(minutes=minutes),always_update=False)
 async def _async_update_data(self):
  groups=self.entry.options.get(CONF_ADVANCED_GROUPS,self.entry.data.get(CONF_ADVANCED_GROUPS,[])); advanced=[v for g in groups for v in GROUPS.get(g,())]
  params={"latitude":self.entry.options.get(CONF_LATITUDE,self.entry.data[CONF_LATITUDE]),"longitude":self.entry.options.get(CONF_LONGITUDE,self.entry.data[CONF_LONGITUDE]),"current":",".join(CURRENT_VARIABLES),"hourly":",".join((*HOURLY_BASE_VARIABLES,*advanced)),"daily":",".join(DAILY_VARIABLES),"timezone":"auto","forecast_days":self.entry.options.get(CONF_FORECAST_DAYS,self.entry.data.get(CONF_FORECAST_DAYS,DEFAULT_FORECAST_DAYS)),"forecast_hours":self.entry.options.get(CONF_HOURLY_HOURS,self.entry.data.get(CONF_HOURLY_HOURS,DEFAULT_HOURLY_HOURS))}
  model=self.entry.options.get(CONF_MODEL,self.entry.data.get(CONF_MODEL,"auto"))
  if model!="auto": params["models"]=model
  error=None
  for attempt in range(3):
   started=monotonic()
   try:
    async with async_timeout.timeout(20):
     response=await async_get_clientsession(self.hass).get(API_URL,params=params); payload=await response.json(content_type=None)
    self.response_time_ms=round((monotonic()-started)*1000)
    if response.status!=200 or payload.get("error"): raise UpdateFailed(f"Open-Meteo HTTP {response.status}: {payload.get('reason','unknown API error')}")
    from homeassistant.util import dt as dt_util
    self.last_success=dt_util.utcnow().isoformat(); self.last_error=None; self.using_stale_data=False
    await self.store.async_save({"saved_at":self.last_success,"payload":payload}); return payload
   except (ClientError,TimeoutError,ValueError,UpdateFailed) as err:
    error=err
    if attempt<2: await asyncio.sleep(2**attempt)
  self.last_error=str(error); cached=await self.store.async_load()
  if cached and cached.get("payload"):
   self.using_stale_data=True; return cached["payload"]
  raise UpdateFailed(f"Open-Meteo request failed after 3 attempts: {error}") from error
