#!/usr/bin/env python3
"""Cross-document consistency check for the labs and the pages that describe them.

The validators (okf_validate, site_lint, check_site) check structure; none of
them notices when two documents disagree. This script checks that they agree:

  1. Submission filenames: each lab notebook, its activities page and the labs
     page all name ModuleN_Lab_[YourName].ipynb.
  2. No time estimates: no page under docs/modules/ and no lab notebook
     (any cell, or the file's raw text) contains the words "Estimated time"
     or "Estimated study time".
  3. Learning-objective labels: the Module 4 and 5 notebooks cite the
     objectives their overview's checklist maps to the lab and project.
  4. Provider defaults: every notebook defaults to the course model on Ollama
     (qwen3.5:9b), the labs page says so module by module, and no notebook or
     student-facing page still tells a student to use a retired model name.
     Access: the pages and notebooks carry the same GPU-access sentence, which
     names the course's CyVerse workshop, and none describes the old route.
  5. Lab contents: the pages describe the tools, sections and title the
     notebooks actually have.
  6. Module 1 no longer says learners operate Claude Desktop, and the Module 2
     lesson and reading guide list the same six trade-off dimensions.
  7. Answer keys: 25 collapsibles per quiz page, and feedback for every option
     of all 125 questions.

Several expectations encode decisions the course owners made on 2026-09-11;
docs/log.md records them under that date. The provider defaults encode the
instructor's decision of 2026-12-14 (the course model is qwen3.5:9b on the
Ollama server of the MESA GPU build; hosted providers are alternatives). The
access checks encode the instructor's answers of 2026-12-15 (the class gets
interactive-app and GPU access by enrolling in the course's CyVerse workshop).
The time-estimate check encodes the instructor's decision of 2026-12-16 (no
"Estimated time" lines on the module pages or in the lab notebooks). The same
day it was extended to "Estimated study time", the form the reading guides of
Modules 1, 3 and 4 used for the same thing.
Until then this script compared the "Estimated time" lines of the activities
pages with the labs guide's table and the notebook headers. The activities
lines, the table's column and the header times of Modules 2, 4 and 5 are gone.
The Module 3 notebook still opens with "**Time:** Part A about 2 hours, Part B
about 2 hours" (it does not use the words, and is on the list of other time
statements left for the instructor in docs/log.md); no page repeats it now, so
nothing checks it.
When an author changes one on purpose, update the check in the same commit. Not
run in CI.

Only the learner notebooks under docs/materials/ are read. This repository
holds no instructor solution notebooks (they were removed on 2026-12-13, with
the checks that compared them to the learner copies), and none may be added.

Usage: python3 scripts/check_consistency.py
Exit code 1 if any check fails.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "docs"
fails = 0


def check(label, ok, detail=""):
    global fails
    fails += not ok
    print(("PASS " if ok else "FAIL ") + label + (f"  [{detail}]" if detail and not ok else ""))


def md(nbpath):
    nb = json.loads((ROOT / nbpath).read_text())
    return "\n".join("".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "markdown")


def code(nbpath):
    nb = json.loads((ROOT / nbpath).read_text())
    return "\n".join("".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "code")


NB = {2: "docs/materials/module2/Module-2-Guided-Lab-Notebook.ipynb", 3: "docs/materials/module3/Module-3-Lab.ipynb",
      4: "docs/materials/module4/Module4_Learner_Starter.ipynb", 5: "docs/materials/module5/Module5_Learner_Starter.ipynb"}
labs = (D / "start-here/labs-and-notebooks.md").read_text()
FN = re.compile(r"Module\d_[A-Za-z0-9_]*\[YourName\]\.ipynb")

print("== submission filenames")
for m, nb in NB.items():
    want = {f"Module{m}_Lab_[YourName].ipynb"}
    act = (D / f"modules/module-{m}/activities.md").read_text()
    check(f"M{m} notebook", set(FN.findall(md(nb))) == want, set(FN.findall(md(nb))))
    check(f"M{m} activities page", set(FN.findall(act)) == want, set(FN.findall(act)))
    check(f"M{m} labs-page list", f"`Module{m}_Lab_[YourName].ipynb`" in labs)

print("== no time estimates")
# The module pages and the lab notebooks carry no "Estimated time" line (instructor's decision,
# 2026-12-16). The pipeline drops the wiki's heading times and "Estimated time" lines, and the
# notebooks' header cells no longer carry one. This fails if the words come back anywhere under
# docs/modules/ (the lab pages rendered from the notebooks included) or in a lab notebook: in a
# cell of any type (markdown, code or raw), or anywhere else in the file's text. "Estimated study
# time", which 14 lines in the reading guides of Modules 1, 3 and 4 used for the same thing until
# the pipeline dropped them on the same day, is matched too. It does not look for other statements
# of time ("**Time:**", a time column, "(~10 min)" after a reading), which were left in place.
# Guest-lecture, archive and course-design pages and the log are records and are not read.
EST_TIME = re.compile(r"Estimated\s+(?:study\s+)?time", re.I)


def everything(nbpath):
    """Every cell's source, whatever its type, followed by the file's raw text."""
    raw = (ROOT / nbpath).read_text()
    return "\n".join("".join(c["source"]) for c in json.loads(raw)["cells"]) + "\n" + raw


timed = [str(p.relative_to(D)) for p in sorted((D / "modules").rglob("*.md")) if EST_TIME.search(p.read_text())]
timed += [nb for nb in NB.values() if EST_TIME.search(everything(nb))]
check('no module page and no lab notebook contains "Estimated time" or "Estimated study time"', not timed, timed)

print("== learning-objective labels vs overview checklist")
for m, want in ((4, "**2, 3 and 4** in the Module 4 overview"), (5, "**2 and 3** in the Module 5 overview")):
    ov = (D / f"modules/module-{m}/overview.md").read_text()
    los = set()
    for kind in ("Lab", "Project"):
        r = re.search(rf"^\| \*\*{kind}\*\* \|[^|]*\| LO ([\d, ]+) \|", ov, re.M).group(1)
        los |= {int(x) for x in r.replace(" ", "").split(",")}
    check(f"M{m} overview maps lab+project to {sorted(los)}", want.startswith("**" + " and ".join(
        [", ".join(map(str, sorted(los)[:-1])), str(sorted(los)[-1])]) + "**"), sorted(los))
    check(f"M{m} {Path(NB[m]).name} cites them", want in md(NB[m]) and not re.search(r"LO \d\.\d", md(NB[m])))

print("== provider defaults")
COURSE_MODEL = "qwen3.5:9b"
# Each notebook's configuration variable must default to Ollama, and its code must name the model.
for m, pattern in ((2, r'^PROVIDER\s*=\s*"ollama"'), (3, r'^LLM_PROVIDER\s*=\s*"ollama"'),
                   (4, r'^PROVIDER\s*=\s*"ollama"'), (5, r'^PROVIDER\s*=\s*"ollama"')):
    c = code(NB[m])
    check(f"M{m} code default is ollama", bool(re.search(pattern, c, re.M)), pattern)
    check(f"M{m} notebook code names {COURSE_MODEL}", COURSE_MODEL in c)
    row = next((l for l in labs.split("\n") if l.startswith(f"| {m} | ")
                and not l.startswith(f"| {m} | [Module")), "")
    default_cell = row.split(" | ")[1] if row.count(" | ") >= 2 else ""   # "| N | default | alternatives |"
    check(f"M{m} labs provider row: default column is Ollama {COURSE_MODEL}",
          f"Ollama (`{COURSE_MODEL}`)" in default_cell, row[:70])
check("M3 code default embeddings are local", bool(re.search(r'^EMBEDDING_PATH\s*=\s*"local"', code(NB[3]), re.M)))
check("M5 notebook prose no longer names a hosted default",
      "The default is the NVIDIA API" not in md(NB[5]) and "The default is Hugging Face" not in md(NB[5]))
check("M5 notebook says the LangSmith key is still needed", "LangSmith" in md(NB[5]) and "LANGSMITH_API_KEY" in code(NB[5]))
# Model names the providers retired, or that the course replaced on 2026-12-14. A notebook or a
# student-facing lab page that still names one is telling a student to use it. The two resources
# pages keep `gpt-4o-mini` / `gpt-4o` in illustrative code, and the labs page names the retired
# models once, in the sentence that says what replaced them; both are exempt.
RETIRED = ("llama3.1", "llama3.2", "qwen3:8b", "meta/llama-3.1-70b-instruct", "gpt-4o-mini", "gpt-4.1-mini", "phi3:mini")
for m in NB:
    text = code(NB[m]) + "\n" + md(NB[m])
    hits = [r for r in RETIRED if r in text]
    check(f"M{m} notebook names no retired model", not hits, hits)
pages = ["start-here/syllabus.md", "start-here/how-this-course-works.md", "start-here/mesa-paseo.md", "index.md",
         "about/ai-agents.md",
         "modules/module-1/overview.md", "modules/module-1/labs/lab-a-run-a-language-model.md",
         "modules/module-1/labs/lab-b-hand-a-task-to-an-agent.md"] + [f"modules/module-{m}/activities.md" for m in NB]
hits = [(pg, r) for pg in pages for r in RETIRED if r in (D / pg).read_text()]
check("no student-facing page outside the labs guide names a retired model", not hits, hits)
note = labs.split("None of the hosted alternatives has been run")[-1].split("\n\n")[0] if \
    "None of the hosted alternatives has been run" in labs else ""
hits = [r for r in RETIRED if r in labs.replace(note, "")]
check("labs guide names retired models only where it says what replaced them", bool(note) and not hits, hits)
# How the class gets access (the instructor's answers of 2026-12-15): by enrolling in the course's
# CyVerse workshop, with a CyVerse account created under an @unm.edu address. Every page and notebook
# that says a GPU build needs GPU access carries the same sentence, the two pages that list the steps
# agree, and nothing still sends a student to the one-time request for interactive apps or says that
# GPU access is announced in Canvas. Archive, guest-lecture and course-design pages and the log are
# records and are not read.
WORKSHOP = "https://user.cyverse.org/workshops/221"
GPU_ACCESS = ("Launching a GPU build needs GPU access on your CyVerse account. You get it by enrolling in the "
              f"course's [CyVerse workshop]({WORKSHOP}).")


def flat(text):
    """The text on one line, without the site's link attribute, so a wrapped sentence still matches."""
    return " ".join(text.replace("{target=_blank}", "").split())


