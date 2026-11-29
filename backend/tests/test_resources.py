"""resources.md: curated articles and videos per chapter, shown on the material's Articles tab."""

import pytest
from django.core.management import call_command
from django.core.management.base import CommandError

from apps.content.mdformat import parse, validate

GOOD = """---
material: demo
chapter: 1A
searched: 2026-11-29
---

# Articles and videos

## English articles {#en-articles}

- [USB explained](https://example.com/usb)
  - source: Example Tech
  - score: 9
  - published: 2024-03
  - summary: Covers every USB generation with speeds and connector photos.

- [Cable types](https://example.org/cables?x=1)
  - source: Example Org
  - score: 7
  - summary: Short overview.

## English videos {#en-videos}

- [USB in 10 minutes](https://www.youtube.com/watch?v=abc123)
  - source: Some Channel
  - score: 8
  - duration: 10:42
  - summary: Clear walkthrough with real connectors.

## Hungarian articles {#hu-articles}

## Hungarian videos {#hu-videos}
"""


def doc_and_issues(text):
    doc, issues = parse.parse_resources(text)
    return doc, issues + validate.validate_resources(doc)


def test_parse_good_file():
    doc, issues = doc_and_issues(GOOD)
    assert issues == []
    assert doc.meta["searched"].isoformat() == "2026-11-29"
    assert [len(doc.sections[k]) for k in ("en-articles", "en-videos", "hu-articles", "hu-videos")] == [2, 1, 0, 0]
    r = doc.sections["en-articles"][0]
    assert (r.title, r.url, r.source, r.score, r.published) == ("USB explained", "https://example.com/usb", "Example Tech", 9, "2024-03")
    assert doc.sections["en-videos"][0].duration == "10:42"


def test_empty_and_missing_sections_are_fine():
    doc, issues = doc_and_issues("---\nmaterial: demo\nchapter: 1A\n---\n\n## English articles {#en-articles}\n")
    assert issues == [] and all(not items for items in doc.sections.values())


@pytest.mark.parametrize(
    "change,message",
    [
        (("score: 7", "score: 6"), "below 7"),
        (("score: 7", "score: eleven"), "whole number"),
        (("https://example.org/cables?x=1", "ftp://example.org/x"), "http(s) URL"),
        (("https://example.org/cables?x=1", "https://example.com/usb"), "duplicate URL"),
        (("  - summary: Short overview.", "  - summary:"), "summary is empty"),
        (("  - source: Example Org", "  - author: Someone"), "unknown resource field"),
        (("{#hu-videos}", "{#de-videos}"), "unknown section"),
        (("  - duration: 10:42", "  - duration: ten minutes"), "duration must be"),
        (("Short overview.", "Short overview.\nsome stray text"), "unexpected line"),
    ],
)
def test_validation_errors(change, message):
    doc, issues = doc_and_issues(GOOD.replace(*change))
    assert any(message in i.message for i in issues), [i.message for i in issues]


def test_at_most_ten_per_section():
    items = "".join(f"- [A{i}](https://example.com/{i})\n  - source: S\n  - score: 8\n  - summary: ok\n" for i in range(11))
    _, issues = doc_and_issues(f"---\nmaterial: demo\nchapter: 1A\n---\n## English articles {{#en-articles}}\n{items}")
    assert any("at most 10" in i.message for i in issues)


def test_api_and_check_command(client_logged_in, chapter, settings):
    r = client_logged_in.get("/api/materials/demo/resources/")
    assert r.status_code == 200
    (first,) = r.json()
    assert first["chapter"] == "1A" and first["exists"] is False and first["count"] == 0
    assert [s["id"] for s in first["sections"]] == ["en-articles", "en-videos", "hu-articles", "hu-videos"]

    folder = settings.CONTENT_ROOT / "demo" / "1A"
    folder.mkdir(parents=True)
    with pytest.raises(CommandError, match="does not exist"):
        call_command("check_resources", "demo", "1A")
    (folder / "resources.md").write_text(GOOD, encoding="utf-8")
    call_command("check_resources", "demo", "1A")

    (first,) = client_logged_in.get("/api/materials/demo/resources/").json()
    assert first["exists"] is True and first["count"] == 3 and first["searched"] == "2026-11-29"
    video = first["sections"][1]
    assert video["title"] == "English videos" and video["kind"] == "video" and video["items"][0]["duration"] == "10:42"

    (folder / "resources.md").write_text(GOOD.replace("score: 7", "score: 5"), encoding="utf-8")
    with pytest.raises(CommandError, match="problem"):
        call_command("check_resources", "demo", "1A")
