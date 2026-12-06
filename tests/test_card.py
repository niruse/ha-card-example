import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import example_weather_card as ex  # noqa: E402


class CardTests(unittest.TestCase):
    def setUp(self):
        self.card = ex.greeting_card()

    def test_output_is_json_serializable(self):
        text = json.dumps(self.card)
        self.assertEqual(json.loads(text)["type"], "custom:button-card")

    def test_triggers_include_weather_and_alerts(self):
        triggers = self.card["triggers_update"]
        self.assertIn(ex.WEATHER_ENTITY, triggers)
        for alert in ex.ALERT_ENTITIES:
            self.assertIn(alert, triggers)

    def test_body_template_is_wrapped(self):
        body = self.card["custom_fields"]["body"]
        self.assertTrue(body.startswith("[[[ ") and body.endswith(" ]]]"))

    def test_background_uses_both_colors(self):
        bg = self.card["styles"]["card"][2]["background"]
        self.assertIn(ex.RED, bg)
        self.assertIn(ex.TEAL, bg)

    def test_greeting_is_in_english(self):
        self.assertIn("Good morning", self.card["custom_fields"]["body"])


if __name__ == "__main__":
    unittest.main()
