from .const import DOMAIN
from .coordinator import Coordinator
PLATFORMS=["sensor","binary_sensor","weather"]
async def async_setup_entry(hass,entry):
 c=Coordinator(hass,entry); await c.async_config_entry_first_refresh(); hass.data.setdefault(DOMAIN,{})[entry.entry_id]=c
 await hass.config_entries.async_forward_entry_setups(entry,PLATFORMS); entry.async_on_unload(entry.add_update_listener(_reload)); return True
async def async_unload_entry(hass,entry):
 ok=await hass.config_entries.async_unload_platforms(entry,PLATFORMS)
 if ok:hass.data[DOMAIN].pop(entry.entry_id)
 return ok
async def _reload(hass,entry): await hass.config_entries.async_reload(entry.entry_id)


async def async_migrate_entry(hass, config_entry):
    """Migrate earlier Open-Meteo Weather config entries."""
    if config_entry.version > 2:
        return False

    data = dict(config_entry.data)
    options = dict(config_entry.options)

    if config_entry.version == 1:
        advanced_enabled = bool(data.pop("advanced_sensors", False))
        advanced_enabled = bool(options.pop("advanced_sensors", advanced_enabled))

        if advanced_enabled and "advanced_groups" not in options:
            options["advanced_groups"] = [
                "severe",
                "atmospheric",
                "comfort",
                "aviation",
                "snow",
            ]

        options.setdefault("model", data.get("model", "auto"))
        options.setdefault("hourly_hours", data.get("hourly_hours", 168))

    hass.config_entries.async_update_entry(
        config_entry,
        data=data,
        options=options,
        version=2,
    )
    return True
