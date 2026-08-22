# Open-Meteo Weather

A Home Assistant integration providing current conditions, extensive weather sensors, and hourly, daily, and twice-daily forecasts powered by Open-Meteo.

## Features

- Current weather entity
- Hourly, daily, and twice-daily forecasts
- Temperature, humidity, dew point, precipitation, pressure, cloud, visibility, wind, UV, sunshine, and solar-radiation sensors
- Optional severe-weather, atmospheric, comfort, aviation, and snow sensor groups
- Selectable forecast model and forecast range
- Persistent fallback cache and automatic request retries
- Diagnostic entities and downloadable diagnostics

## Optional specialist sensors

- **Severe weather:** CAPE, Lifted Index, and Convective Inhibition
- **Atmospheric:** Boundary Layer Height and Total Column Water Vapour
- **Comfort:** Wet Bulb Temperature
- **Aviation:** Freezing Level Height
- **Snow:** Snow Depth

## Reliability and diagnostics

Failed requests are retried automatically. The latest successful response is stored locally and reused during temporary API outages. The API Problem entity reports connectivity, stale-data use, the latest successful update, the latest error, response time, and cache timestamp. Downloaded diagnostics redact location coordinates.

## Installation

### HACS

1. Add this repository to HACS as a custom integration repository.
2. Install **Open-Meteo Weather**.
3. Restart Home Assistant.
4. Open **Settings > Devices & services**, select **Add Integration**, and search for **Open-Meteo Weather**.

### Manual

Copy `custom_components/open_meteo_weather` into Home Assistant's `custom_components` directory, restart Home Assistant, and add the integration from **Settings > Devices & services**.

## Data source

Weather data is provided by [Open-Meteo](https://open-meteo.com/). See the [Weather Forecast API documentation](https://open-meteo.com/en/docs).

## License

Licensed under the MIT License. See `LICENSE` for details.
