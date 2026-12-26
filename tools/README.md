# Tools of the Class XII website

Made 26 Dec 2026 from the Class XI website (`002-cbse-cs-class-11`) by `50-tools/website/make_site_skeleton_v1.py`
in the book's project folder. Run each from the repository root.

| Tool | What it does | Class XII state |
|---|---|---|
| `menu_build.py` | Writes the `.pages` menu files: units, chapters, questions | Unit names of Class XII; skips folders that do not exist yet |
| `qr_build.py` | Makes the QR pictures and forwarding pages from `qr/register.md` | Points at this site |
| `qr_index_page.py` | Writes `book/qr/index.md` from the printed chapters | Points at this site; `SOURCES` to be set at the first chapter with codes |
| `chapter_map_page.py` | Writes a chapter's online map page from its map-details file | As in Class XI |

The Get started pages were copied as built (their Class XI generator `getstarted_pages.py` reads Class XI's Chapter 6
screenshots); Class XI references in them were changed to name Class XI.
