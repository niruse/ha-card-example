# ha-card-example

A generic example of a greeting and weather card for a Home Assistant dashboard.
It generates a `custom:button-card` configuration. It contains no real names, addresses or sensors.

## Requirements

**To generate the JSON**
- Python 3.9 or newer. Standard library only, no packages to install.

**On Home Assistant**
- A weather entity (`weather.*`) from any weather integration. If it is missing, the card shows `—` for the temperature and an empty weather label.
- Optional: binary sensors (`binary_sensor.*`) for alerts. A sensor that is missing or off does not turn the card red.
- The **button-card** Lovelace card. It is a frontend card, not a Home Assistant integration. Install it through HACS: HACS → Frontend → search "button-card" → Download, then reload the browser. HACS itself must be installed first.

## Usage
1. Replace the values in CAPITALS at the top of `example_weather_card.py` with your entity IDs and display name.
2. Generate the card: `python example_weather_card.py > card.json`
3. Check the result in the dashboard editor before saving.

Detailed explanation: [EXPLANATION.md](EXPLANATION.md).

## Deploying to a live dashboard
1. Back up the current dashboard configuration first (dashboard → edit → raw configuration editor → copy everything into a file).
2. Paste the card from `card.json` into the section you want, in the raw configuration editor.
3. Save and reload the dashboard. If the card is missing, open the browser console and look for errors.

Do not overwrite a live dashboard without a backup.

## Limitations
- The tests check only the generated JSON. They do not render the card in Home Assistant.
- The card does not use `card_mod` or any other styling add-on. Only button-card styles are used.

## Tests
`python -I -m unittest discover -s tests -v`
