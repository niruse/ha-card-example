# ha-card-example

A generic greeting and weather card for a Home Assistant dashboard. The design matches a live card built with `custom:button-card`.
It contains no real names, addresses or sensors. All entity IDs are placeholders.

## What the card shows
- Gradient background: teal normally, red when any alert sensor is `on`.
- Greeting by hour, the date, the temperature, the weather label and the humidity.
- Status chip: number of active alerts, or "Home is fine".
- Optional boiler temperature chip.
- No name, icon or state text (`show_name`, `show_icon`, `show_state` are `false`).

## Requirements

**To generate the JSON**
- Python 3.9 or newer. Standard library only.

**In Home Assistant**
1. **A weather entity** (`weather.*`) from any weather integration. Check it in Developer tools → States. The card reads `temperature`, `humidity` and the state. Without it the card shows `—`.
2. **Alert sensors** (`binary_sensor.*`), optional. A missing or `off` sensor leaves the background teal. Each one you add to `ALERT_ENTITIES` must exist, or it is simply never `on`.
3. **A boiler sensor** (`sensor.*`), optional. Set `BOILER_ENTITY` to it, or leave `None` to hide the chip.
4. **The button-card card**, version 7.0.1 (the version the live design was built and tested with). It is a frontend card, not a Home Assistant integration.
   - Install HACS first if it is missing.
   - In HACS: Frontend → search "button-card" → Download. Pick version 7.0.1 if the list offers it.
   - Reload the browser. If the card still does not render, clear the cache and reload again.

## Usage
1. Edit the placeholders at the top of `example_weather_card.py`: `WEATHER_ENTITY`, `ALERT_ENTITIES`, `BOILER_ENTITY`, `DISPLAY_NAME`, and optionally `TAP_PATH`.
2. Generate the card: `python example_weather_card.py > card.json`
3. Open the dashboard editor, switch to the raw configuration editor, and paste the card from `card.json` into the section you want.
4. Save and check the dashboard.

Detailed explanation: [EXPLANATION.md](EXPLANATION.md).

## Deploying to a live dashboard
1. Back up the current dashboard configuration first. Copy the whole raw configuration into a file.
2. Paste the card, then save and reload.
3. If the card does not show, open the browser console and look for errors.

Do not overwrite a live dashboard without a backup.

## Differences from the live card
- Text direction is left to right (English). The live card uses right to left (Hebrew).
- Text is English, and the weather labels are translated to English.
- `TAP_PATH` is empty, so tapping does nothing. The live card navigates to another view.

## Limitations
- The tests check only the generated JSON and the JavaScript logic in isolation. They do not render the card in a real Home Assistant instance. That has not been tested from this repository.

## Tests
`python -I -m unittest discover -s tests -v`
