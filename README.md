# Open-Meteo Weather

A modern Home Assistant integration that provides current weather conditions, extensive weather sensors, and hourly, daily, and twice-daily forecasts powered by Open-Meteo.

## Features

### Weather Entity

Creates a Home Assistant weather entity with support for:

- Current conditions
- Hourly forecasts
- Daily forecasts
- Twice-daily forecasts

Fully compatible with Home Assistant weather dashboards, automations, and forecast services.

---

## Weather Sensors

The integration exposes a comprehensive set of weather measurements from Open-Meteo, including:

### Temperature & Humidity

- Temperature
- Feels Like Temperature
- Dew Point
- Relative Humidity

### Precipitation

- Precipitation
- Rain
- Showers
- Snowfall
- Precipitation Probability

### Wind

- Wind Speed (10m)
- Wind Speed (80m)
- Wind Speed (120m)
- Wind Speed (180m)
- Wind Direction (10m)
- Wind Direction (80m)
- Wind Direction (120m)
- Wind Direction (180m)
- Wind Gusts

### Pressure

- Sea Level Pressure
- Surface Pressure

### Clouds

- Cloud Cover
- Low Cloud Cover
- Mid Cloud Cover
- High Cloud Cover

### Visibility & Sun

- Visibility
- UV Index
- Clear Sky UV Index
- Sunshine Duration

### Solar Radiation

- Shortwave Radiation
- Direct Radiation
- Diffuse Radiation
- Direct Normal Irradiance (DNI)
- Global Tilted Irradiance (GTI)
- Terrestrial Radiation

### Elevated Air Measurements

- Temperature (80m)
- Temperature (120m)
- Temperature (180m)

---

## Optional Specialist Sensors

Specialist weather measurements can be enabled during setup or later through the integration Options menu.

### Severe Weather

- CAPE
- Lifted Index
- Convective Inhibition (CIN)

Useful for thunderstorms, atmospheric instability, and severe weather monitoring.

### Atmospheric

- Boundary Layer Height (PBL)
- Total Column Water Vapour (TCWV)

Useful for advanced weather analysis and forecasting.

### Human Comfort

- Wet Bulb Temperature

Useful for outdoor comfort monitoring and heat stress calculations.

### Aviation

- Freezing Level Height

Useful for aviation and mountain-weather applications.

### Snow

- Snow Depth

Useful in winter climates and snow monitoring.

---

## Reliability

Designed for long-term unattended operation.

### Intelligent Retry Handling

Failed API requests are automatically retried before reporting an error.

### Local Cache

The most recent successful weather data is stored locally and reused during temporary API outages.

### Graceful Degradation

Short-term Open-Meteo connectivity issues will not immediately break your weather dashboard or automations.

---

## Diagnostics

The integration includes a dedicated diagnostics system.

### Diagnostic Sensors

- API Problem
- API Response Time
- Weather Model
- Last Successful Update

### Diagnostic Attributes

The API Problem entity exposes:

- Connection Status
- Cached Data Status
- Last Success Timestamp
- Last Error
- Response Time

### Downloadable Diagnostics

Home Assistant diagnostics include:

- API metadata
- Cache status
- Response timings
- Integration configuration
- Weather model information

Location coordinates are automatically redacted before diagnostics are exported.

---

## Excluded Data

This integration focuses exclusively on weather information.

The following datasets are intentionally excluded:

- Air Quality Index (AQI)
- European Air Quality Index (EAQI)
- Air Pollution Measurements
- Pollen Forecasts
- Soil Temperature
- Soil Moisture
- Vapour Pressure Deficit (VPD)
- Evapotranspiration (ET)
- Reference Evapotranspiration (ET₀)

These are better suited for dedicated integrations.

---

## Configuration

### Initial Setup

1. Open **Settings → Devices & Services**
2. Select **Add Integration**
3. Search for **Open-Meteo Weather**
4. Enter your location
5. Select optional sensor groups
6. Select your preferred weather model
7. Complete setup

### Available Options

The integration can be reconfigured at any time.

Options include:

- Latitude
- Longitude
- Weather Model
- Daily Forecast Length
- Hourly Forecast Length
- Update Interval
- Optional Sensor Groups

---

## Weather Models

Open-Meteo combines weather data from multiple providers.

Supported model options include:

- Automatic / Best Match
- MET Norway
- DWD ICON
- ECMWF
- NOAA GFS

By default, Open-Meteo automatically selects the most appropriate model for the configured location.

---

## Installation

### HACS

1. Open HACS
2. Add this repository as a custom repository
3. Install **Open-Meteo Weather**
4. Restart Home Assistant
5. Add the integration from Devices & Services

### Manual Installation

1. Download the latest release
2. Copy `custom_components/open_meteo_weather` into your Home Assistant `custom_components` directory
3. Restart Home Assistant
4. Add the integration from Devices & Services

---

## Data Source

Weather forecasts and weather observations are provided by Open-Meteo.

- Open-Meteo
- Weather Forecast API

---

## License

This project is licensed under the MIT License.

See the LICENSE file for details.
