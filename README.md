# ha-card-example

A generic example of a greeting and weather card for Home Assistant (`custom:button-card`).
It contains no real names, addresses or sensors.

## Usage
1. Replace the values in CAPITALS at the top of `example_weather_card.py`.
2. Generate the card: `python example_weather_card.py > card.json`
3. Paste `card.json` into the dashboard editor (YAML mode) and check it.

Detailed explanation: [EXPLANATION.md](EXPLANATION.md).

## Tests
`python -I -m unittest discover -s tests -v`

## Requirements
- Python 3.9 or newer (no external dependencies)
- Home Assistant with the button-card custom integration (HACS)
