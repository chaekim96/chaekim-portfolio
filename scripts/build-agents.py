#!/usr/bin/env python3
"""Builds /projects/how-i-build-agents: the method behind the agent builds, and where each one stands.

Usage:  python3 scripts/build-agents.py
The four layers come from Harvey and Sierra's Full-Stack AI report, credited on the page. Keep BUILDS honest:
"Tested" says only what has been run, and "Not yet" says what hasn't.
"""
import html
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from stamp_shared import SITE_URL, page_og, CASE_HEAD_ASSETS, CASE_TOP, CASE_FOOT, CASE_SCRIPTS, build_mark, finish  # noqa: E402
from casekit import bullets, paras, table  # noqa: E402

e = html.escape
SLUG = "how-i-build-agents"
TITLE = "How I build and evaluate agents"
HEADLINE = "When an agent fails, find the layer that broke."
DESC = "How I build and evaluate AI agents: four layers, six rules, and an honest look at what I've tested and what I haven't."
REPORT = "https://www.harvey.ai/resources/white-papers/full-stack-ai-evaluating-ai-agents"

STACK = '''        <div class="ag-stack" role="group" aria-label="The four layers">
          <div><b>Product</b><span>What the person sees and does</span></div>
          <div><b>Harness</b><span>Context, tools and the code around the model</span></div>
          <div><b>Model</b><span>What reads, writes and decides</span></div>
          <div class="ag-stack__eval"><b>Evaluation</b><span>Runs under all three and shows which one to fix</span></div>
        </div>'''

# (slug, name, what it does, tested, not yet)
BUILDS = [
    ("spotify-review-triage", "Spotify Review Triage", "Labels 100,000 app reviews and recommends what to fix first.",
     "A blind second model, 20 planted errors, 5 prompt injections and 50 hand labels.",
     "A clean set of human labels. Many of my first 50 broke the guide."),
    ("review-labeler", "Review Labeler", "Asks whether a small fine-tuned model can do that labeling.",
     "The scorer, which reproduced the old results exactly.",
     "Any model. Training starts after the test set is locked."),
    ("personal-wiki", "Personal Wiki", "Answers questions from my notes, offline, with citations.",
     "Four questions with answers written in advance. Three passed.",
     "Whether a real citation also answers the question asked."),
    ("smartmodel", "SmartModel", "Recommends the cheapest Claude model that can handle a prompt.",
     "66 real prompts scored and logged.",
     "Whether the recommendations were right."),
    ("code-improver", "Code Improver", "Reviews changed code without being able to edit it.",
     "One real review. Its top finding checked out.",
     "Six test cases are written, with decoys it should leave alone. No scores yet."),
    ("parallel-prospect-brief", "Parallel Prospect Brief", "Turns a company name into a cited sales brief.",
     "Six offline tests on an invented company.",
     "A live run."),
]


def build_card(slug, name, what, tested, gap):
    return f'''
          <li class="ag-card">
            <a class="ag-card__name" href="/projects/{slug}">{build_mark(slug, "ag-tile", 32, themed=True)}<span>{e(name)}</span></a>
            <p>{e(what)}</p>
            <dl>
              <div><dt>Tested</dt><dd>{e(tested)}</dd></div>
              <div><dt>Not yet</dt><dd>{e(gap)}</dd></div>
            </dl>
          </li>'''


SECTIONS = [
    ("layers", "Four layers", STACK + "\n" + paras(
        "The same wrong answer can come from a vague screen, a missing document or a weak model. Each needs a different fix, so I want the test to tell me which one it is.",
        f'The layers come from <a href="{REPORT}" target="_blank" rel="noopener">Full-Stack AI ↗</a>, a December 2026 report by Harvey and Sierra. Most of these builds came first. The report gave me a clearer way to look at them, and the rules below are what I took from both.')),
    ("rules", "Six rules", bullets(
        "<b>Test the whole job.</b> Write down what a person would be handed and what they'd hand back. Then test that, not one prompt.",
        "<b>Check the result, not the claim.</b> An agent saying it's done proves nothing. Code checks that the quote is real and the number matches.",
        "<b>Check the labels before blaming the model.</b> In Spotify Review Triage the model matched me on topic 42% of the time. When I reread the misses, most were my mistakes.",
        "<b>Read the failures.</b> A score says how often it broke. Reading says why.",
        "<b>Fix one layer at a time.</b> Keep the before and after, so I know what helped.",
        "<b>Count cost and time.</b> A good answer that costs too much isn't finished.")),
    ("writeup", "What a write-up covers", table(("Section", "The question it answers"),
        ("The assignment", "What would a person be handed, and what would they hand back?"),
        ("What counts as done", "Which checks all have to pass?"),
        ("The stack", "What is the product, the harness, the model and the evaluation?"),
        ("Environment and data", "What can the agent see and use?"),
        ("Evaluation", "How was it tested, and against whose judgment?"),
        ("What failed, and why", "What patterns show up in the misses?"),
        ("Fixes, by layer", "What changed, and what happened?"),
        ("Cost and time", "What does one run take?"),
        ("Limits and what's next", "What can't this answer yet?")) + "\n" + paras(
        '<a href="/projects/spotify-review-triage">Spotify Review Triage</a> is the first one written this way.')),
    ("builds", "Where each build stands", '        <ul class="ag-list">' + "".join(build_card(*b) for b in BUILDS) + "\n        </ul>"),
]

