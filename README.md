# Open-Meteo Weather

A Home Assistant custom integration for current weather plus hourly, daily, and twice-daily forecasts from Open-Meteo.

## Included

All general weather variables requested by the integration are exposed as entities, including temperature, humidity, dew point, precipitation, snow, pressure, cloud layers, visibility, wind at all available heights, UV, sunshine duration, and solar-radiation measurements.

Optional groups in config flow and Options:

- Severe weather: CAPE, Lifted Index, Convective Inhibition
- Atmospheric: Boundary Layer Height, Total Column Water Vapour
- Comfort: Wet Bulb Temperature
- Aviation: Freezing Level Height
- Snow: Snow Depth

Air quality, pollen, soil temperature, soil moisture, evapotranspiration, ET0, and VPD are intentionally excluded.

## Reliability and diagnostics

The integration retries failed requests three times, stores the latest successful payload, and uses that cache if the API temporarily fails. The API Problem binary sensor identifies stale cached data and includes the last success, last error, and response time. Downloadable Home Assistant diagnostics redact configured coordinates.

## Installation

Copy `custom_components/open_meteo_weather` to Home Assistant's `custom_components` directory, restart Home Assistant, and add **Open-Meteo Weather** under **Settings > Devices & services**.
