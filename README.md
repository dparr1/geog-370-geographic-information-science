# Geographic Information Science (GEOG 370)

A working-draft textbook for **GEOG 370, Geographic Information Science**, at UNC-Chapel Hill,
written by David Parr from the course lectures. It is a [Quarto](https://quarto.org) book, set up
the same way as the [GEOG 215 textbook](https://github.com/dparr1/geog-215-spatial-data-science):
the same theme, sign-in, progress tracking, quizzes, questions, polls and admin page.

The book is published in two places from this repo:

| Site | Who can read it | Built by |
|---|---|---|
| **https://geog370.org** | Students on the class roster, after signing in with an emailed code. Their progress is recorded for the instructor. | Cloudflare Workers Builds (`wrangler.jsonc`, `scripts/cloudflare-build.sh`) |
| **https://daveparr.com/geographic-information-science/** | Anyone. No sign-in, and nothing is recorded. | GitHub Action (`.github/workflows/publish.yml`), which commits the rendered book into the `daveparr.com` repo once the `DAVEPARR_DEPLOY_KEY` secret is set |

Both rebuild automatically on every push to `main`.

## Site layout

Every page has a top menu: **Welcome**, **Syllabus**, **Schedule**, and **Textbook** (highlighted
by `assets/navbar-active.html`). The left sidebar has two sections, *Course* and *Textbook*: Quarto
books can't nest parts, so `assets/sidebar-textbook.html` moves the Preface, units, and appendices
under a *Textbook* heading when the page loads (full site only), as on geog215.org.

| Page | File | Sign-in on geog370.org |
|---|---|---|
| Welcome (home page) | `index.qmd` | Public |
| Start Here: course intro videos and the core principles | `start-here.qmd` | Public |
| Syllabus | `syllabus.qmd` | Public |
| How Grading Works: marks, presentations, revising, tokens, late work (grade bundles table in `_grade-bundles.qmd`, shared with the syllabus) | `grading.qmd` | Public |
| Quad Handbook (from the Drive Quad Handbook, without the forms) | `quad-handbook.qmd` | Public |
| Schedule (Spring 2027 draft; generated, see below) | `schedule.qmd` | Public |
| Office Hours: course staff and office hours (old `materials.html` redirects here) | `office-hours.qmd` | Students only |
| Policies: course and University policies | `policies.qmd` | Public |
| AI policy (linked from the syllabus) | `ai-policy.qmd` | Public |
| About | `about.qmd` | Public |
| Privacy policy (linked from the sign-in screen and page footer) | `privacy.qmd` | Public |
| Student services (linked from the syllabus) | `student-services.qmd` | Public |
| Textbook: preface, units, chapters, chapter quizzes, glossary, references | `preface.qmd`, `units/`, `chapters/`, `glossary.qmd`, `references.qmd` | Students only |

The public pages are listed in `PUBLIC_PAGES` in `assets/auth-gate.html`; keep that list in step with
the menu in `_quarto-site.yml`. The syllabus (with the class meetings, units and modules, key dates,
and deadlines that used to be on a Course resources page) is copied from the Fall 2026 GEOG 370
Syllabus and Course Resources docs in Google Drive, so update it each semester.

On geog370.org every page shows a "Version: … · Beta (testing)" note under its title
(`assets/version-note.html`, geog370 profile only). Change `VERSION_DATE` there for a new version
date, and remove it from `_quarto-geog370.yml` when the site leaves beta.

`schedule.qmd` is generated: edit `data/schedule-spring-2027.json` and run
`python3 scripts/make-schedule.py`. While `"draft": true` is set there, the page says it is a draft.

daveparr.com/geographic-information-science/ and the PDF textbook get **only the textbook**: the
unit pages, chapters, and glossary, with the Preface as the first page, no top menu, and **no
quizzes** (those are only on geog370.org). Links to quiz pages on the unit pages and in the Preface
are wrapped in `::: {.content-hidden when-profile="textbook"}`. The `textbook` profile
(`_quarto-textbook.yml`) lists those chapters, and `_quarto-site.yml` lists the full site; one of the
two is always active, and `site` is the default. A new chapter goes in both files.

The PDF textbook is too big for Cloudflare (over its 25 MiB per-file limit), so it is not part of
either website. `.github/workflows/publish.yml` uploads it on every push to main to this repo's
`textbook-pdf` release, and the books' "Download PDF" links point there:
https://github.com/dparr1/geog-370-geographic-information-science/releases/download/textbook-pdf/Geographic-Information-Science.pdf

## What's in the book

The chapters are being written from the lecture slides. So far:

| Unit | Chapter | Quiz bank |
|:--|:--|:--|
| 1. Data Models and Projections (`units/unit-1.qmd`) | 1. What Is GIS? (`chapters/what-is-gis.qmd`, from lecture 02) | `quizzes/what-is-gis.json` |

To add more:

1. **A unit:** copy `_templates/unit.qmd` to `units/unit-<n>.qmd` and add it as a `part` in both
   `_quarto-site.yml` and `_quarto-textbook.yml` (each file has a commented example).
2. **A chapter:** copy `_templates/chapter.qmd` to `chapters/<chapter>.qmd` and list it under its unit
   in both files. Describe the unit in the Preface's *How this book is organized*, and link the chapter
   from the *Units and modules* table in `syllabus.qmd`.
3. **Its quiz:** copy `_templates/chapter-quiz.qmd` to `chapters/<chapter>-quiz.qmd` (listed right
   after the chapter, in `_quarto-site.yml` only) and write `quizzes/<chapter>.json` from
   `_templates/quiz-bank.json`. Add the bank's `id` to `BOOK_ORDER` in `admin/index.html`. See
   `quizzes/README.md`.
4. **Its lab exercise** (Chapters 2–21): `chapters/<chapter>-exercise.qmd`, listed between the
   chapter and its quiz in `_quarto-site.yml` only, with a row in the appendix index `exercises.qmd`.
   The page has a QGIS tab and an ArcGIS Pro tab with the same steps as the Word handouts in
   `exercises/`, and links to the data in `exercises/data/`. **Answer keys never go in this
   repository**: upload them on the admin page's Exercise keys tab (see below).
5. **A unit quiz:** `_templates/unit-quiz.qmd` and a `quizzes/unit-<n>.json` that lists the unit's
   chapter banks.
6. **Key terms:** add them to `glossary.yml` (there's an example at the bottom). They get hover
   definitions in the chapters and appear on the Glossary page.

Readers get the same features as the GEOG 215 book, except that this book has no R: no code
cells, no webR, and no "write R code" quiz questions.

- **Hover definitions for key terms** from `glossary.yml` (`filters/glossary/`).
- **Duolingo-style chapter quizzes** (`assets/quiz/`): multiple choice, true/false, fill in the
  blank, and put-the-tiles-in-order questions, with the instructor cartoon, sounds, and scores.
- **Self-check questions** inside chapters, written as plain HTML that uses the
  [webexercises](https://psyteachr.github.io/webexercises/) CSS and JS in `include/` (no R needed).
- **Ask a question** on highlighted text, **polls and surveys**, and a reading settings menu ("Aa").

## How the site works

- **Rendering.** `_quarto.yml` defines the book. There is no executable code, so Quarto alone renders
  it, locally, in the GitHub Action, and on Cloudflare.
- **geog370.org profile.** `quarto render --profile geog370` (`_quarto-geog370.yml`) adds the sign-in
  gate (`assets/auth-gate.html`), questions and polls. Google Analytics is ready there but turned
  off until GEOG 370 has its own GA4 property.
- **Sign-in and progress.** The same [Supabase](https://supabase.com) project as geog215.org holds
  the roster and progress; every row is filed under course `geog370`. Students type their email and
  receive a one-time code or link, sent through Resend from `mail.geog215.org`. Only GEOG 370 roster
  and instructor emails can sign in.
- **Admin page.** https://geog370.org/admin/ (`admin/index.html`) is the same admin page as
  geog215.org/admin/; pick GEOG 370 in its Course picker. It is copied only into the geog370.org
  build, never the public copy. Its **Exercise keys** tab lists a QGIS key and an ArcGIS Pro key
  for each chapter's lab (`<chapter>-exercise-qgis-key.docx`, `<chapter>-exercise-arcgis-pro-key.docx`)
  and stores them in the private `exercise-keys` Storage bucket, folder `geog370/`. The bucket and
  its instructor-only policies are GEOG 215's (section 10 of its `supabase/setup.sql`); the Supabase
  project is shared, so nothing more needs to be set up.
- **Home-screen app.** geog370.org can be added to a phone's home screen, where it opens full
  screen with its own icon (the cover's dragon with a Piedmont Pine "370" band). `pwa/` holds the
  manifest, icons, iPhone/iPad loading screens (made from `images/cover.jpg`), an offline page,
  and a service worker that saves pages a student has opened so they load offline. Supabase
  requests and `/admin/` are never cached. `assets/pwa-head.html` links them in (geog370 profile
  only), and the Cloudflare build copies them to the site root. After changing the cover, rerun
  `python3 scripts/make-splash.py` (and `scripts/make-icons.py` for the icon).
- **Embedding pages in Canvas.** Add `?embed=1` to any page's address and it shows only the page
  itself: no top menu, sidebar, table of contents or footer (`assets/embed.html`, the same file as
  GEOG 215's). Links to other book pages keep `?embed=1`, links to other sites open in a new tab,
  and an "Open in new tab" button gives the full page. It works on both copies. In a Canvas page,
  open the HTML Editor and paste, for example:

  ```html
  <iframe src="https://daveparr.com/geographic-information-science/chapters/map-projections.html?embed=1"
          title="Map Projections" width="100%" height="800" style="border: 0;"></iframe>
  ```

  Use the daveparr.com copy when students should read without signing in (no quizzes). A
  geog370.org page asks students to sign in inside the frame with the emailed code (the email link
  opens a new tab instead). Browsers that block storage in frames (Chrome with third-party cookies
  blocked, some privacy settings) can't keep them signed in there, so the gate offers "Open this
  page in a new tab". Neither copy sets `X-Frame-Options` or a `frame-ancestors` rule, so Canvas
  can frame both.

See `supabase/README.md` for the one-time GEOG 370 setup in Supabase, and `quizzes/README.md` for
how to write a quiz bank.

## Repository layout

| Path | Contents |
|---|---|
| `index.qmd`, `start-here.qmd`, `syllabus.qmd`, `grading.qmd`, `quad-handbook.qmd`, `schedule.qmd`, `office-hours.qmd`, `policies.qmd`, `ai-policy.qmd`, `about.qmd`, `privacy.qmd`, `student-services.qmd` | Course pages |
| `data/schedule-spring-2027.json`, `scripts/make-schedule.py` | Schedule data and the script that writes `schedule.qmd` |
| `preface.qmd` | Textbook preface |
| `units/`, `chapters/` | Unit pages, and one `.qmd` per chapter plus its `-exercise.qmd` and `-quiz.qmd` pages |
| `_templates/` | Templates for a unit, chapter, chapter quiz, unit quiz and quiz bank (never rendered) |
| `exercises.qmd` | Appendix: index of the lab exercises |
| `troubleshooting.qmd` | Appendix: common GIS problems and how to fix them, in QGIS and ArcGIS Pro |
| `exercises/` | Lab exercise handouts (Word, QGIS and ArcGIS Pro versions) and `exercises/data/`, the small data files posted for them |
| `quizzes/` | Chapter quiz question banks (JSON) and how to write them |
| `assets/quiz/` | The quiz engine (`quiz.js`, `quiz.css`), including the instructor cartoon |
| `assets/auth-gate.html` | The geog370.org sign-in screen and progress tracking |
| `admin/` | The instructor admin page |
| `supabase/` | How geog370.org uses the shared Supabase database |
| `images/` | Figures and screenshots |
| `glossary.yml`, `glossary.qmd` | Key terms and definitions, and the Glossary page built from them |
| `filters/glossary/` | Lua filter, script, and styles for the hover definitions |
| `include/` | webexercises CSS and JS |
| `_extensions/` | Quarto extension for the PDF (PrettyPDF), with this book's heading styles |
| `assets/pdf-*.tex`, `filters/pdf-characters.lua` | PDF cover, front pages, and font fallbacks |
| `scripts/cloudflare-build.sh` | Cloudflare build: installs Quarto and renders the gated book |
| `pwa/`, `assets/pwa-head.html`, `scripts/make-icons.py`, `scripts/make-splash.py` | The home-screen app: manifest, icons, loading screens, offline page and service worker |

## Working on the book

```sh
quarto preview                      # full site without the sign-in gate, live reload
quarto render --profile geog370     # geog370.org version, with the sign-in gate
quarto preview --profile textbook   # daveparr.com version: textbook only, no quizzes (the
                                    # Action also copies preface.qmd over index.qmd first)
quarto render --to PrettyPDF-pdf --profile textbook   # the PDF textbook, no quizzes
```

The PDF needs a LaTeX install (TinyTeX: `quarto install tinytex`). Its cover is `images/cover.jpg`,
placed full-page by `assets/pdf-cover.tex`; to change the cover, replace that image. The copyright,
dedication, and table of contents pages are in `assets/pdf-front-pages.tex`. Heading styles use
KOMA-Script's own commands (in `_extensions/nrennie/PrettyPDF/PrettyPDF.tex`); don't load titlesec
or sectsty, which print a "0" before unnumbered chapters. Characters the PDF's Ubuntu font lacks
(such as ▸ in menu paths) are swapped for Latin Modern Math by `filters/pdf-characters.lua`.

The GitHub Action (`.github/workflows/publish.yml`) renders the PDF on every push to `main` and
publishes it beside the book as
daveparr.com/geographic-information-science/Geographic-Information-Science.pdf. The site's PDF
links (the sidebar download button, the Welcome page, and the Preface) point to
`Geographic-Information-Science.pdf`; on geog370.org, `scripts/cloudflare-build.sh` redirects that
path to the daveparr.com copy. Pull requests render the PDF too and attach it to the run (Summary ▸
Artifacts) without publishing it; a pull request whose PDF fails to build fails its check.

Changes go through a pull request into `main`; Cloudflare builds a preview of each branch, and
merging publishes both sites.

## History

**November 26, 2026: the site is set up.** The structure, styling, build and deploy setup, sign-in,
progress tracking, quizzes, questions, polls and admin page are copied from the GEOG 215 textbook,
with no units or chapters yet. The Welcome, Syllabus and Course resources pages are filled in from
the Fall 2026 GEOG 370 Syllabus and Course Resources docs.

**November 26, 2026: Chapter 1, *What Is GIS?*, is added** as the first chapter of Unit 1, written
from lecture 02, with its chapter quiz and the first glossary terms.

**November 27, 2026: the Preface gets "How to use this book" and "Fonts and reading settings"
sections**, modeled on GEOG 215's, and the chapters' reference lists move to a single References
page at the end of the book (`references.qmd`; `chapters/_metadata.yml` turns off the per-chapter lists).

**November 27, 2026: the PDF textbook is published.** As in GEOG 215, the GitHub Action renders the
PrettyPDF version and publishes it beside the book on daveparr.com, and the site links to it. The
PDF's heading styles, front pages, and table of contents follow GEOG 215's fixes.

**November 27, 2026: Chapter 19, *What's Next in GIS*, is added** in a final "Looking Ahead" part,
modeled on GEOG 215's last chapter, with no quiz. Its figures are made by
`scripts/figures/whats_next.py`.

**November 27, 2026: Chapters 17–19, *Suitability Modeling*, *Risk Analysis*, and *Uncertainty in
Geospatial Data*, are added** at the end of Unit 3, written from lectures 20–22, with chapter quizzes
(also added to the Unit 3 quiz) and glossary terms. The software chapters become Chapters 20 and 21,
and *What's Next in GIS* becomes Chapter 22. Their figures are made by
`scripts/figures/suitability.py`, `risk_analysis.py`, and `uncertainty.py`; the lecture slides'
images (textbook and journal figures, news photos) are replaced by new diagrams.

**November 27, 2026: Chapter 15, *Digital Elevation Models*, is added** to Unit 3 after *Raster
Analysis*, written from lecture 16, with a chapter quiz (also added to the Unit 3 quiz) and glossary
terms. Interpolation through Uncertainty become Chapters 16–20, the software chapters 21 and 22, and
*What's Next in GIS* Chapter 23. Its maps use a real USGS 3DEP DEM of Linville Gorge
(`scripts/figures/data/linville_dem_10m_utm17n.tif`, public domain), with slope, aspect, hillshade,
and viewshed computed in `scripts/figures/dem.py`; the historical maps (Collet 1770, Hutton 1778, a
USGS topographic map) are public domain.

**November 28, 2026: Chapter 9, *Federal Spatial Data Sets*, is added** to Unit 2 after *Census
Data*, written from lecture 9b, with a chapter quiz (also added to the Unit 2 quiz) and glossary
terms. It covers NAIP, NLCD, Landsat, MODIS/VIIRS and NASA Earthdata, 3DEP, the NHD and Watershed
Boundary Dataset, FEMA's flood maps and National Risk Index, and EPA's water tools. Geocoding and
Georeferencing through Uncertainty become Chapters 10–21, the software chapters 22 and 23, and
*What's Next in GIS* Chapter 24. The Chapel Hill maps (NLCD, Landsat, MODIS NDVI, 3DEP, NHD/WBD)
and three diagrams are D. Parr's own figures from the lecture slides, made from public-domain federal
data; new diagrams (HUC digits, flood odds, NDVI grid) are made by `scripts/figures/federal_data.py`.

**November 28, 2026: the book is regrouped into five units.** Unit 1, Data Models and Projections
(Chapters 1–4); Unit 2, Attributes, Joins, and Classification (5–8: attribute queries, table joins,
spatial joins, data classing); Unit 3, Spatial Data Sources and Quality (9–13: census data, federal
data, OpenStreetMap, uncertainty, digital elevation models); Unit 4, Spatial Analysis (14–17:
selection, buffers, and overlay, geocoding and georeferencing, density, raster analysis); and Unit 5,
Surfaces and Spatial Modeling (18–21: interpolation, kriging, suitability modeling, risk analysis).
Chapters are renumbered to match, cross-references and forward/backward wording are updated, and
Units 4 and 5 get unit quizzes. The software chapters stay 22 and 23, and *What's Next in GIS* 24.

**November 29, 2026: lab exercises for Chapters 2–21.** Each chapter from 2 to 21 gets a one-hour
lab exercise in a QGIS version and an ArcGIS Pro version, framed with Transparency in Learning and
Teaching (purpose, task, criteria), using free North Carolina data. Each lab has a page after its
chapter and before the chapter quiz (`chapters/<chapter>-exercise.qmd`) with both programs' steps in
tabs, the Word handouts with answer sheets (`exercises/`), and links to the data (`exercises/data/`
for the small files made for the labs; USGS and Census downloads are linked from the steps). The
appendix gets an index, *Lab exercises* (`exercises.qmd`). The instructor keys are uploaded on the
admin page's new Exercise keys tab, not committed here.
