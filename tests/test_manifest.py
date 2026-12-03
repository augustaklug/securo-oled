"""The manifest on disk: what build.py writes, readable, and accepted by Securo.

The checks repeat Securo's own contrast rules (backend/app/plugins/manifest.py)
and add what this plugin promises: true black on the large surfaces. The last test runs Securo's
validator itself and needs a backend checkout with its dependencies:
SECURO_BACKEND=/path/to/securo/backend. It is skipped otherwise.
"""
import json
import os
import pathlib
import re
import sys

import pytest

import build

ROOT = pathlib.Path(__file__).parent.parent
MANIFEST = json.loads((ROOT / "securo-plugin.json").read_text(encoding="utf-8"))
THEMES = MANIFEST["contributes"]["themes"]
DARK = [(theme["key"], theme["dark"]) for theme in THEMES]
LIGHT = [(theme["key"], theme["light"]) for theme in THEMES]
IDS = [theme["key"] for theme in THEMES]
BLACK = "#000000"

#: The tokens a Securo theme may color (THEME_TOKENS in the backend and the frontend).
TOKENS = (
    {"background", "foreground", "card", "primary", "primary-foreground", "muted", "muted-foreground", "border"}
    | {f"chart-{n}" for n in range(1, 13)}
    | {"chart-muted", "chart-income", "chart-expense"}
)
#: Text Securo requires at 4.5:1, plus secondary text on the muted fill and the accent used as text.
TEXT_PAIRS = [
    ("foreground", "background"),
    ("muted-foreground", "background"),
    ("primary-foreground", "primary"),
    ("muted-foreground", "muted"),
    ("foreground", "muted"),
    ("primary", "background"),
]
#: Securo's own light page and card, which a theme's light mode keeps (DEFAULT_THEME_COLORS in the backend).
SECURO_LIGHT = ("#F8F9FB", "#FFFFFF")
#: Chart marks, held to the 3:1 of WCAG 1.4.11 against the card they are drawn on.
MARKS = [f"chart-{n}" for n in range(1, 13)] + ["chart-income", "chart-expense"]


def luminance(color: str) -> float:
    n = int(color[1:], 16)

    def channel(value: int) -> float:
        c = value / 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    return 0.2126 * channel(n >> 16 & 255) + 0.7152 * channel(n >> 8 & 255) + 0.0722 * channel(n & 255)


def contrast(a: str, b: str) -> float:
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def test_the_manifest_is_what_build_writes():
    assert (ROOT / "securo-plugin.json").read_text(encoding="utf-8") == build.rendered()


def test_theme_keys_are_unique():
    keys = [theme["key"] for theme in THEMES]
    assert len(keys) == len(set(keys))


@pytest.mark.parametrize(("key", "colors"), DARK, ids=IDS)
def test_dark_sets_every_token_to_a_plain_color(key, colors):
    assert set(colors) == TOKENS
    assert all(re.fullmatch(r"#[0-9A-F]{6}", value) for value in colors.values())


@pytest.mark.parametrize(("key", "colors"), DARK, ids=IDS)
def test_page_and_cards_are_true_black(key, colors):
    # The point of the plugin: the large surfaces keep their pixels off.
    assert colors["background"] == colors["card"] == BLACK


@pytest.mark.parametrize(("key", "colors"), DARK, ids=IDS)
def test_text_is_readable(key, colors):
    failing = {f"{a} on {b}": round(contrast(colors[a], colors[b]), 2) for a, b in TEXT_PAIRS if contrast(colors[a], colors[b]) < 4.5}
    assert not failing


@pytest.mark.parametrize(("key", "colors"), DARK, ids=IDS)
def test_text_is_not_pure_white(key, colors):
    # Pure white on pure black blooms on an OLED panel.
    assert colors["foreground"] != "#FFFFFF"


@pytest.mark.parametrize(("key", "colors"), DARK, ids=IDS)
def test_chart_marks_stand_out_from_black(key, colors):
    failing = {mark: round(contrast(colors[mark], BLACK), 2) for mark in MARKS if contrast(colors[mark], BLACK) < 3}
    assert not failing


@pytest.mark.parametrize(("key", "colors"), DARK, ids=IDS)
def test_income_and_expense_differ_in_lightness(key, colors):
    assert contrast(colors["chart-income"], colors["chart-expense"]) >= 1.5


@pytest.mark.parametrize(("key", "colors"), LIGHT, ids=IDS)
def test_light_sets_only_the_accent_and_it_reads_on_securos_own_look(key, colors):
    assert set(colors) == {"primary", "primary-foreground", "chart-1"}
    assert contrast(colors["primary-foreground"], colors["primary"]) >= 4.5
    assert all(contrast(colors["primary"], ground) >= 4.5 for ground in SECURO_LIGHT)


@pytest.mark.skipif(not os.environ.get("SECURO_BACKEND"), reason="set SECURO_BACKEND to a Securo backend checkout")
def test_securo_accepts_the_manifest():
    # Importing Securo's settings needs these; the same synthetic values its own tests use.
    os.environ.setdefault("SECRET_KEY", "synthetic-test-signing-key-not-for-production")
    os.environ.setdefault("CREDENTIALS_DIRECTORY", "")
    sys.path.insert(0, str(pathlib.Path(os.environ["SECURO_BACKEND"])))
    from app.plugins.manifest import parse_manifest

    parsed = parse_manifest(MANIFEST)
    assert parsed.id == MANIFEST["id"]
    assert not parsed.has_code
    assert len(parsed.contributes.themes) == len(THEMES)
