"""Example: a greeting and weather card for a Home Assistant dashboard (generic, no personal data).

Mirrors the design of a live "hero" card built with custom:button-card (v7.0.1):
- gradient background, red when any alert sensor is on,
- greeting by hour, date, temperature, weather label, humidity,
- status chips: active alerts (or "home ok") and an optional boiler temperature.

Replace the placeholders in CAPITALS before using it.
Run:  python example_weather_card.py > card.json
"""
import json

# --- entities (replace) ------------------------------------------------------------
WEATHER_ENTITY = "weather.YOUR_WEATHER_ENTITY"
ALERT_ENTITIES = ["binary_sensor.YOUR_ALERT_SENSOR"]   # any sensors that turn the card red
BOILER_ENTITY = None                                   # e.g. "sensor.YOUR_BOILER_TEMP", or None
DISPLAY_NAME = "YOUR_NAME"
TAP_PATH = None                                        # e.g. "/lovelace/YOUR_VIEW", or None

# --- palette (same as the live design) -----------------------------------------------
TEAL, TEAL_DARK = "#29c5c8", "#0e8a8e"
RED, RED_DARK = "#e5484d", "#b3261e"
TEAL_GRADIENT = f"linear-gradient(135deg, {TEAL_DARK}, {TEAL})"
RED_GRADIENT = f"linear-gradient(135deg, {RED_DARK}, {RED})"

# Weather state (from Home Assistant) -> label.
WEATHER_LABELS = {
    "sunny": "Sunny", "clear-night": "Clear night", "partlycloudy": "Partly cloudy", "cloudy": "Cloudy",
    "rainy": "Rainy", "pouring": "Heavy rain", "lightning": "Thunderstorm", "lightning-rainy": "Storm",
    "fog": "Fog", "windy": "Windy", "windy-variant": "Windy", "snowy": "Snow", "hail": "Hail",
    "exceptional": "Exceptional",
}

# --- shared styling (same values as the live card) -------------------------------------
BASE_CARD = [
    {"border-radius": "22px"},
    {"direction": "ltr"},            # live card uses rtl; English text reads left to right
    {"box-shadow": "0 6px 18px rgba(0,0,0,.18)"},
]

# Runs in the browser on every update. `states`, `entity` and `hass` are provided by button-card.
BACKGROUND_JS = (
    f"const alerts = {json.dumps(ALERT_ENTITIES)};"
    " const on = alerts.filter(id => states[id] && states[id].state === 'on');"
    f" return on.length ? '{RED_GRADIENT}' : '{TEAL_GRADIENT}';"
)

BODY_JS = f"""
const ok = s => s && !['unknown', 'unavailable'].includes(s.state);
const num = s => ok(s) && !isNaN(parseFloat(s.state)) ? parseFloat(s.state) : null;
const labels = {json.dumps(WEATHER_LABELS)};
const alerts = {json.dumps(ALERT_ENTITIES)};
const on = alerts.filter(id => states[id] && states[id].state === 'on');
const h = new Date().getHours();
const hello = h < 5 ? 'Good night' : h < 12 ? 'Good morning' : h < 17 ? 'Good afternoon' : h < 21 ? 'Good evening' : 'Good night';
const date = new Date().toLocaleDateString('en-US', {{weekday: 'long', day: 'numeric', month: 'long'}});
const w = entity || {{attributes: {{}}}};
const t = w.attributes.temperature, hum = w.attributes.humidity;
const boiler = {json.dumps(BOILER_ENTITY)} ? num(states[{json.dumps(BOILER_ENTITY)}]) : null;
const chip = (icon, text) => `<div style="display:flex;align-items:center;gap:6px;background:rgba(255,255,255,.18);border-radius:999px;padding:6px 12px;font-size:13px;font-weight:700;white-space:nowrap">
  <ha-icon icon="${{icon}}" style="--mdc-icon-size:16px"></ha-icon>${{text}}</div>`;
const status = on.length
  ? chip('mdi:alert', on.length + ' active alerts')
  : chip('mdi:shield-check', 'Home is fine');
return `<div style="text-align:left">
  <div style="font-size:13px;opacity:.9">${{date}}</div>
  <div style="font-size:26px;font-weight:900;margin-top:2px">${{hello}}, {DISPLAY_NAME}</div>
  <div style="display:flex;align-items:center;gap:14px;margin-top:14px">
    <div style="font-size:44px;font-weight:900;direction:ltr;line-height:1">${{t !== undefined ? Math.round(t) + '°' : '—'}}</div>
    <div><div style="font-size:16px;font-weight:700">${{labels[w.state] || w.state || ''}}</div>
      <div style="font-size:12px;opacity:.9">Humidity ${{hum ?? '—'}}%</div></div>
  </div>
  <div style="display:flex;flex-wrap:wrap;gap:8px;margin-top:14px">${{status}}${{boiler !== null ? chip('mdi:water-boiler', 'Boiler ' + Math.round(boiler) + '°') : ''}}</div>
</div>`;
"""


def greeting_card() -> dict:
    triggers = [WEATHER_ENTITY, *ALERT_ENTITIES] + ([BOILER_ENTITY] if BOILER_ENTITY else [])
    card = {
        "type": "custom:button-card",
        "show_name": False,
        "show_icon": False,
        "show_state": False,
        "tap_action": {"action": "navigate", "navigation_path": TAP_PATH} if TAP_PATH else {"action": "none"},
        "hold_action": {"action": "none"},
        "entity": WEATHER_ENTITY,
        "triggers_update": triggers,
        "custom_fields": {"body": f"[[[ {BODY_JS} ]]]"},
        "styles": {
            "card": [*BASE_CARD, {"padding": "18px"}, {"color": "#fff"},
                     {"background": f"[[[ {BACKGROUND_JS} ]]]"}],
            "grid": [{"grid-template-areas": '"body"'}],
            "custom_fields": {"body": [{"justify-self": "stretch"}]},
        },
    }
    return card


if __name__ == "__main__":
    print(json.dumps(greeting_card(), indent=2))
