# Greeting and weather card for Home Assistant: technical explanation

`example_weather_card.py` is a generic example. It contains no names, addresses or real sensors. Replace the values in CAPITALS.

## 1. What the card needs
Entities that must exist in Home Assistant:
- A weather entity (`weather.*`) from any weather integration.
- Optional alert sensors (`binary_sensor.*`). Missing or off sensors leave the card teal.

Frontend requirement: the button-card card, installed from HACS (HACS → Frontend → button-card).

- Display: formatted text using HTML and CSS.
- Rules: an hour-based greeting and a background color based on alerts.

## 2. Card structure
Home Assistant shows cards from YAML or JSON configuration. This card is a `custom:button-card`. It is a frontend card installed through HACS, not a Home Assistant integration. It allows JavaScript templates inside `[[[ ... ]]]`.

| Field | Purpose |
|---|---|
| `entity` | The entity the card reads from, here the weather entity |
| `triggers_update` | Entities that cause the card to re-render when they change |
| `styles.card` | CSS for the card itself: corner radius, padding, background |
| `custom_fields.body` | The inner content, built in JavaScript |

## 3. What the JavaScript does
- `states[...]` and `entity` are objects provided by Home Assistant. `states` holds all entities, and `entity` is the card's own entity.
- Greeting: checks `new Date().getHours()` with if/else conditions.
- Date: `toLocaleDateString('en-US', ...)` shows the weekday, day and month.
- Temperature: `Math.round` rounds the number.
- Weather state: the `labels` map translates the Home Assistant state into a label.
- Background: if any alert sensor is `on`, the background is red. Otherwise it is teal.

## 4. Getting it onto a dashboard
1. Generate the JSON: `python example_weather_card.py > card.json`.
2. Paste the card into the dashboard editor (YAML mode), inside the section you want.
3. Check it in the browser. Fix and paste again if needed.

For a dashboard managed in code, do the same through a script that updates the configuration via the Home Assistant API. Back up the live dashboard before overwriting it.

## 5. Common mistakes
- **Wrong characters:** keep `json.dumps` output readable and check encoding when pasting.
- **Braces in f-strings:** JavaScript braces must be doubled (`{{` and `}}`) or Python will try to interpret them.
- **Empty card:** check the entity name in Developer Tools, States.
- **Card does not update:** add the entity to `triggers_update`.
- **JavaScript syntax error:** the card disappears without a message. Check the browser console.

## 6. Matching the live design
The card uses the same values as the live card: gradient colors, 22px radius, shadow, 18px padding, white text, font sizes, and a single `body` grid area. The three `show_*` fields are `false` so button-card does not print the entity name, icon or state. Remove them and the card will show extra text.

## 7. What this example does not cover
- The tests check only the generated JSON. The card has not been rendered in a real Home Assistant instance from this repository.
- The live dashboard that inspired this example uses extra styling (`card_mod`). This example does not.
