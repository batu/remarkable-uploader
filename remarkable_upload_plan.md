### `Remarkable PDF Upload` Plan

**1. Problem Statement**
*We want to programmatically upload PDF files to a reMarkable tablet.*

**2. Solution Approach**
*Use Google Drive API to upload PDFs to a synced folder. reMarkable's official Google Drive integration automatically syncs files to the tablet. This avoids the unmaintained `rmcl` library and reMarkable's undocumented API.*

**3. Key Considerations, Sharp Edges & Nasty Bugs**
- Requires one-time Google Cloud project setup and OAuth2 credentials
- reMarkable Google Drive integration must be enabled on the tablet
- Need to identify the correct sync folder (reMarkable creates/uses a specific folder)
- OAuth2 tokens need to be stored securely and refreshed

**4. Decision Log**
| Date | Decision | Reasoning |
|------|----------|-----------|
| 2024-12-08 | Google Drive over direct reMarkable API | `rmcl` unmaintained (last update May 2023); Google Drive API is stable and well-documented; reMarkable maintains the sync integration |

**5. Implementation Plan**

1. **Research & Setup**
   a. Determine which Google Drive library to use
   b. Add dependencies to `pyproject.toml`
   c. Document Google Cloud project setup steps

2. **Implement authentication**
   a. Create OAuth2 flow for first-time setup
   b. Store and refresh tokens securely

3. **Implement PDF upload function**
   a. Create `upload_pdf(file_path: Path, name: str | None = None)` 
   b. Upload to the reMarkable sync folder

4. **Test with a real PDF**
   a. Upload a test PDF
   b. Verify it appears on the tablet

5. **Final Review**
   a. Check for dead code
   b. Update `repo_guide.md`
   c. Ensure clean API

**6. References**
- [Google Drive API Python Quickstart](https://developers.google.com/drive/api/quickstart/python)
- [reMarkable Integrations](https://my.remarkable.com/integrations) - Enable Google Drive sync
- [awesome-reMarkable](https://github.com/reHackable/awesome-reMarkable) - curated list of tools
