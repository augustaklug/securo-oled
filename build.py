"""Writes securo-plugin.json: true-black themes for OLED screens.

In dark mode the page, the cards and the menu are #000000, so those pixels
stay off. Each theme differs only in its accent hue. In light mode a theme
sets the accent alone and leaves the rest to Securo's own look.

Run `python build.py` after a change; tests/test_manifest.py fails if the
manifest on disk is not what this file writes.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

ROOT = Path(__file__).parent
BLACK = "#000000"
RADIUS = 0.5

# key, name (pt-BR, en), accent hue; None is the theme without a hue
THEMES = [
    ("oled-mono", "OLED Mono", "OLED Mono", None),
    ("oled-azul", "OLED Azul", "OLED Blue", 250),
    ("oled-esmeralda", "OLED Esmeralda", "OLED Emerald", 160),
    ("oled-ambar", "OLED Âmbar", "OLED Amber", 75),
    ("oled-violeta", "OLED Violeta", "OLED Violet", 300),
    ("oled-rosa", "OLED Rosa", "OLED Pink", 0),
]
#: The twelve chart hues, as steps from the accent's: every hue once, neighbours far apart.
CHART_HUES = [(i * 150) % 360 for i in range(12)]


def oklch(lightness: float, chroma: float, hue: float) -> str:
    """An OKLCH color as #RRGGBB, clipped to sRGB."""
    a = chroma * math.cos(math.radians(hue))
    b = chroma * math.sin(math.radians(hue))
    l = (lightness + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m = (lightness - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s = (lightness - 0.0894841775 * a - 1.2914855480 * b) ** 3
    linear = (
        4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
        -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
        -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s,
    )
    channels = []
    for value in linear:
        value = min(1.0, max(0.0, value))
        value = 12.92 * value if value <= 0.0031308 else 1.055 * value ** (1 / 2.4) - 0.055
        channels.append(round(value * 255))
    return "#%02X%02X%02X" % tuple(channels)


def dark(hue: float | None) -> dict[str, str]:
    start = 250 if hue is None else hue
    colors = {
        "background": BLACK,
        # Off-white, not #FFFFFF: pure white on pure black blooms on an OLED panel.
        "foreground": oklch(0.93, 0, 0),
        "card": BLACK,
        "primary": oklch(0.93, 0, 0) if hue is None else oklch(0.80, 0.13, hue),
        "primary-foreground": BLACK,
        # The only fills that light up: hovered rows, chips, the track of a progress bar.
        "muted": oklch(0.20, 0, 0),
        "muted-foreground": oklch(0.72, 0, 0),
        # Cards are as black as the page, so this line is what separates them.
        "border": oklch(0.30, 0, 0),
        "chart-1": oklch(0.78, 0, 0) if hue is None else oklch(0.80, 0.13, hue),
    }
    for i in range(1, 12):
        colors[f"chart-{i + 1}"] = oklch(0.76, 0.12, (start + CHART_HUES[i]) % 360)
    colors["chart-muted"] = oklch(0.50, 0, 0)
    # Money in and out differ in lightness as well as hue, for people who confuse red and green.
    colors["chart-income"], colors["chart-expense"] = oklch(0.82, 0.15, 155), oklch(0.66, 0.17, 25)
    return colors


def light(hue: float | None) -> dict[str, str]:
    accent = oklch(0.25, 0, 0) if hue is None else oklch(0.48, 0.14, hue)
    return {"primary": accent, "primary-foreground": "#FFFFFF", "chart-1": accent}


def manifest() -> dict:
    themes = [
        {"key": key, "name": {"en": en, "pt-BR": pt}, "light": light(hue), "dark": dark(hue), "radius": RADIUS}
        for key, pt, en, hue in THEMES
    ]
    return {
        "id": "augustaklug/securo-oled",
        "name": {"en": "OLED black", "pt-BR": "Preto OLED"},
        "description": {
            "en": "True-black dark themes for OLED and AMOLED screens: page, cards and menu at #000000, in six accent colors.",
            "pt-BR": "Temas escuros de preto verdadeiro para telas OLED e AMOLED: página, cartões e menu em #000000, em seis cores de acento.",
        },
        "version": "0.1.0",
        "repository": "https://github.com/augustaklug/securo-oled",
        "license": "AGPL-3.0-only",
        "min_securo_version": "0.24.0",
        "contributes": {"themes": themes},
    }


def rendered() -> str:
    return json.dumps(manifest(), indent=2, ensure_ascii=False) + "\n"


if __name__ == "__main__":
    (ROOT / "securo-plugin.json").write_text(rendered(), encoding="utf-8", newline="\n")
    print(f"securo-plugin.json: {len(THEMES)} themes")
