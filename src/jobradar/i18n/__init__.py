"""Interface translations.

English is the default and the reference locale. Each locale is a flat JSON file
in ``locales/<code>.json`` mapping message keys to strings with ``{placeholders}``.
Adding a language means adding one file; missing keys fall back to English.
"""

import json
from functools import cache
from importlib.resources import files

DEFAULT_LOCALE = "en"

_LOCALES_DIR = files(__package__) / "locales"


@cache
def available_locales() -> frozenset[str]:
    return frozenset(
        entry.name.removesuffix(".json")
        for entry in _LOCALES_DIR.iterdir()
        if entry.name.endswith(".json")
    )


@cache
def load_messages(locale: str) -> dict[str, str]:
    path = _LOCALES_DIR / f"{locale}.json"
    return json.loads(path.read_text(encoding="utf-8"))


def resolve_locale(code: str | None) -> str:
    """Map a client language code (e.g. Telegram's ``en-US``) to a supported locale."""
    if not code:
        return DEFAULT_LOCALE
    base = code.replace("_", "-").split("-")[0].lower()
    return base if base in available_locales() else DEFAULT_LOCALE


def t(key: str, locale: str = DEFAULT_LOCALE, **params: object) -> str:
    """Translate ``key`` into ``locale``, falling back to English.

    Raises KeyError if the key is missing from the English locale as well.
    """
    locale = resolve_locale(locale)
    template = load_messages(locale).get(key)
    if template is None:
        template = load_messages(DEFAULT_LOCALE)[key]
    return template.format(**params) if params else template
