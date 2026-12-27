# Agent guide -- AI Automation and Agents

This repository (`unm-cs/aiaa-s27`) is the course site for **AI Automation
and Agents**, taught in Spring 2027 as CS 491 / CS 591 in the Department of
Computer Science at the University of New Mexico. It is built with
[Zensical](https://zensical.org) and deployed to
<https://unm-cs.github.io/aiaa-s27/>. The syllabus of record (grading, due
dates, policies) is in UNM Canvas and is not published here. The
`docs/` tree is an **Open Knowledge Format (OKF) v0.3 knowledge bundle**
([spec](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md)):
every content page carries YAML frontmatter with `type`, `description`,
`tags`, provenance (`generated`, `sources`, `authorship`), and lifecycle
(`status`, `stale_after`, `superseded_by`) fields. Section `index.md` files
are OKF §8 directory listings (no frontmatter); `docs/log.md` is the OKF §9
dated change log.

Most pages are produced by `scripts/migrate_wiki.py` from a pinned commit of
the [course wiki](https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki)
while the content team keeps editing there. Interactive materials (quiz,
survey, notebooks, PDFs) live under `docs/materials/` and are served verbatim.
The repository is public and holds **no instructor solutions**: the
`instructor/` folder was removed from the tree and from the history on
2026-12-13, and none may be added.

## Reading the corpus

- `docs/llms.txt` -- linked outline of every page with its description.
- `docs/llms-full.txt` -- the entire corpus in one file, frontmatter
  included (about 1 MB).
- On the deployed site, any page URL + `index.md` is that page's Markdown
  source (e.g. `/modules/module-1/overview/index.md`); rendered pages carry
  `okf:*` meta tags and a `<link rel="alternate" type="text/markdown">`.
- **Trust**: a page without a `verified:` key is **unverified** (OKF §5.3).
  Migrated and agent-written pages are unverified by design; only an
  instructor's `verified: { by: "human:<netid>", at: ... }` promotes a page
  to human-reviewed.
- **Status**: `stable` is the default; `draft` means the content team has not
  finished the page or a content conflict is left visible (a "Draft"
  admonition sits at the top); `deprecated` means the page is history and
  points at its replacement through `superseded_by`.
- **`stale_after`**: pages tagged with a fast-moving tool (LangChain,
  LangGraph, CrewAI, LangSmith, Ollama, OpenWork, Paseo, n8n, vendor pricing)
  carry an ISO 8601 horizon of last wiki change + 12 months; after it, treat
  version numbers, menus, and prices as suspect.
- **`docs/archive/`** is history: superseded drafts, the reversed lab
  checklists, old self-assessment quizzes. Those pages are built and listed
  in `archive/index.md` but never appear in the navigation; do not cite them
  as current course content.
