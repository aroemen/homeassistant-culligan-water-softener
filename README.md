# homeassistant-culligan-water-softener
Home Assistant specific integration for Culligan Water Softeners

# Culligan Water Softener Integration for Home Assistant

`Culligan Water Softener` is a _custom component_ for [Home Assistant](https://www.home-assistant.io/). The integration allows you to pull data for you Culligan supported water softener from the Culligan IoT and Ayla Networks servers.

It creates sensors and controls for supported Culligan water softeners. Data refreshes at the configured update interval (default: 30 seconds):
- Connection Status - whether the softener is connected to Ayla Networks
- Date/time - date and time set on water softener
- Last regeneration - the day of last regeneration
- Days of Salt Remaining - the day on which the end of salt is predicted
- Salt level - salt level load in percentage
- Today water usage - water used today
- Water current flow - current flow of water
- Water usage daily average - computed average by softener of daily usage
- Available water - water available to use before next regeneration

Display units (imperial or metric) are chosen during setup and can be changed later in the integration options. Values reported by Culligan are in imperial units; Home Assistant converts them for display (gallons → liters, pounds → kilograms, gpm → L/min).

## Installation

Install through HACS, or copy `custom_components/culligan` into the `custom_components` directory in your Home Assistant configuration.

## Configuration
To add a Culligan water softener to Home assistant, go to Settings and click "+ ADD INTEGRATION" button. From list select "Culligan Water Softener" and click it, in displayed window you must enter:
- Username - Culligan application username
- Password - Culligan application password
- Region - Europe or everywhere else (Ayla uses different servers in the EU)
- Update interval - data refresh interval in seconds (default 30)
- Units - Imperial (gallons, pounds) or Metric (liters, kilograms)

The update interval and units can be changed later via the integration's "Configure" button.

## Development

This repository uses mise to manage Python and uv. Install the pinned tools and set up the uv environment, then run the tests:

```sh
mise install
mise run setup
mise run test
```

The development environment targets Python 3.14.5, matching [Home Assistant Core's development version](https://github.com/home-assistant/core/blob/dev/.python-version). Home Assistant Core requires Python 3.14.2 or newer on its current development branch ([`pyproject.toml`](https://github.com/home-assistant/core/blob/dev/pyproject.toml)). uv manages the virtual environment and dependencies.

## License
[MIT](https://choosealicense.com/licenses/mit/)