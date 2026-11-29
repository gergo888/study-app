"""EPUB import: converted to PDF pages once, then the usual PDF pipeline applies."""

import io
import zipfile

import pymupdf
import pytest
from django.core.files.uploadedfile import SimpleUploadedFile

from apps.core import tables
from apps.materials import pdf, services

from .conftest import post

PARA = "<p>" + "Twisted pair cabling carries Ethernet signals over copper. " * 60 + "</p>"


# Publisher CSS like Springer's: MuPDF mis-places images with vertical-align:middle (text printed over them).
STYLE = "<style>img { vertical-align: middle; height: auto; max-width: 100%; }</style>"


def _xhtml(body: str) -> str:
    return f'<html xmlns="http://www.w3.org/1999/xhtml"><head><title>x</title>{STYLE}</head><body>{body}</body></html>'


def make_epub() -> bytes:
    """Two chapters ("Chapter 1/2"), each with two sections; chapter 1 contains a figure."""
    png = pymupdf.Pixmap(pymupdf.csRGB, pymupdf.IRect(0, 0, 400, 260), 0)
    png.set_rect(png.irect, (40, 120, 200))
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("mimetype", "application/epub+zip", compress_type=zipfile.ZIP_STORED)
        z.writestr(
            "META-INF/container.xml",
            '<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">'
            '<rootfiles><rootfile full-path="OEBPS/book.opf" media-type="application/oebps-package+xml"/></rootfiles>'
            "</container>",
        )
        z.writestr(
            "OEBPS/book.opf",
            '<?xml version="1.0"?><package xmlns="http://www.idpf.org/2007/opf" version="2.0" unique-identifier="id">'
            '<metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:title>Networking Basics</dc:title>'
            '<dc:identifier id="id">test-book</dc:identifier></metadata>'
            '<manifest><item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>'
            '<item id="c1" href="c1.xhtml" media-type="application/xhtml+xml"/>'
            '<item id="c2" href="c2.xhtml" media-type="application/xhtml+xml"/>'
            '<item id="img" href="fig.png" media-type="image/png"/></manifest>'
            '<spine toc="ncx"><itemref idref="c1"/><itemref idref="c2"/></spine></package>',
        )
        z.writestr(
            "OEBPS/c1.xhtml",
            _xhtml(
                '<h1>Chapter 1</h1><h2 id="a">Cables</h2>' + PARA * 3
                + '<p><img src="fig.png" alt="cable"/></p><p>Figure 1.1 A patch cable.</p>'
                + '<h2 id="b">Connectors</h2>' + PARA * 3
            ),
        )
        z.writestr("OEBPS/c2.xhtml", _xhtml('<h1>Chapter 2</h1><h2 id="a">Switches</h2>' + PARA * 3 + '<h2 id="b">Routers</h2>' + PARA * 3))
        z.writestr("OEBPS/fig.png", png.tobytes("png"))

        def nav(i, label, src, children=""):
            return f'<navPoint id="n{i}" playOrder="{i}"><navLabel><text>{label}</text></navLabel><content src="{src}"/>{children}</navPoint>'

        z.writestr(
            "OEBPS/toc.ncx",
            '<?xml version="1.0"?><ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1"><head/>'
            "<docTitle><text>Networking Basics</text></docTitle><navMap>"
            + nav(1, "Chapter 1", "c1.xhtml", nav(2, "Cables", "c1.xhtml#a") + nav(3, "Network\u00a0Con\u00adnectors", "c1.xhtml#b"))
            + nav(4, "Chapter 2", "c2.xhtml", nav(5, "Switches", "c2.xhtml#a") + nav(6, "Routers", "c2.xhtml#b"))
            + "</navMap></ncx>",
        )
    return buf.getvalue()


@pytest.fixture
def epub_file(tmp_path):
    path = tmp_path / "networking.epub"
    path.write_bytes(make_epub())
    return path


def test_detect_format(epub_file, tmp_path):
    assert pdf.detect_format(epub_file) == "epub"
    other_zip = tmp_path / "x.epub"
    with zipfile.ZipFile(other_zip, "w") as z:
        z.writestr("hello.txt", "hi")
    assert pdf.detect_format(other_zip) is None
    text = tmp_path / "x.pdf"
    text.write_text("not a pdf")
    assert pdf.detect_format(text) is None