check("labs guide carries the GPU-access sentence", GPU_ACCESS in flat(labs))
for m in NB:
    check(f"M{m} notebook carries the GPU-access sentence", GPU_ACCESS in flat(md(NB[m])))
# The landing page does not carry the sentence: step 3 of its list says the same thing a few lines
# above where the sentence would be, so it is checked with the steps below.
carriers = [pg for pg in pages if pg not in ("about/ai-agents.md", "index.md")] + \
    [f"modules/module-{m}/lab-notebook.md" for m in NB]
missing = [pg for pg in carriers if GPU_ACCESS not in flat((D / pg).read_text())]
check("every page that says a GPU build needs GPU access carries the same sentence", not missing, missing)
check("the agent guide names the workshop", f"]({WORKSHOP})" in flat((D / "about/ai-agents.md").read_text()))
STEPS = ("`NetID@unm.edu`", "Only an @unm.edu address works for this course", f"]({WORKSHOP})",
         "select **Enroll**",
         "Enrolling in the workshop gives your account access to the interactive apps the labs use, including the "
         "GPU builds. You do not send a separate access request.", "tell the instructor")
for pg in ("start-here/syllabus.md", "index.md"):
    lost = [s for s in STEPS if s not in flat((D / pg).read_text())]
    check(f"{pg} gives the account and workshop steps", not lost, lost)
