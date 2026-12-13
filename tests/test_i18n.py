from string import Formatter

import pytest

from jobradar.i18n import (
    DEFAULT_LOCALE,
    available_locales,
    load_messages,
    resolve_locale,
    t,
)


def _placeholders(template: str) -> set[str]:
    return {field for _, field, _, _ in Formatter().parse(template) if field}


def test_english_is_available() -> None:
    assert DEFAULT_LOCALE in available_locales()


def test_translates_with_placeholders() -> None:
    assert t("job.match_score", score=87) == "87/100"


@pytest.mark.parametrize(
    ("code", "expected"),
    [(None, "en"), ("", "en"), ("en", "en"), ("en-US", "en"), ("EN_gb", "en"), ("xx", "en")],
)
def test_resolve_locale(code: str | None, expected: str) -> None:
    assert resolve_locale(code) == expected


def test_unknown_locale_falls_back_to_english() -> None:
    assert t("common.done", locale="xx") == "Done"


def test_unknown_key_raises() -> None:
    with pytest.raises(KeyError):
        t("no.such.key")


@pytest.mark.parametrize("locale", sorted(available_locales() - {DEFAULT_LOCALE}))
def test_locale_matches_english(locale: str) -> None:
    reference = load_messages(DEFAULT_LOCALE)
    messages = load_messages(locale)
    assert messages.keys() == reference.keys()
    for key, template in messages.items():
        assert _placeholders(template) == _placeholders(reference[key]), key
