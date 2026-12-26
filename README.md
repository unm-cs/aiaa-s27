# AI Automation and Agents

Course site for **AI Automation and Agents**, taught in Spring 2027 as
CS 491-002 and CS 591-005 (cross-listed, 3 credit hours, in person) in the
Department of Computer Science at the University of New Mexico. The syllabus
of record, with grading, due dates and course policies, is in UNM Canvas and
is not published here; this repository holds the course materials.

The course moves beyond individual AI prompts into AI agents and
automated workflows: systems that take actions, use tools, manage files, and
complete multi-step tasks on a student's behalf. Module 1 builds the
conceptual foundation (what agents are, the no-code / low-code / code-first
automation spectrum, hands-on work with a language model in Ollama and the
Openwork agent interface, done in MESA Paseo, the multi-agent interface the
class works in through the MESA Portal); Modules 2-4 introduce
LangChain, LangGraph, and CrewAI through guided Jupyter notebook labs (run in
the GPU build of MESA JupyterLab with a CyVerse account, or in Jupyter on the
student's own computer; the course does not use Google Colab; the default
model in every notebook is `qwen3.5:9b` on the Ollama server of that build,
with no API key for the model), covering reasoning
architectures, tool integration, memory,
retrieval-augmented generation, and multi-agent coordination; Module 5 closes
with responsible agentic AI: production deployment, evaluation, observability,
security (OWASP Top 10 for LLM Applications), and governance grounded in the EU
AI Act and the NIST AI Risk Management Framework.

