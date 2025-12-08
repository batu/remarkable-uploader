### `Web to PDF` Plan

**1. Problem Statement**
*We want to convert web articles to clean, readable PDFs that can be uploaded to the reMarkable tablet. Raw webpage-to-PDF produces noise (ads, navbars, sidebars). We need a "reader mode" extraction followed by styled PDF rendering.*

**2. Solution Approach**
*Two-stage pipeline:*
1. **Trafilatura** — Fetch URL, extract main article content (title, text, images), discard boilerplate
2. **WeasyPrint** — Render clean HTML to a styled, paginated PDF

*This separation allows independent tuning of extraction and styling.*

**3. Key Considerations, Sharp Edges & Nasty Bugs**
| Issue | Notes |
|-------|-------|
| JS-rendered content | Trafilatura fetches static HTML only. SPAs won't work. Accept for v1. |
| Paywalled articles | Won't work without auth. Out of scope. |
| Non-article pages | Landing pages, dashboards → garbage output. User should know. |
| Image handling | Trafilatura can include images (`include_images=True`). WeasyPrint will embed them. |
| CSS styling | Deferred to later. Start with minimal readable defaults. |
| WeasyPrint system deps | Needs `pango`, `cairo`, `gdk-pixbuf`. Usually pre-installed on Linux. May need `brew install` on macOS. |

**4. Decision Log**
| Date | Decision | Reasoning |
|------|----------|-----------|
| 2024-12-08 | Trafilatura + WeasyPrint | User researched and proposed. Clean separation of concerns. Both pure Python (WeasyPrint has C deps but pip-installable). |

**5. Implementation Plan**

**1. Setup & Dependencies**
   a. Add `trafilatura` and `weasyprint` to `pyproject.toml`
   b. Document any system dependencies in README (Cairo/Pango for WeasyPrint)

**2. Create `02_web2pdf.ipynb` notebook**
   a. Follow nbdev best practices:
      - Title markdown cell: `# Web to PDF` with `> description`
      - `#| default_exp web2pdf` directive
      - `#| hide` for imports like `nbdev.showdoc`
      - `#| export` for library code
      - Inline tests after each function
   b. Structure:
      - Configuration section (any constants)
      - Core functions section
      - Tests section
      - `nbdev.nbdev_export()` at the end

**3. Implement `fetch_article(url: str) -> str`**
   a. Use `trafilatura.fetch_url()` to download HTML
   b. Use `trafilatura.extract()` with:
      - `output_format="html"` (for WeasyPrint)
      - `include_images=True`
      - `include_links=False` (cleaner for reading)
   c. Return clean HTML string
   d. Test with a real article URL

**4. Implement `html_to_pdf(html: str, output_path: Path) -> Path`**
   a. Use `weasyprint.HTML(string=html).write_pdf(output_path)`
   b. Return the output path
   c. Test by generating a PDF and verifying it exists

**5. Implement `url_to_pdf(url: str, output_path: Path) -> Path`**
   a. Compose: `fetch_article()` → `html_to_pdf()`
   b. This is the main public API
   c. Test end-to-end with a real URL

**6. (Optional) Add basic CSS styling**
   a. Create minimal stylesheet for readable typography
   b. Pass to WeasyPrint via `stylesheets` parameter
   c. *Deferred — only if time permits*

**7. Final Review**
   a. Run `nbdev_export` to generate `remarkable_uploader/web2pdf.py`
   b. Check for dead code
   c. Verify types are correct
   d. Update `repo_guide.md` if exists

**6. References**
- [Trafilatura docs](https://trafilatura.readthedocs.io/) — `fetch_url()`, `extract()` with `output_format`, `include_images`
- [WeasyPrint docs](https://doc.courtbouillon.org/weasyprint/stable/) — `HTML(string=...).write_pdf()`
- [nbdev best practices](https://nbdev.fast.ai/tutorials/best_practices.html) — `#| export`, `#| hide`, `#| default_exp`

---

### nbdev Quick Reference (for this notebook)

```python
# First code cell - sets module name
#| default_exp web2pdf

# Hide cell from docs (imports, setup)
#| hide
from nbdev.showdoc import *

# Export to library
#| export
def my_function(): ...

# Export AND show source in docs
#| exports
def public_api(): ...

# Private export (not in __all__)
#| exporti
def _helper(): ...
```

**Notebook structure:**
1. Title + description (markdown)
2. `#| default_exp module_name`
3. Hidden imports (`#| hide`)
4. Exported code with inline tests
5. `nbdev.nbdev_export()` at end