OLD_ACCESS = re.compile(r"one-time\s+request|request-app-access|one\s+to\s+two\s+days|ow\s+the\s+class\s+gets\s+it\s+is\s+announced")
RECORDS = ("archive", "guest-lectures", "course-design")
stale = [str(p.relative_to(D)) for p in D.rglob("*.md")
         if p.relative_to(D).parts[0] not in RECORDS and p.name != "log.md" and OLD_ACCESS.search(p.read_text())]
stale += [NB[m] for m in NB if OLD_ACCESS.search(md(NB[m]))]
check("no page or notebook still describes the old access route", not stale, stale)
check("labs guide says the notebooks are not yet run with the model or in MESA",
      "have not yet been run with `qwen3.5:9b`" in " ".join(labs.split()))

print("== notebook content vs activities description")
act5 = (D / "modules/module-5/activities.md").read_text()
check("M5 activities: no webpage-reading tool", "webpage reading" not in act5 and "calculator" in act5)
check("M5 notebook tools are search + calculator", "tools = [search, calculator]" in code(NB[5]))
check("M5 notebook: no CI/CD or regression-suite Lab B",
      not re.search(r"CI/CD|regression|Evaluation Pipeline|Pipeline Report", md(NB[5])), "")
nb4 = md(NB[4])
nb2 = json.loads((ROOT / NB[2]).read_text())
check("M2 notebook has a scaffolded project section before submission",
      [c.get("id") for c in nb2["cells"]].index("project-tool") < [c.get("id") for c in nb2["cells"]].index("submission")
      and "# Hands-On Project — Add Your Own Tool" in md(NB[2]))