The site is built with [Zensical](https://zensical.org) and structured as an
[Open Knowledge Format (OKF) v0.3](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md)
knowledge bundle, so the content is first-class for both people and AI agents.
The implementation follows the
[UNM CARC documentation](https://github.com/UNM-CARC/docs) model.

**Live site:** <https://unm-cs.github.io/aiaa-s27/>

The site deploys from this repository (`unm-cs/aiaa-s27`). The course was
developed at the University of Arizona in
[UA-AI2S/AI-Automation-and-Agents](https://github.com/UA-AI2S/AI-Automation-and-Agents);
the course text is migrated from the
[AI-Automation-and-Agents-v2 wiki](https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki).
`docs/about/license-and-attribution.md` records where this repository was
imported from.

This repository is public and holds **no instructor solutions**; none may be
added.

## Quick start

Python 3.12 is required (`.python-version`); the system Python on macOS is
too old. [`uv`](https://docs.astral.sh/uv/) creates the environment without
seeding `pip`, so install with `uv pip`:

```bash
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python -r requirements-dev.txt   # requirements.txt alone is enough to build
.venv/bin/zensical serve                    # live preview at http://localhost:8000
.venv/bin/zensical build --clean --strict   # static site in ./site
```

Before committing content changes:

```bash
.venv/bin/python scripts/okf_validate.py docs             # OKF conformance (CI-enforced)
.venv/bin/python scripts/site_lint.py docs zensical.toml  # course rules (CI-enforced)
.venv/bin/python scripts/gen_llms_txt.py                  # regenerate llms.txt indexes (CI fails on drift)
.venv/bin/python scripts/check_consistency.py             # labs agree with the pages describing them (not in CI)
```

## Repository layout

```
├── zensical.toml                 # Site configuration: nav, UNM theme, Markdown extensions
├── requirements.txt              # zensical + pyyaml (build / CI)
├── requirements-dev.txt          # + nbconvert, ipykernel, markdownify, beautifulsoup4, pillow
├── AGENTS.md                     # Contributor contract for people and coding agents
├── CLAUDE.md                     # Claude Code entry point (points at AGENTS.md)
├── templates/page.md             # Frontmatter template for hand-written pages
├── .github/workflows/docs.yml    # validate -> build -> deploy (GitHub Pages)
├── scripts/
│   ├── migrate_wiki.py             # Reproducible wiki -> docs/ pipeline (PAGES, PATCHES, ALT_TEXT, ...)
│   ├── render_notebooks.py         # .ipynb -> lab pages with download and GitHub buttons
│   ├── optimize_images.py          # images/ originals -> docs/assets/images/ (referenced only, <=1600 px)
│   ├── okf_validate.py             # OKF v0.3 conformance checker
│   ├── site_lint.py                # Course rules on top of OKF (links, answer keys, nav, stale_after)
│   ├── gen_llms_txt.py             # Builds docs/llms.txt + docs/llms-full.txt
│   ├── postbuild_agent_surface.py  # After build: Markdown mirror, okf:* meta, robots.txt
│   ├── check_site.py               # Post-build assertions on site/
│   ├── check_consistency.py        # Learner lab notebooks agree with the pages that describe them
│   ├── okf_links.py                # Relative links -> absolute twin URLs (mirror, llms-full.txt)
│   ├── make_social_card.py         # Draws docs/assets/social-card.png (og:image); --check for drift
│   └── externalize_links.py        # Appends {target=_blank} to external links
├── images/                       # Full-resolution PNG originals (not served)
└── docs/                         # The OKF bundle == Zensical docs_dir
    ├── index.md                  # Landing page; the only index.md with frontmatter (okf_version "0.3")
    ├── schedule.md               # The term week by week (the Schedule tab)
    ├── log.md                    # OKF dated change log
    ├── llms.txt, llms-full.txt   # Generated by scripts/gen_llms_txt.py
    ├── stylesheets/extra.css     # University of New Mexico palette
    ├── assets/                   # Logos, images/ (optimized PNGs), files/ (guest-lecture PDFs, the Arizona origin syllabus)
    ├── materials/module{1..5}/   # Quiz + survey HTML and PDFs, glossary, learner notebooks (served verbatim)
    ├── start-here/               # How the course works, course information, GitHub setup, labs and notebooks (a group under the Home tab)
    ├── lectures/index.md         # Generated list of every lecture (the Lectures tab); the lecture pages stay with their modules
    ├── modules/module-1/         # By lesson: overview (the pathway), lectures/, lessons/, labs/, workflow-audit,
    │                             # concept-quiz, diagnostic-survey, resources, readings/, worksheets/
    ├── modules/module-{2..5}/    # By type of page: overview, foundational-concepts, reading-guides, activities,
    │                             # lab-notebook, chapter-quizzes, resources
    ├── modules/module-2/lessons/ # Hand-written: three lessons on the Model Context Protocol (MCP)
    ├── modules/module-2/labs/    # Hand-written: the MCP lab (its starter files are in materials/module2/mcp-lab/)
    ├── course-design/            # Learning design and development plan (the original course)
    ├── about/                    # License, contributing, for AI agents; wiki crosswalk (built, not in nav or contents)
    └── archive/                  # Deprecated pages kept for history (built, listed in archive/index.md, none in nav)
```

## Machine readability (OKF)

Every content page carries YAML frontmatter with:

- `type` (required by OKF) from a closed set: `Overview`, `Lesson`,
  `Reading Guide`, `Reading`, `Activity`, `Worksheet`, `Lab`, `Assessment`,
  `Resource List`, `Tutorial`, `Guide`, `Course Design`, `Policy`, `Reference`
- `title`, `description`, `tags` (a scope tag such as `course` or `module-N`,
  an audience tag `student-facing` or `instructor-facing`, then topics),
  plus `module` on module pages and an optional `time_estimate` on a few
  hand-written pages and one archived draft (module pages written by the
  pipeline and lab pages carry none)
- `generated: { by, at }` -- who or what produced the current content
  (`process:scripts/migrate_wiki.py`, `process:nbconvert`, or an agent id)
- `sources` -- provenance back to the wiki page, notebook, or primary text,
  with `author` and `last_modified` taken from the wiki's git history, and
  `authorship` (created / updated / contributors) from the wiki page footers
- `status` (`draft` | `stable` | `deprecated`), `stale_after` on pages tagged
  with a fast-moving tool (LangChain, LangGraph, CrewAI, Ollama, ...),
  and `superseded_by` on deprecated pages

Trust tiers follow OKF §5.3: a page with no `verified` key is **unverified**.
Migrated and agent-written pages are intentionally left unverified. When an
instructor reviews a page and confirms it, they add:

```yaml
verified: { by: "human:<netid>", at: "2026-XX-XXT00:00:00Z" }
```

The deployed site is directly consumable by AI agents:

- `/llms.txt` ([convention](https://llmstxt.org)) -- linked outline of every
  page with its description; `/llms-full.txt` -- the whole corpus, frontmatter
  included, in one file.
- **Markdown mirror**: any page URL + `index.md` returns that page's source
  with OKF frontmatter (e.g. `/modules/module-1/overview/index.md`).
- Rendered pages carry `<link rel="alternate" type="text/markdown">` and
  `okf:*` meta tags (`type`, `status`, `trust-tier`, `generated-at`,
  `generated-by`, `stale-after`, `superseded-by`).
- `robots.txt` advertises all of the above. `docs/about/ai-agents.md` is the
  human- and agent-readable guide to the surface; `AGENTS.md` guides coding
  agents working in this repository.

Regenerate the llms indexes after content changes (CI fails on drift), and
run the agent-surface step after every build:

```bash
.venv/bin/python scripts/gen_llms_txt.py
.venv/bin/zensical build --clean --strict && .venv/bin/python scripts/postbuild_agent_surface.py site
```

## Content sources

- [UA-AI2S/AI-Automation-and-Agents-v2 wiki](https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki)
  -- the 42 course pages (overviews, lessons, reading guides, chapter
  quizzes, activities, resources, course design documents), migrated by
  `scripts/migrate_wiki.py` from a pinned wiki commit.
- [UA-AI2S/AI-Automation-and-Agents-v2](https://github.com/UA-AI2S/AI-Automation-and-Agents-v2)
  -- `images/` (figure originals) and `materials/` (the four learner
  notebooks).
- [UA-AI2S/website-home](https://github.com/UA-AI2S/website-home) -- the
  canonical Module 1 concept quiz HTML (`module1_quiz_v2.html`, newer than
  the copy in either course repository) and the UA logo assets.
- This repository's own history -- the University of Arizona syllabus PDF,
  the diagnostic survey, the quiz and survey PDFs, and the illustrated
  glossary.

`docs/about/wiki-crosswalk.md` maps every wiki page to its site page (or
records why it was dropped or removed) and is the redirect table for people
and agents arriving from old wiki URLs.

**Built but unlisted.** Since 2026-12-16, at the instructor's request, the
crosswalk and the archive index (`docs/archive/index.md`) are in no entry of
the `nav` in `zensical.toml`, and the About contents page and the home page
do not list them. Both files stay in the repository, the pipeline keeps
generating them, and the build serves them at `/about/wiki-crosswalk/` and
`/archive/`. `llms.txt`, the 404 page and the agent guide still link the
crosswalk, which links each archived page; older log entries link both.
Zensical builds every Markdown file under `docs/`, in the nav or not, and the
strict build and the lint accept a page outside it. The July 2026 course
review (`course-design/course-review-2026-07.md`) is different: it was
deleted from the site on the same day, and the pipeline no longer migrates
its wiki page.

## The migration pipeline

`scripts/migrate_wiki.py` is a reproducible wiki-to-`docs/` conversion,
re-runnable while the content team is still editing the wiki. It reads a
clone of the v2 wiki (`.sources/wiki-v2`, or `WIKI_DIR`) pinned to the `WIKI_REF`
commit and the v2 repository clone (`.sources/repo-v2`, or `ASSETS_DIR`) for
images and notebooks, and asserts that the set of wiki files still matches its
`PAGES` table plus `DROPPED` set, so a new wiki page fails loudly instead of
silently going missing.

- One `PAGES` entry per output page holds the title, type, tags, status, and
  destination; exact-literal `PATCHES` fix wiki text (an unmatched patch is an
  error); `ALT_TEXT` has one entry per referenced image; `CALLOUT_MAP` and
  `ANCHOR_MAP` translate the wiki's one-column callout tables and GitHub
  heading slugs.
- A wiki page marked `frozen=True` in `PAGES` is hand-curated from then on and
  is never overwritten: today that is `start-here/github-portfolio-setup.md`,
  which CS 491 / CS 591 replaced with a page about the course repository
  template, and `modules/module-1/overview.md`, which is the pathway through
  Module 1. Module 1's lecture, lesson and lab pages and its Workflow Audit
  page are hand-written too; the four wiki pages they were arranged from are
  written under `archive/module-1/` (`retired_from` in `PAGES`). The other
  hand-written pages (landing page, the rest of
  `start-here/*`, `about/*`, the interactive-activity pages, the guest
  lectures, and the log) never came from the wiki, so the script does not
  write them at all.
- The constants above the `PATCHES` table carry the CS 491 / CS 591 framing of
  the module pages: what is homework, what is ungraded practice, and "see
  Canvas" in place of the wiki's grade weights, certificate rule, eight-hour
  module budget and free alternative.
- `--check` writes to a temporary directory and diffs against `docs/` (CI can
  run it to prove `docs/` matches the pinned wiki); `--only <page>` converts
  one page; `--notebooks` renders the learner notebooks into lab pages via
  `scripts/render_notebooks.py`. `scripts/optimize_images.py` copies exactly
  the referenced originals from `images/` into `docs/assets/images/`,
  downscaled to at most 1600 px wide.
- Section `index.md` files, `about/wiki-crosswalk.md`, and the image manifest
  are derived outputs; edit the script, not those files.

If the site moves to another repository, `site_url`, `repo_url`,
`repo_name`, `edit_uri`, and the two `REPO_SLUG` constants
(`scripts/migrate_wiki.py`, `scripts/render_notebooks.py`) change together,
and the pipeline and `render_notebooks.py` are re-run so the edit links and
the download and GitHub buttons follow. That is how this copy moved
to `unm-cs/aiaa-s27` on 2026-12-13.

The Module 3 lab notebook also fetches its corpus from this site first: the `COURSE_MATERIALS` URL in `docs/materials/module3/Module-3-Lab.ipynb` changes with them. It falls back to NIST's copies, so a stale URL degrades the download rather than breaking it.

## Deployment

Pushing to `main` runs `.github/workflows/docs.yml`: OKF validation, the
course lint, the llms.txt drift check, a strict Zensical build, the
agent-surface post-processing, post-build assertions, and a deploy to GitHub
Pages at <https://unm-cs.github.io/aiaa-s27/>. Pull
requests get the validation and build jobs without the deploy; a monthly
scheduled run surfaces `stale_after` warnings. The workflow enables Pages
automatically (`configure-pages` with `enablement: true`); if the first
deploy fails on permissions, set Settings > Pages > Source to "GitHub
Actions" once and re-run.

## License

The course content - everything under `docs/`, including the pages, images
and downloadable materials - is licensed
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (`LICENSE`). CC BY
is approved for Free Cultural Works and meets the Open Definition, so the
course qualifies as an open educational resource; reuse and adaptation,
including commercial reuse, need only credit the original.

Copyright 2026 The Regents of the University of New Mexico, Center for
Advanced Research Computing. The course was developed at the Arizona
Institute for Artificial Intelligence (AI2S) and the Office of Responsible
Artificial Intelligence at the University of Arizona and released there under
[CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/); that original
remains public domain and available upstream. Credit to Carlos
Lizárraga-Celaya, Michelle Yung, Michele Cosi and Tyson Swetnam is scholarly
practice, not a license condition.

The site's own source code is licensed separately under the BSD 3-Clause
License (`LICENSE-CODE`, UNM Regents), because Creative Commons licenses are
not intended for software. That covers `scripts/`, the site configuration and
the stylesheet.

Third-party material quoted or linked by the course keeps its own terms, and
the University of Arizona name and marks are not covered by either license.
See `docs/about/license-and-attribution.md`.