- **Built but unlisted** (instructor's request, 2026-12-16): the archive
  index, `archive/index.md`, and the wiki-to-site crosswalk,
  `about/wiki-crosswalk.md`, are in no entry of the `nav` in `zensical.toml`,
  and the About contents page and the home page do not list them. Both stay
  in the repository, the pipeline keeps generating them, and the build
  serves them at `/archive/` and `/about/wiki-crosswalk/`. `llms.txt`, the
  404 page and the agent guide still link the crosswalk, and it links each
  archived page; older log entries link both. Zensical builds every Markdown
  file under `docs/` whether or not the nav names it, and neither the strict
  build nor the lint objects to a page outside the nav.
  Do not put either page back in the nav, in a contents page or in a link
  for visitors unless the instructor asks.
- Chapter-quiz answer keys are public but collapsed inside `???` blocks;
  the interactive quiz carries its key in client-side JavaScript.

## Navigation

The site has five tabs (instructor's request, 2026-12-25): **Home**,
**Schedule**, **Lectures**, **Modules** and **About**. Do not add a sixth
without the instructor's word.

- **Home** is `docs/index.md`, a landing page: directions to the other tabs,
  the first-week list and the table of the five modules. The *Start here*
  pages (`start-here/*`) are a group under Home; *Start here* is not a tab.
  The first-week list stays on the landing page:
  `scripts/check_consistency.py` reads the account and workshop steps there.
- **Schedule** is `docs/schedule.md`, hand-written: the term week by week.
  It repeats the module weeks and the key dates of `start-here/syllabus.md`,
  so change the two together, and it lists the pages of each Module 1
  meeting, so change it when a lecture is added.
- **Lectures** opens with `lectures/index.md`, which the pipeline generates
  from the pages under `modules/module-N/lectures/`. A lecture page stays in
  its module's directory and is listed in the nav under Lectures, not under
  the module, because a page has one place in the nav.
- **About** holds the *Guest lectures* and *Course design* sections as
  groups; their directories and addresses did not change.

No page was moved for the tabs, so no address changed.

## Commands

```bash
uv venv --python 3.12 .venv                                        # system Python is too old
uv pip install --python .venv/bin/python -r requirements-dev.txt   # requirements.txt alone builds the site
.venv/bin/zensical serve                                           # live preview at http://localhost:8000
.venv/bin/zensical build --clean --strict                          # static site -> site/ ("No issues found")
.venv/bin/python scripts/okf_validate.py docs                      # OKF conformance (CI-enforced)
.venv/bin/python scripts/site_lint.py docs zensical.toml           # course rules on top of OKF (CI-enforced)
.venv/bin/python scripts/gen_llms_txt.py                           # regenerate llms.txt indexes (CI checks drift)
.venv/bin/python scripts/postbuild_agent_surface.py site           # after build: md mirror + okf meta + robots.txt
.venv/bin/python scripts/check_site.py site                        # post-build assertions on site/ (CI-enforced)
.venv/bin/python scripts/check_consistency.py                      # labs agree with the pages describing them (manual, not CI)
.venv/bin/python scripts/migrate_wiki.py                           # reproducible wiki -> docs/ pipeline
.venv/bin/python scripts/migrate_wiki.py --check                   # prove docs/ matches the pinned wiki (no writes)
.venv/bin/python scripts/migrate_wiki.py --only <wiki-page>        # convert a single page
.venv/bin/python scripts/migrate_wiki.py --notebooks               # also render the learner notebooks
.venv/bin/python scripts/render_notebooks.py                       # .ipynb -> lab pages with download and GitHub buttons
.venv/bin/python scripts/optimize_images.py [--report]             # images/ -> docs/assets/images/ (referenced only)
.venv/bin/python scripts/make_social_card.py [--check]             # redraw docs/assets/social-card.png (og:image; not CI)
```

`.sources/` (gitignored) holds the clones the pipeline reads: `wiki-v2` (the
wiki, pinned to `WIKI_REF`) and `repo-v2` (images and notebooks, pinned to
`ASSETS_REF`). `WIKI_DIR` / `ASSETS_DIR` override the locations
(`render_notebooks.py` reads the second one as `COURSE_ASSETS_REPO`).

## Editing rules

1. **Pipeline-owned pages get fixed in the script, not in `docs/`.**
   Everything `scripts/migrate_wiki.py` writes -- the pages of Modules 2 to 5
   (`overview`, `foundational-concepts`, `reading-guides`, `chapter-quizzes`,
   `activities`, `resources`, `lab-notebook`), Module 1 `resources.md`,
   `readings/` and `worksheets/`, `course-design/{learning-design,development-plan}.md`,
   everything under `archive/`, and
   `about/wiki-crosswalk.md` -- is regenerated on the next run. Put literal
   text fixes in the script's `PATCHES` dict, page metadata (title, type,
   tags, status, `stale_after`) in its `PAGES` entry, image alt text in
   `ALT_TEXT`, or set `frozen=True` and curate the file in-repo from then on.
   The pipeline also carries the CS 491 / CS 591 framing of the module pages
   (what is homework, what is ungraded practice, "see Canvas"): the constants
   above its `PATCHES` table. State no grade weight, point value, workload
   total or course policy on a page; those are in Canvas. **One exception**
   (instructor's decision, 2026-12-26: "Add grading to site"): the *Grading*
   section of `docs/start-here/how-this-course-works.md` repeats the
   component weights, the project shares, the grade scale and the credit/no
   credit rules from the instructor's syllabus. Every other page links to
   that section and repeats none of its numbers. Change the section only to
   match the syllabus; the late-work policy, regrade requests and the other
   policies stay in Canvas. The syllabus defines no point total, so write
   none.
   **No "Estimated time" lines** (instructor's decision, 2026-12-16: "we
   are not going to suggest this to people"): no module page and no lab
   notebook carries one, and none carries an "**Estimated study time:**"
   line, which did the same job in the reading guides of Modules 1, 3 and 4.
   The pipeline cuts a time such as "(~10 min)" off a wiki heading and
   writes nothing in its place, drops the wiki's "**Estimated time:**" and
   "**Estimated study time:**" body lines, and reports an error if either
   form of the words is still on a module page after conversion.
   `render_notebooks.py` writes no `time_estimate` on a lab page;
   `scripts/check_consistency.py` fails if either form comes back on a
   module page or in a lab notebook. Other statements of time on those pages
   and in the notebooks (for example the time columns of the overview
   checklists, "(~22 min)" after a reading and "**Time:**" under notebook
   steps) were left for the instructor to decide; the 2026-12-16 entries of
   `docs/log.md` list them.
   **Hand-written pages** are edited directly: `docs/index.md`,
   `docs/schedule.md`,
   `start-here/*` (`github-portfolio-setup.md` came from the wiki and has been
   frozen in the pipeline since 2026-12-13),
   `about/*` (except the crosswalk),
   `modules/module-1/{concept-quiz,diagnostic-survey}.md`, `guest-lectures/*`
   (except its generated `index.md`), and `log.md`.
   **Module 1 is arranged by lesson and is hand-written** (instructor's
   decision, 2026-12-23, after the
   [MESA trainings](https://idss-mesa.github.io/trainings/)):
   `modules/module-1/overview.md` (the pathway by class meeting; it came from
   the wiki and is frozen in the pipeline), `lectures/*`, `lessons/*`,
   `labs/*` and `workflow-audit.md`. Edit them directly.
   **Module 2 has three hand-written lessons** on the Model Context Protocol
   (instructor's request, 2026-12-25): `modules/module-2/lessons/*` (except
   its generated `index.md`). The other Module 2 pages stay pipeline-owned;
   the overview links the lessons through a `PATCHES` entry. The MCP lessons
   state versions of fast-moving tools (the MCP specification, SDKs,
   LangChain, OpenCode) as read on a date: check the tool's documentation
   before changing a command, and keep the note that the code was not run
   until someone runs it. They have no *Reading guide* part.
   **Module 2 has one hand-written lab**, the MCP lab (instructor's request,
   2026-12-25: "create an MCP lab for Module 2"):
   `modules/module-2/labs/mcp-server-lab.md` (the folder's `index.md` is
   generated). It is done in a terminal of MESA Paseo, not in a notebook,
   and it is separate from the pipeline-owned `lab-notebook.md`. Its two
   starter files are `docs/materials/module2/mcp-lab/weather_server.py` and
   `inspect_server.py`; the page shows both in full, and
   `scripts/check_consistency.py` fails if the page and a file differ, so
   change them together. What the lab says about the class app (OpenCode
   1.19.4 and its `mcp` and `permission` config keys, the MCP servers the
   app configures, Python from conda with no `uv`, Node.js 22.23.4, one
   port reaching the browser) was read on 2026-12-25 from the public build
   files of `idss-mesa/cli` and `idss-mesa/paseo`, not from a running app:
   read those files again before changing a command, and when the app's
   OpenCode moves to version 2 rewrite the `opencode.json` of the lab and of
   MCP Lesson 1 (version 2 uses `mcp.servers`, `disabled` and a
   `permissions` list). The two Python files were run on 2026-12-26 on a
   Mac (Python 3.12, SDK 2.4.1) for Part B, steps 3, 4 and 7. Nobody has
   done the lab in the class app, Parts A, C and D have not been run, and
   the page says so; it gives "You should see" only for what was seen in
   that run or what the tools' documentation states. Run both files again
   after changing either. Whether the lab is assigned is the instructor's
   decision, so the page sends the student to Canvas for that.
   A lesson page has the
   parts *You will*, *You need*, *The idea in one sentence*, *The lesson*,
   *Read and watch*, *Reading guide*, *Check your understanding* and *Next*;
   a lab page has *You will*, *You need*, *Steps* (each with "You should
   see"), *Check it worked*, *If it didn't*, *Turn it in* and *Next*. Write
   "You should see" only for what is known: do not invent what a tool prints.
   The four wiki pages they replaced are pipeline-owned archive pages
   (`archive/module-1/{foundational-concepts,reading-guides,chapter-quizzes,activities}.md`,
   `retired_from` in their `PAGES` entries), so a lesson is not regenerated
   from the wiki. Lab B's agent interface is Openwork (instructor's
   decision, 2026-12-23: "Keep Openwork", when offered a coding agent in the
   MESA GPU build instead), so do not replace it. Its steps for the class in
   MESA are not written and are given in class and in Canvas: do not invent
   them. The app the class works in is MESA Paseo Sandbox, in its GPU build
   (instructor's decision, 2026-12-23: Paseo replaces JupyterLab as the
   required interface). `start-here/mesa-paseo.md` (*Work in MESA Paseo*) is
   its tutorial, hand-written and `status: draft` until someone follows it
   from start to finish with a student's account; its screen names were read
   from a running GPU build, so change them only from the app itself. Paseo
   0.20.2 opens an `.ipynb` file as JSON text and has no cell view, so the
   four lab notebooks of Modules 2 to 5 are still opened in MESA JupyterLab,
   and the pages say so. The instructor chose this the same day ("Keep
   JupyterLab", when offered script versions of the labs or a notebook view
   in the Paseo image instead), so do not move the notebooks to Paseo. UNM's own AI service, nebulaONE (`https://nebulaone-ai.unm.edu/`), is listed as an optional resource on `start-here/syllabus.md` and `start-here/how-this-course-works.md` (instructor's statement, 2026-12-24: it should be rolling out in January and will be available to the students). Its address shows only a Microsoft sign-in, so do not write which models or features it has, and do not make it a requirement of any lab. Modules 2 to 5 are still laid out by type of
   page.
   **Generated files** are never edited by hand: every section `index.md`
   (`lectures/index.md` among them),
   `about/wiki-crosswalk.md`, `docs/llms.txt`, `docs/llms-full.txt`.
   Run `migrate_wiki.py --check` after changing the script; it must exit 0.

2. **Every content page carries the frontmatter contract.** Start from
   `templates/page.md`:

   ```yaml
   ---
   title: "Module 1 Activities"
   description: "One sentence used by search, cards, llms.txt, and agents."
   type: Activity
   tags: [module-1, student-facing, activities, ollama]   # scope tag, audience tag, then topics
   module: 1                     # module pages only
   # time_estimate: "30 minutes" # optional, and not for a module page from the pipeline or a lab page (they carry none);
                                 # a few hand-written pages and one archived draft carry it
   status: stable                # draft | stable | deprecated
   stale_after: "2027-07-22T00:00:00Z"   # required when a tool tag is present
   generated:
     by: "human:<netid>"         # or process:scripts/migrate_wiki.py, process:nbconvert, an agent id
     at: "2026-09-08T00:00:00Z"
   sources:
     - id: wiki-v2
       resource: "https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Module-1:-Activities"
       title: "AI Automation and Agents v2 wiki: Module-1:-Activities"
       author: "Michelle Yung; Carlos Lizárraga-Celaya"
       last_modified: "2026-07-22T16:42:32-07:00"
   ---
   ```

   OKF v0.3 rules that bear on this contract:

   - A path in the frontmatter (`superseded_by`) resolves from the directory
     of its own file, or from `docs/` when it starts with `/` (§6.2).
   - A timestamp is an RFC 3339 date-time with an offset, as in the example,
     or a date. Write `generated.at` as a date-time (§5).
   - `generated.at` is the time of the last meaningful change to the
     content. A repair to format, whitespace or a link does not change it
     (§5.2).
   - Do not repeat a key in a frontmatter block (§4).
   - Two things here do not follow a v0.3 SHOULD, and `okf_validate.py`
     prints each as one note. `sources[].author` holds real names on most
     pages, where §7 asks for an actor (`human:<id>`, `team:<id>`). The
     site's own keys (`module`, `time_estimate`, `authorship`, `wiki_page`)
     have no `x-<producer>-` prefix (§4.1). Both wait on the instructor's
     decision (`docs/log.md`, 2026-12-25): do not rewrite the authors or
     rename the keys without it. Write the author of a new source that is an
     organization as `team:<name>`.

   `type` comes from a closed set (the lint warns on anything else):

   | `type` | Use for |
   | --- | --- |
   | `Overview` | Module overviews (outcomes, checklist, what is homework and what is practice) |
   | `Lesson` | Foundational-concepts lessons |
   | `Reading Guide` | Chapter-by-chapter guides to an assigned text |
   | `Reading` | A reading hosted on the site (summary, comparison, primer) |
   | `Activity` | Module activity sets and individual activities |
   | `Worksheet` | Fill-in worksheets (glossary, comparison diagram) |
   | `Lab` | Notebook labs and lab checklists |
   | `Assessment` | Chapter quizzes, the concept quiz, the diagnostic survey |
   | `Resource List` | Additional suggested resources |
   | `Tutorial` | Setup guides (GitHub and the course repository) |
   | `Guide` | How-to pages about the course itself (start here, contributing) |
   | `Course Design` | Learning design, development plan, reviews |
   | `Policy` | License and attribution |
   | `Reference` | Crosswalk, the agent guide, indexes of record |

   Root `docs/index.md` is the only `index.md` with frontmatter
   (`okf_version: "0.3"`, `title`, `description`, `license`, and `hide`,
   which is Zensical's key). These are the bundle metadata of OKF §8.1;
   keep them when you edit the page.
   Section indexes have none: `# Title`, a blurb, then
   `* [Title](file.md) - description` in nav order. A page in the pipeline's
   `UNLISTED` set (the wiki crosswalk) is left out of its section's index.

3. **Images go through `docs/assets/images/` only.** Put the full-resolution
   original in `images/`, reference it from the page as
   `![Alt text](../../assets/images/Name.png){ width="900" }` (byte-exact,
   case-sensitive filename; alt text required), and run
   `scripts/optimize_images.py`, which copies exactly the referenced files
   downscaled to at most 1600 px. Never link a GitHub `blob/main/images` URL
   or use `<p><img ...>`; the lint rejects both.

4. **Materials are self-contained and live under `docs/materials/`.** HTML
   activities make no `http(s)://` requests (the lint checks `src=`, `href=`
   and CSS `url()`; an `<a href>` hyperlink a reader may click is allowed). Learner
   notebooks sit in `docs/materials/moduleN/` and are rendered to
   `modules/module-N/lab-notebook.md` by `render_notebooks.py`; the
   download and GitHub buttons derive from the `REPO_SLUG` constant. The
   course does not use Google Colab: the notebooks run in MESA JupyterLab
   with a CyVerse account or in Jupyter on the student's own computer, no
   lab page carries an Open-in-Colab badge, and no page may send a student
   to Colab or ask for a Google account. The steps are on
   `start-here/labs-and-notebooks.md` (*Labs, notebooks, and API keys*).
   **The course model** (instructor's decision, 2026-12-14) is `qwen3.5:9b`,
   run by the Ollama server in the GPU build of a MESA app; a student runs
   `ollama-setup` in a terminal once per session to pull it. It is the
   default in all four lab notebooks and in Module 1 Lab A, and it needs no
   API key for the model. Hosted providers are optional alternatives a
   student selects in a notebook's configuration cell (OpenAI `gpt-6-luna`;
   Hugging Face and Groq `openai/gpt-oss-120b`; NVIDIA `qwen/qwen4-35b-a3b`),
   and Module 5 needs a LangSmith API key. A page that names the model or
   says how a lab reaches one must agree with the labs guide; the pipeline's
   wording is in the `COURSE_MODEL`, `GPU_ACCESS` and `lab_model()` constants
   of `scripts/migrate_wiki.py`, and `scripts/check_consistency.py` checks
   the notebooks against the guide.
   **Access to the apps** (instructor's answers, 2026-12-15): a student
   creates a CyVerse account with an @unm.edu address only, then enrolls in
   the course's CyVerse workshop, <https://user.cyverse.org/workshops/221>.
   Enrolling gives the account access to interactive apps and to the GPU
   builds, so no page sends a student to CyVerse's separate one-time request
   for interactive apps. The numbered steps are on `start-here/syllabus.md`
   (*What you need*) and in week-1 step 4 of `docs/index.md`; every other
   page and the four notebooks carry one sentence: "Launching a GPU build
   needs GPU access on your CyVerse account. You get it by enrolling in the
   course's [CyVerse workshop](https://user.cyverse.org/workshops/221)."
   Nobody has checked from a student account that an enrolled account can
   launch a GPU build. No page may state the workshop's dates, how long its
   access lasts, or a quota or resource limit.
   Until someone has run the labs with the model in a MESA GPU session, no
   page may say they were tested with it, and no page may state a speed, a
   run time or a GPU memory figure for it.
   **No instructor solutions.** This repository holds no instructor solution
   notebooks and none may be added, under `instructor/` or anywhere else;
   the lint still fails any link into `instructor/`. The collapsed answer
   keys of the on-site practice quizzes stay, because those quizzes are for
   self-study.

5. **Markdown that renders here, not on GitHub.** Callouts are admonitions
   (`!!! note`, `!!! tip "Hint"`, `!!! warning`); GitHub `> [!NOTE]` alert
   syntax is forbidden, as are one-column pipe tables used as callouts.
   Answer keys and feedback live only inside `??? success "Show answer and
   feedback"` collapsibles (the lint forbids a bare `Correct Answer:` or
   `**Feedback:**` line). Exactly one `# H1` per page, matching `title`.
   Code goes in fences with a language.

6. **Links.** Internal links are relative paths to the `.md` file
   (`../module-2/overview.md`, `../../assets/files/x.pdf`) and stay plain;
   external links get `{target=_blank}` (`scripts/externalize_links.py`
   sweeps them). Raw HTML `src`/`href` paths (the activity iframes) are not
   rewritten by the build, so they are written for the rendered directory URL
   (`../../../materials/module1/...`).

7. **Log every meaningful change** in `docs/log.md` under a `## YYYY-MM-DD`
   heading, newest first, bullets prefixed **Initialization / Migration /
   Creation / Update / Deprecation / Removal**.

8. **Before committing**: `okf_validate.py`, `site_lint.py`,
   `gen_llms_txt.py` (commit the regenerated `llms*.txt`), then
   `zensical build --clean --strict`. CI runs all of them and fails on any
   error or on llms drift.

9. **Never write `verified:`.** Only instructors do that, as
   `verified: { by: "human:<netid>", at: <ISO 8601> }`, and only after
   checking the page against the current syllabus and tools. Never emit a
   `generated.at` of "now": use one constant instant per change set so diffs
   stay reproducible.

10. **Deprecating a page**: set `status: deprecated`, add `superseded_by`
    (a path written relative to the deprecated page's own directory, which
    is how OKF v0.3 resolves it; the lint and the validator resolve it), move the file under `docs/archive/`
    (course-review documents may stay under `course-design/`), remove it from
    the nav, and log the change. Never delete a page that was ever deployed.
    One page has been deleted, on the instructor's word: the July 2026
    course review, `course-design/course-review-2026-07.md`, was removed from
    the site on 2026-12-16 at the instructor's request. Its wiki page,
    `Course-Review-Analysis-v1`, is in the pipeline's `DROPPED` and `REMOVED`
    tables, so a run does not write the page again and the crosswalk records
    the removal. Do not restore it.