check("M4 notebook sections 1-4 exist", all(f"## {i}. " in nb4 for i in range(1, 5)))
check("M4 notebook: no stale Lab A/Lab B labels", not re.search(r"\bLab [AB]\b", nb4),
      re.findall(r".{30}\bLab [AB]\b.{20}", nb4))
stale = [p for p in D.rglob("*.md") if "CI/CD Evaluation Pipeline" in p.read_text()
         and p.name != "log.md"]
check("no page still carries the old Module 5 title", not stale, stale)
check("labs page M3 note describes the download", "downloads them" in labs and "upload cell the notebook" not in labs)

print("== Module 1 and Claude Desktop")
hits = [str(p.relative_to(D)) for p in D.rglob("*.md") if not str(p).startswith(str(D / "archive"))
        and p.name != "log.md"
        and re.search(r"Operate Claude Desktop|operating Claude Desktop|introducing \[?Claude Desktop|"
                      r"Guided Labs: Claude Desktop|interaction with Claude Desktop|no-code automation pipeline using",
                      p.read_text())]
check("no page says learners operate Claude Desktop in the labs", not hits, hits)

print("== Module 2 six dimensions")
fc = (D / "modules/module-2/foundational-concepts.md").read_text()
rg = (D / "modules/module-2/reading-guides.md").read_text()
table = re.findall(r"^\| \*\*([^*]+)\*\* \|", fc.split("The Six-Dimension Trade-off Assessment Framework")[1].split("\n\n", 2)[1], re.M)
guide = re.findall(r"^\s+\d\. \*([^*]+)\*", rg.split("Six assessment dimensions")[1].split("- **Multi-objective")[0], re.M)
check("lesson table dimensions == reading guide dimensions", [t.lower() for t in table] == [g.lower() for g in guide],
      (table, guide))

print("== Module 4 coordination overhead")
m4 = {n: (D / f"modules/module-4/{n}.md").read_text() for n in ("foundational-concepts", "reading-guides", "chapter-quizzes")}
check("M4 lesson names both coordination measures",
      "*coordination overhead ratio*" in m4["foundational-concepts"] and "*coordination share*" in m4["foundational-concepts"])
