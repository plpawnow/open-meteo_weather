import asyncio,logging
from datetime import timedelta
from time import monotonic
import async_timeout
from aiohttp import ClientError
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.storage import Store
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator,UpdateFailed
from homeassistant.util import dt as dt_util
from .const import *
_LOGGER=logging.getLogger(__name__)
class Coordinator(DataUpdateCoordinator):
 def __init__(self,hass,entry):
  self.entry=entry; self.store=Store(hass,1,f"{DOMAIN}.cache.{entry.entry_id}"); self.last_success=None; self.last_error=None; self.response_time_ms=None; self.using_stale_data=False; self.cache_saved_at=None
  mins=entry.options.get(CONF_SCAN_INTERVAL,entry.data.get(CONF_SCAN_INTERVAL,DEFAULT_SCAN_INTERVAL))
  super().__init__(hass,_LOGGER,name=DOMAIN,update_interval=timedelta(minutes=mins),always_update=False)
 def current_hour_index(self):
  h=self.data.get("hourly",{}); times=h.get("time",[]); now=self.data.get("current",{}).get("time")
  if now in times:return times.index(now)
  return 0
 def value(self,key):
  cur=self.data.get("current",{})
  if key in cur:return cur[key]
  vals=self.data.get("hourly",{}).get(key,[]); i=self.current_hour_index(); return vals[i] if i<len(vals) else None
 async def _async_update_data(self):
  groups=self.entry.options.get(CONF_ADVANCED_GROUPS,self.entry.data.get(CONF_ADVANCED_GROUPS,[])); extra=[v for g in groups for v in GROUPS.get(g,())]
  get=lambda k,d:self.entry.options.get(k,self.entry.data.get(k,d))
  params={"latitude":get("latitude",None),"longitude":get("longitude",None),"current":",".join(CURRENT),"hourly":",".join((*HOURLY,*extra)),"daily":",".join(DAILY),"timezone":"auto","forecast_days":get(CONF_FORECAST_DAYS,DEFAULT_FORECAST_DAYS),"forecast_hours":get(CONF_HOURLY_HOURS,DEFAULT_HOURLY_HOURS)}
  model=get(CONF_MODEL,"auto")
  if model not in ("auto","best_match"):params["models"]=model
  err=None
  for attempt in range(3):
   try:
    start=monotonic()
    async with async_timeout.timeout(20):
     r=await async_get_clientsession(self.hass).get(API_URL,params=params); payload=await r.json(content_type=None)
    self.response_time_ms=round((monotonic()-start)*1000)
    if r.status!=200 or payload.get("error"):raise UpdateFailed(f"Open-Meteo HTTP {r.status}: {payload.get('reason','unknown API error')}")
    self.last_success=dt_util.utcnow().isoformat(); self.cache_saved_at=self.last_success; self.last_error=None; self.using_stale_data=False
    await self.store.async_save({"saved_at":self.cache_saved_at,"payload":payload}); return payload
   except (ClientError,TimeoutError,ValueError,UpdateFailed) as ex:
    err=ex
    if attempt<2:await asyncio.sleep(2**attempt)
  self.last_error=str(err); cached=await self.store.async_load()
  if cached and cached.get("payload"):
   self.using_stale_data=True; self.cache_saved_at=cached.get("saved_at"); return cached["payload"]
  raise UpdateFailed(f"Open-Meteo request failed after 3 attempts: {err}") from err
