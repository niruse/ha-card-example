"""Example: a greeting card for a Home Assistant dashboard (generic, no personal data).

Builds a Lovelace card config (custom:button-card) that shows:
- a greeting that depends on the hour,
- today's date,
- the temperature and weather state,
- a red background if any alert sensor is on.

Replace the placeholders in CAPITALS before using it.
Run:  python example_weather_card.py > card.json
"""
import json

WEATHER_ENTITY = "weather.YOUR_WEATHER_ENTITY"          # e.g. a forecast entity
ALERT_ENTITIES = ["binary_sensor.YOUR_ALERT_SENSOR"]    # any sensors that should turn the card red
DISPLAY_NAME = "YOUR_NAME"                              # shown in the greeting
RED, TEAL = "#b91c1c", "#0f766e"

# Weather state (from Home Assistant) -> label to show.
WEATHER_LABELS = {"sunny": "Sunny", "cloudy": "Cloudy", "rainy": "Rainy", "clear-night": "Clear night"}

# Runs in the browser on every update. `states` and `entity` are provided by button-card.
BODY_JS = f"""
const labels = {json.dumps(WEATHER_LABELS)};
const hour = new Date().getHours();
const hello = hour < 5 ? 'Good night' : hour < 12 ? 'Good morning' : hour < 17 ? 'Good afternoon' : hour < 21 ? 'Good evening' : 'Good night';
const date = new Date().toLocaleDateString('en-US', {{weekday: 'long', day: 'numeric', month: 'long'}});
const temp = entity && entity.attributes.temperature !== undefined ? Math.round(entity.attributes.temperature) + '°' : '—';
const label = entity ? (labels[entity.state] || entity.state) : '';
return `<div style="text-align:left;direction:ltr">
  <div style="font-size:13px;opacity:.9">${{date}}</div>
  <div style="font-size:24px;font-weight:900;margin-top:2px">${{hello}}, {DISPLAY_NAME}</div>
  <div style="display:flex;align-items:center;gap:12px;margin-top:12px">
    <div style="font-size:40px;font-weight:900">${{temp}}</div>
    <div style="font-size:16px;font-weight:700">${{label}}</div>
  </div>
</div>`;
"""

BACKGROUND_JS = (
    f"const alerts = {json.dumps(ALERT_ENTITIES)};"
    " const on = alerts.some(id => states[id] && states[id].state === 'on');"
    f" return on ? '{RED}' : '{TEAL}';"
)


def greeting_card() -> dict:
    return {
        "type": "custom:button-card",
        "entity": WEATHER_ENTITY,
        # re-render when the weather or any alert changes
        "triggers_update": [WEATHER_ENTITY, *ALERT_ENTITIES],
        "tap_action": {"action": "none"},
        "styles": {
            "card": [
                {"border-radius": "22px"},
                {"padding": "16px"},
                {"background": f"[[[ {BACKGROUND_JS} ]]]"},
                {"color": "white"},
            ],
        },
        "custom_fields": {"body": f"[[[ {BODY_JS} ]]]"},
    }


if __name__ == "__main__":
    print(json.dumps(greeting_card(), indent=2))