bad = [l.strip()[:80] for t in m4.values() for l in t.split("\n")
       if re.search(r"(?<!\d)40%", l) and "share" not in l and not re.match(r"\s*[A-D]\. ", l)]
check("every Module 4 use of the 40% rule names the coordination share", not bad, bad)

M1_LESSONS = ("what-ai-agents-are", "the-automation-ecosystem", "ai-literacy", "workflow-thinking", "responsible-ai")


def quiz_chapters(m):
    """The module's practice quizzes, one text for each chapter.

    Modules 2 to 5 keep the five on one chapter-quizzes page. Module 1 has been arranged by lesson
    since 2026-12-23: each quiz is the "Check your understanding" section of its lesson page.
    """
    if m == 1:
        return [(D / f"modules/module-1/lessons/{s}.md").read_text()
                .split("{ #check-your-understanding }")[1].split("\n## Next")[0] for s in M1_LESSONS]
    t = (D / f"modules/module-{m}/chapter-quizzes.md").read_text()
    return re.split(r"(?m)^## .*\{ #chapter-\d+-quiz \}", t)[1:]


print("== quiz keys")
total = 0
for m in range(1, 6):
    n = sum(ch.count('??? success "Show answer and feedback"') for ch in quiz_chapters(m))
    check(f"M{m} has 25 answer collapsibles", n == 25, n)
    for ch in quiz_chapters(m):
        for q in re.split(r"(?m)^### Question [\d.]+.*$", ch)[1:]:
            stem, _, key = q.partition("??? success")
            opts = set(re.findall(r"(?m)^\s*(?:[-*]\s*)?\**([A-D])[.)]\**\s", stem))
            fb = set(re.findall(r"\*\*([A-D])\b", key))
            total += 1
            if not opts or opts - fb:
                check(f"M{m} question with options {sorted(opts)} has feedback for each", False, sorted(fb))
check(f"all {total} questions have feedback for every option", total == 125, total)
# Hedges seen in wrong-option labels before 2026-09-11: "is partially correct", "is plausible but less
# optimal", "is partially valid". A wrong option's label should say it is incorrect, full stop.
HEDGES = r"partial|partly|plausible|defensible|reasonable|arguabl|also (valid|correct|right)|less optimal|weaker|half"
partly = [f"M{m}: {l.strip()[:60]}" for m in range(1, 6)
          for ch in quiz_chapters(m) for l in ch.split("\n")
          if (h := re.match(r"❌ \*\*([A-D] is [^*]*)\*\*", l.strip())) and re.search(HEDGES, h.group(1), re.I)]
check("no option is marked wrong while its feedback calls it partially right", not partly, partly)
q2 = (D / "modules/module-2/chapter-quizzes.md").read_text()
q1 = re.split(r"(?m)^### Question", q2.split("{ #chapter-5-quiz }")[1])[1]
check("M2 ch5 Q1 keyed B without a pending note",
      "**Correct Answer: B**\n" in q1 and "pending" not in q1 and "B or C" not in q1)

print("== MCP lab starter files")
# The Module 2 MCP lab page shows its two starter files in full, and the same files are served
# from docs/materials/ for `curl`. This fails if the page and a file differ.
import textwrap
mcp_lab = (D / "modules/module-2/labs/mcp-server-lab.md").read_text()
blocks = [textwrap.dedent(b).strip() for b in re.findall(r"(?ms)^[ ]*```python\n(.*?)^[ ]*```", mcp_lab)]
for name in ("weather_server.py", "inspect_server.py"):
    src = (D / "materials/module2/mcp-lab" / name).read_text().strip()
    check(f"MCP lab page shows {name} as the file is", src in blocks)
    check(f"MCP lab page gives the download address of {name}",
          f"https://unm-cs.github.io/aiaa-s27/materials/module2/mcp-lab/{name}" in mcp_lab)

print(f"\n{'ALL CONSISTENT' if not fails else f'{fails} FAILURE(S)'}")
raise SystemExit(1 if fails else 0)