CSS = """
    .ag-stack { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px; }
    .ag-stack div { display: grid; align-content: start; gap: 4px; padding: 16px 18px; border-radius: 16px; background: var(--fill-2); box-shadow: inset 0 0 0 1px var(--line); }
    .ag-stack span { font-size: 14px; line-height: 1.45; color: var(--ink-2); }
    .ag-stack .ag-stack__eval { grid-column: 1 / -1; background: var(--fill); }
    .prose ul.ag-list { gap: 12px; }
    .prose ul.ag-list > li { padding: 18px 20px; border-radius: 16px; box-shadow: inset 0 0 0 1px var(--line); }
    .prose ul.ag-list > li::before { content: none; }
    .prose .ag-card__name { display: inline-flex; align-items: center; gap: 10px; background: none; color: var(--ink); }
    .prose .ag-card__name:hover span { text-decoration: underline; text-underline-offset: 3px; }
    .ag-tile { display: block; border-radius: 22%; }
    .ag-card p { margin-top: 8px; }
    .ag-card dl { display: grid; gap: 6px; margin: 12px 0 0; padding-top: 12px; border-top: 1px solid var(--line); font-size: 14.5px; }
    .ag-card dl div { display: grid; grid-template-columns: 72px minmax(0, 1fr); gap: 12px; }
    .ag-card dt { color: var(--ink); font-weight: 500; }
    .ag-card dd { margin: 0; color: var(--ink-2); }
    @media (max-width: 600px) { .ag-stack { grid-template-columns: minmax(0, 1fr); } }
"""


def page():
    toc = "\n".join(f'        <a href="#{k}">{label}</a>' for k, label, _ in SECTIONS)
    body = "\n".join(f'        <h2 id="{k}">{label}</h2>\n{b}' for k, label, b in SECTIONS)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{TITLE} · Chae Kim - Portfolio</title>
  <meta name="description" content="{e(DESC)}">
  <meta property="og:title" content="{TITLE} · Chae Kim - Portfolio">
  <meta property="og:description" content="{e(DESC)}">
  <meta property="og:type" content="article">
  <meta property="og:image" content="{page_og(SLUG)}">
  <link rel="canonical" href="{SITE_URL}/projects/{SLUG}">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{CASE_HEAD_ASSETS}
  <style>{CSS}  </style>
</head>
<body class="v v-stamp case sec-builds">
  <a class="skip" href="#main">Skip to content</a>
{CASE_TOP}

  <main id="main">
    <section class="case-hero wrap">
      <a class="case-hero__back" href="/#builds">← All builds</a>
      <p class="eyebrow">method · agents and evals · 2026</p>
      <h1 class="case-hero__title">{e(HEADLINE)}</h1>
      <p class="tldr">An agent is more than its model. It's also the product around it and the code that feeds it, and any of those can be the reason it fails. This is how I build them, how I test them, and what I haven't tested yet.</p>
    </section>

    <section class="wrap case-body">
      <nav class="toc" aria-label="On this page">
{toc}
      </nav>
      <article class="prose">
{body}
      </article>
    </section>
  </main>

{CASE_FOOT}
{CASE_SCRIPTS}
</body>
</html>
'''


if __name__ == "__main__":
    with open(ROOT / "projects" / f"{SLUG}.html", "w", encoding="utf-8", newline="\n") as f:
        f.write(finish(page()))
    print(f"wrote projects/{SLUG}.html")
