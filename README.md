# WestfalenWIND Home Assistant Integration

[![Latest release](https://img.shields.io/github/v/release/EnergieDock/ha-wws?label=release&color=00e5ff)](https://github.com/Mastershort/ha-wws/releases)
[![Home Assistant Marketplace](https://img.shields.io/badge/Marketplace-default-41BDF5?logo=homeassistant&logoColor=white)](https://www.home-assistant.io/integrations/marketplace/)

### The official home assistant integration for the dynamic electricity tariff by WestfalenWIND

WestfalenWIND Ökostrom smart is a dynamic electricity tariff by WestfalenWIND. 
The integration connects to the WestfalenWIND cloud API using the customer's
account credentials and provides sensors for current and upcoming energy
prices as well as energy consumption for the contract/metering point linked
to the account. The integration is set up via the UI (config flow) and uses
cloud polling.

| | |
---|---
title | WestfalenWIND Ökostrom smart
description | Instructions on how to integrate WestfalenWIND Ökostrom smart within Home Assistant
ha_categories | energy.energy_prices, sensors
ha_release | 2026.12.0
ha_iot_class | Cloud Polling
ha_config_flow | true
ha_codeowners | @ed-julian, @dennis-schoen
ha_domain | wws
ha_platforms | sensor
ha_integration_type | service
ha_quality_scale | bronze

> [!NOTE]
> The **WestfalenWIND Ökostrom smart Home Assistant Integration** provides sensors with the current energy prices and your own energy consumption from the dynamic tariff of your WestfalenWIND Ökostrom smart account.
> With it, you can see the **dynamic quarter-hour prices** in Home Assistant and adjust your **consumption** to them, for example with automations.

## Use cases

- ⚡ **Smart Energy Management** | Start energy-intensive appliances or charge your electric vehicle when the current price is low, using automations that trigger on the price sensors.
- 💶 **Price Overview** | Compare the current price with the next price to decide whether it is worth waiting.
- 📈 **Consumption Monitoring** | See how much you consumed in a 15-minute interval of the previous day, in the same resolution as the prices.

## Prerequisites

You need an account for the [WestfalenWIND Ökostrom smart app](https://play.google.com/store/apps/details?id=de.energiedock.dynamit_app.wws&hl=de). If you don't have an account yet, you can register in the app or at [web.wws.dynatarif.de](https://web.wws.dynatarif.de/).

<!-- ha-marketplace:exclude-start -->
## Installation

### Add this repository directly to your Home Assistant
[![Open your Home Assistant instance and open the ha-wws repository in the Marketplace.](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=EnergieDock&repository=ha-wws&category=integration)
<!-- ha-marketplace:exclude-end -->

## Configuration

### Configuration Steps
1. Browse to your Home Assistant instance.
2. Go to Settings > Marketplace.
4. Search for ha-wws and select it.
5. Install the integration.
6. Follow the instructions on screen to complete the setup.

> Username: The email address you use to log in to your WestfalenWIND Ökostrom smart account.

> Password: The password of your account.

## Data updates

The integration polls the WestfalenWIND Ökostrom smart API every 15 minutes to update the data in Home Assistant.

The prices for the following day are published every day around **14:00 UTC**. They become available in Home Assistant with the next update after that.

## Known limitations

- The integration only provides sensors. It doesn't provide actions or controls.
- Home Assistant only has the values from the day you set up the integration. Earlier prices and consumption are not imported into the history or the statistics.
- Every 15 minutes, the integration retrieves the 192 most recent quarter-hour price periods (48 hours) from the service and replaces the previous data in the price sensor’s attributes. Until the prices for the following day are published, they refer to yesterday and today. After the next update following the publication (around 14:00 UTC), they refer to today and tomorrow.
- If no measurements are available for your account, the consumption sensor has no value.

## Sensors

The integration creates the following sensors. All of them belong to one device.

| | |
|---|---|
| ⚡ **Current energy price** | The price per `kWh` in the current quarter-hour, in `€/kWh`. |
| 🕑 **Next energy price** | The price per `kWh` in the next quarter-hour, in `€/kWh`. |
| 📈 **Yesterday's consumption** | Your consumption in `kWh`. The day is split into 15-minute intervals, like the prices. The sensor shows the interval that matches the current time on the previous day. |
| ℹ️ **Last updated** | A diagnostic sensor with the time of the last successful data update. |

## Removing the integration

This integration follows standard integration removal steps.

### To remove an integration instance from Home Assistant
1. Go to Settings > Devices & services and select the integration.
2. Next to the entry you want to remove, select the three dots  menu. Then, select Delete.
Depending on the integration, the entries are listed under one of the following headings:
Devices
Hubs
Services
Integration entries
3. To confirm, select Delete.
Home Assistant also deletes the devices and entities of the entry.
4. If Home Assistant asks you to restart, restart Home Assistant.
5. If Home Assistant asks whether to also delete the application credentials, select Remove or Keep.
If you keep them, Home Assistant uses them automatically when you add the integration again.
To delete them later, refer to Deleting application credentials.
