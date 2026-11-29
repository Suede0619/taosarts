# Build and validation notes

With the private November edition files present, edit `slides.json` in the matching folder under `decks/owner-editions/`. Run `python3 tools/build_owner_deck.py full-proposal` or `python3 tools/build_owner_deck.py six-slide-brief`. Export its PowerPoint to PDF in that same edition folder, then run the package validator. The original series has its own inputs and generator. The four named image objects in the PPTX support rebuilding from the presentation when the private image archive is unavailable.

Financial/calendar/partner outputs: Python 3 standard library.

```sh
python3 tools/build_execution.py
```

Inputs: data/project.json, partners.json, weekly-work.json and event-program.json. Preserve unknowns, evidence status and the public/private boundary. Update prose when assumptions change. The generator does not rewrite every narrative paragraph.

PowerPoint/brand assets: Python with python-pptx and Pillow, plus available Arial/Arial Bold system font files. This environment uses macOS Supplemental Fonts. On another system, change the script’s font path to available licensed files.

```sh
python3 tools/build_decks.py
```

Local PDF export uses LibreOffice. Run headless with a profile under ignored private/ and output to decks/. PyMuPDF supports page-count/text/bounds checks and local contact-sheet rendering. Data/build-environment.json records environment and dependency versions. These tools do not contact recipients or deploy a site.

PowerPoint and PDF binaries may include generated package metadata. Check content, model and calendar reproducibility separately from binary byte identity. The November owner PPTX embeds its property images and AI studies for private review. Third-party source archives are held locally.

The source-capture helper and raw evidence remain ignored under private/. Do not move them into public Git. Private named-team deck generation also stays ignored.

Run `python3 tools/validate_package.py` after generation and export. The validator checks the November editions when their local folders are present. Participant-name checks load ignored `private/privacy-terms.json`. A fresh clone reports the privacy audit as unconfigured and checks the public package. The report is `data/package-validation.json`. Its checks cover technical and content consistency.
