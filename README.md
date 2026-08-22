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

The integration creates a Home Assistant weather entity with support for:

- Current conditions
- Temperature
- Apparent temperature
- Dew point
- Relative humidity
- Sea-level pressure
- Cloud cover
- Visibility
- Wind speed
- Wind direction
- Wind gusts
- UV index
- Hourly forecasts
- Daily forecasts
- Twice-daily forecasts

Forecasts can be retrieved through Home Assistant using the `weather.get_forecasts` action.

## Weather sensors

### Temperature and humidity

- Temperature
- Apparent Temperature
- Dew Point
- Relative Humidity
- Temperature at 80 m
- Temperature at 120 m
- Temperature at 180 m

### Precipitation and snow

- Precipitation
- Precipitation Probability
- Rain
- Showers
- Snowfall

### Atmospheric pressure

- Sea Level Pressure
- Surface Pressure

### Clouds and visibility

- Cloud Cover
- Low Cloud Cover
- Mid Cloud Cover
- High Cloud Cover
- Visibility

### Wind

- Wind Speed at 10 m
- Wind Speed at 80 m
- Wind Speed at 120 m
- Wind Speed at 180 m
- Wind Direction at 10 m
- Wind Direction at 80 m
- Wind Direction at 120 m
- Wind Direction at 180 m
- Wind Gusts

### UV, sunshine, and radiation

- UV Index
- Clear Sky UV Index
- Sunshine Duration
- Shortwave Radiation
- Direct Radiation
- Diffuse Radiation
- Direct Normal Irradiance
- Global Tilted Irradiance
- Terrestrial Radiation

### Daily summary sensors

- Today's High
- Today's Low
- Tomorrow's High
- Tomorrow's Low
- Rain Chance Today
- Rain Chance Tomorrow

## Optional specialist sensors

Specialist sensors can be enabled during initial setup or later from the integration's Options menu.

### Severe weather

- CAPE
- Lifted Index
- Convective Inhibition

### Atmospheric

- Boundary Layer Height
- Total Column Water Vapour

### Comfort

- Wet Bulb Temperature

### Aviation

- Freezing Level Height

### Snow

- Snow Depth

Some measurements depend on the selected weather model and location. When Open-Meteo does not return a value, the corresponding entity is marked unavailable rather than given a fabricated value.

## Reliability

Open-Meteo Weather is designed to continue operating cleanly during temporary connectivity or API problems.

- Failed requests are retried automatically
- The latest successful API response is stored locally
- Cached weather data is used when a new request cannot be completed
- Cached data is clearly identified through diagnostics
- Normal live updates resume automatically after the API recovers

## Diagnostics

Diagnostic entities are grouped under the Home Assistant diagnostic category.

### API Problem

The API Problem binary sensor reports whether the integration is currently experiencing an API or data freshness problem. Its attributes include:

- API connection status
- Whether cached data is being used
- Last successful update
- Last recorded error
- API response time
- Cache timestamp

### Additional diagnostic sensors

- API Response Time
- Weather Model
- Last Successful Update

### Downloadable diagnostics

The integration supports Home Assistant's downloadable diagnostics. Configured coordinates are redacted from the exported diagnostic data.

## Configuration

### Initial setup

1. Open **Settings > Devices & services** in Home Assistant.
2. Select **Add Integration**.
3. Search for **Open-Meteo Weather**.
4. Enter or verify the location coordinates.
5. Select a weather model.
6. Select any optional specialist sensor groups.
7. Configure the forecast ranges and update interval.
8. Complete the setup.

### Options

The following settings can be changed later without removing and recreating the integration:

- Latitude
- Longitude
- Weather model
- Optional specialist sensor groups
- Daily forecast length
- Hourly forecast length
- Update interval

## Weather models

The integration includes the following model selections:

- Automatic / Best Match
- MET Norway Seamless
- DWD ICON Seamless
- ECMWF IFS
- NOAA GFS Seamless

**Automatic / Best Match** lets Open-Meteo select the most suitable available forecast model for the configured location.

## Installation

### HACS

1. Open HACS in Home Assistant.
2. Add this repository as a custom integration repository.
3. Install **Open-Meteo Weather**.
4. Restart Home Assistant.
5. Open **Settings > Devices & services**.
6. Select **Add Integration** and search for **Open-Meteo Weather**.

### Manual installation

1. Download the latest release.
2. Copy `custom_components/open_meteo_weather` into the `custom_components` directory in your Home Assistant configuration folder.
3. Restart Home Assistant.
4. Open **Settings > Devices & services**.
5. Select **Add Integration** and search for **Open-Meteo Weather**.

## Data source

Weather data is provided by [Open-Meteo](https://open-meteo.com/).

For information about available variables, weather models, forecast ranges, and API behaviour, see the [Open-Meteo Weather Forecast API documentation](https://open-meteo.com/en/docs).

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
