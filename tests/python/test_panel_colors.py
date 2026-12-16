"""Popup content must stay readable when the bar is transparent."""

from pathlib import Path
import re
import unittest


PANEL = Path(__file__).resolve().parents[2] / "Panel.qml"


class PanelColorTests(unittest.TestCase):
    def setUp(self):
        self.source = PANEL.read_text(encoding="utf-8")

    def test_popup_does_not_use_wallpaper_adaptive_bar_foreground(self):
        # barForeground follows the wallpaper behind a transparent bar and can
        # turn dark, while the popup keeps its own dark surface.
        popup = self.source[self.source.index("Ui.KeyboardPanel {"):]
        self.assertNotIn("barForeground", popup)
        self.assertIn("panelForeground", popup)

    def test_battery_tone_uses_panel_foreground(self):
        tone = re.search(r"function toneColor\(tone\) \{.*?\n    \}", self.source, re.S)
        self.assertIsNotNone(tone)
        self.assertNotIn("barForeground", tone.group(0))


if __name__ == "__main__":
    unittest.main()