def test_epub_is_converted_with_outline_and_figures(epub_file):
    services.create_material("Networking", slug="net")
    m = services.attach_pdf("net", epub_file, epub_file.name)
    assert m.pdf_name == "networking.epub" and m.pdf_path.endswith("source.pdf")
    assert pdf.detect_format(pdf.pdf_path(m)) == "pdf"

    chapters = services.material_chapters("net")
    assert [(c.code, c.title) for c in chapters] == [("Chapter 1", "Cables"), ("Chapter 2", "Switches")]
    assert chapters[0].start_page == 1 and chapters[1].start_page > chapters[0].end_page
    assert chapters[1].end_page == m.page_count
    # no-break spaces / soft hyphens in EPUB titles must not turn into "€" / NUL in the PDF outline
    assert [t for t, _ in services.chapter_sections(m, chapters[0])] == ["Network Connectors"]

    assert "Twisted pair" in pdf.chapter_text(m, chapters[0])
    figures = pdf.extract_figures(m, chapters[0])
    assert len(figures) == 1 and figures[0].page <= chapters[0].end_page
    # The figure gets its own space: no text is printed over it, the caption sits below it.
    assert figures[0].caption == "Figure 1.1 A patch cable."
    with pymupdf.open(pdf.pdf_path(m)) as doc:
        page, fig = doc[figures[0].page - 1], pymupdf.Rect(figures[0].bbox)
        texts = [pymupdf.Rect(b[:4]) for b in page.get_text("blocks") if b[4].strip()]
        assert not [t for t in texts if (t & fig).get_area() > 0.2 * t.get_area()]


def test_epub_upload_api(client_logged_in, epub_file):
    c = client_logged_in
    assert post(c, "/api/materials/", {"title": "Networking"}).status_code == 201
    upload = SimpleUploadedFile("networking.epub", epub_file.read_bytes(), content_type="application/epub+zip")
    r = c.post("/api/materials/networking/pdf/", {"file": upload}, HTTP_X_CSRFTOKEN=c.csrf)
    assert r.status_code == 201, r.content
    body = r.json()
    assert body["has_pdf"] and body["pdf_name"] == "networking.epub" and body["chapters_total"] == 2

    r = c.get("/api/materials/networking/pdf/")
    assert r.status_code == 200 and b"".join(r.streaming_content if r.streaming else [r.content])[:5] == b"%PDF-"
    assert "networking.pdf" in r["Content-Disposition"]
    key = tables.chapters.filter(material="networking")[0].key
    r = c.get(f"/api/chapters/networking/{key}/pdf/")
    assert r.status_code == 200


@pytest.mark.parametrize(
    "name,data",
    [("book.epub", b"PK\x03\x04 not really a zip"), ("book.epub", b"%PDF-1.7 a pdf named epub"), ("book.txt", b"hello")],
)
def test_upload_rejects_wrong_files(client_logged_in, name, data):
    c = client_logged_in
    post(c, "/api/materials/", {"title": "Bad"})
    r = c.post("/api/materials/bad/pdf/", {"file": SimpleUploadedFile(name, data)}, HTTP_X_CSRFTOKEN=c.csrf)
    assert r.status_code == 400
    assert tables.materials.first(slug="bad").pdf_path == ""


def test_delete_chapter_and_rebuild_restores_it(client_logged_in, epub_file, settings):
    from .conftest import FLASHCARDS, QUIZ, SUMMARY

    c = client_logged_in
    services.create_material("Networking", slug="net")
    services.attach_pdf("net", epub_file, epub_file.name)
    folder = settings.CONTENT_ROOT / "net" / "1"
    folder.mkdir(parents=True)
    for name, text in (("summary", SUMMARY), ("flashcards", FLASHCARDS), ("quiz", QUIZ)):
        (folder / f"{name}.md").write_text(text.replace("material: demo", "material: net").replace("chapter: 1A", "chapter: 1"))
    assert post(c, "/api/schedule/regenerate/", {}).status_code == 200
    answer = {"material": "net", "chapter": "1", "kind": "quiz", "card_key": "usb-2", "selected_index": 1}
    assert post(c, "/api/practice/answer/", answer).json()["correct"] is True

    r = c.delete("/api/chapters/net/1/", HTTP_X_CSRFTOKEN=c.csrf)
    assert r.status_code == 204
    assert c.get("/api/chapters/net/1/").status_code == 404
    assert [ch.key for ch in services.material_chapters("net")] == ["2"]
    assert tables.plan.first(material="net", chapter="1") is None
    assert all(r.archived for r in tables.cards.filter(material="net", chapter="1"))
    assert (folder / "summary.md").exists()  # Markdown is kept

    assert post(c, "/api/materials/net/chapters/build/", {"level": 1}).json() == {"chapters": 2}
    card = tables.cards.first(material="net", chapter="1", kind="quiz", card_key="usb-2")
    assert not card.archived and card.reps == 1  # review history came back with the chapter
    assert c.get("/api/chapters/net/1/").json()["counts"]["quiz"] == 2
