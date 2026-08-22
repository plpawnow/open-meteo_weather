# Open-Meteo Weather

A comprehensive Home Assistant custom integration for current weather conditions, detailed weather sensors, and hourly, daily, and twice-daily forecasts powered by [Open-Meteo](https://open-meteo.com/).

## Features

- Current weather entity for Home Assistant dashboards and automations
- Hourly, daily, and twice-daily forecasts
- Extensive current-weather sensor coverage
- Optional specialist sensor groups
- Selectable weather model
- Configurable forecast range and update interval
- Automatic request retries
- Persistent fallback cache during temporary API outages
- Diagnostic entities and downloadable diagnostics
- Configuration through the Home Assistant user interface

## Weather entity

The integration creates a Home Assistant weather entity with current conditions and hourly, daily, and twice-daily forecasts. Forecasts can be retrieved through Home Assistant using the `weather.get_forecasts` action.

## Condensed weather sensors

Related measurements are grouped as attributes to keep the device page clean:

- Temperature
- Apparent Temperature
- Dew Point
- Relative Humidity
- Precipitation, with rain, showers, and snowfall attributes
- Precipitation Probability
- Sea Level Pressure, with surface pressure attribute
- Cloud Cover, with low, mid, and high cloud attributes
- Visibility
- Wind, with direction, gusts, and elevated wind attributes
- UV Index, with clear-sky UV attribute
- Sunshine Duration
- Solar Radiation, with detailed radiation attributes
- Weather Code, with description and Home Assistant condition attributes

## Optional specialist sensors

- **Severe weather:** Atmospheric Instability with CAPE, Lifted Index, and Convective Inhibition
- **Atmospheric:** Boundary Layer Height with Total Column Water Vapour
- **Comfort:** Wet Bulb Temperature
- **Aviation:** Freezing Level Height
- **Snow:** Snow Depth
- **Daily summary:** Today and Tomorrow forecast summaries

Some measurements depend on the selected weather model and location. When Open-Meteo does not return a value, the corresponding entity is marked unavailable rather than given a fabricated value.

## Reliability and diagnostics

Failed requests are retried automatically. The latest successful API response is stored locally and reused during temporary outages. The API Problem entity reports connectivity, stale-data use, last success, last error, response time, cache timestamp, and selected weather model. Downloaded diagnostics redact configured coordinates.

## Configuration

Open **Settings > Devices & services**, select **Add Integration**, and search for **Open-Meteo Weather**. Location, weather model, optional sensor groups, forecast ranges, and update interval can be changed later through Options.

## Weather models

- Automatic / Best Match
- MET Norway Seamless
- DWD ICON Seamless
- ECMWF IFS
- NOAA GFS Seamless

## Installation

### HACS

1. Add this repository to HACS as a custom integration repository.
2. Install **Open-Meteo Weather**.
3. Restart Home Assistant.
4. Add the integration from **Settings > Devices & services**.

### Manual installation

Copy `custom_components/open_meteo_weather` into Home Assistant's `custom_components` directory, restart Home Assistant, and add the integration from **Settings > Devices & services**.

## Data source

Weather data is provided by [Open-Meteo](https://open-meteo.com/). See the [Open-Meteo Weather Forecast API documentation](https://open-meteo.com/en/docs).

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
