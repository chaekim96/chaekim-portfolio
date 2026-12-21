#!/usr/bin/env python3
"""Builds /projects/learnings: what each build taught me, and the rule it became.

Usage:  python3 scripts/build-learnings.py
The lessons mirror lessons.md in my Product Blueprint repo (private, so it can't be read at build time).
When a lesson is added there, add it here too. Keep it real: each lesson names the build it came from
and the check that now enforces it. If nothing enforces it yet, say "Not yet".
"""
import html
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from stamp_shared import SITE_URL, page_og, CASE_HEAD_ASSETS, CASE_TOP, CASE_FOOT, CASE_SCRIPTS, build_mark, finish  # noqa: E402

e = html.escape
TITLE = "Learnings"
HEADLINE = "What each build taught me, and the rule it became."
DESC = "Lessons from my builds, each with the build it came from and the check that now makes sure I don't repeat it."

# Builds a lesson can come from: (name, case page or None). Builds without a public page stay plain text.
SOURCES = {
    "timely": ("Timely", "/projects/timely"),
    "review-labeler": ("Review Labeler", "/projects/review-labeler"),
    "portfolio": ("This portfolio", "/projects/portfolio"),
    "build-marks": ("Build marks", "/projects/build-marks"),
    "fafo": ("FaFo (now Lucent)", "/projects/lucent"),
}


def L(habit, why, sources, enforced):
    return dict(habit=habit, why=why, sources=sources, enforced=enforced)


LESSONS = [
    L("Put AI calls on a server from day one.",
      "Calling a model from the browser is quick to build, and it's the first thing to undo before launch.",
      ["timely"], "Two build gates and the launch-fix playbook check that no key reaches the browser."),
    L("Treat user text as data.",
      "Rules go in the system instruction and the user's text goes in tags. The answer is checked before it's saved.",
      ["timely"], "Every eval set includes prompt-injection cases."),
    L("Check the labels before blaming the model.",
      "A low score can mean the answer key is wrong. I re-read the disagreements before I tune anything.",
      ["review-labeler"], "A written rule in my eval guide."),
    L("Prove a fix with a before and after.",
      "Run the same check on the old code and the new, so the fix is shown, not claimed.",
      ["timely"], "A required step in the launch-fix playbook."),
    L("Rebuild generated files after merging main.",
      "Stale generated pages fail CI even when the source is right.",
      ["portfolio"], "A required step in the ship-to-portfolio playbook, and the site's build check."),
    L("Screenshot a production build.",
      "In development, React runs start-up code twice, which saved an empty list over my sample notes.",
      ["timely"], "A required step in the ship-to-portfolio playbook."),
    L("Test on the runtime you deploy to.",
      "A dev server hides differences in bundling, environment variables and function routing.",
      ["timely"], "A required step in the launch-fix playbook."),
    L("One name everywhere.",
      "The title, description, share card, web address and README should all use the same name.",
      ["timely", "fafo"], "A copy review before launch."),
    L("Make a written rule checkable.",
      "A brand rule nobody measures drifts. Three marks slipped off the gradient recipe before a checker existed.",
      ["build-marks"], "A color checker runs on every build of this site."),
]


def source_chip(slug):
    name, href = SOURCES[slug]
    tile = build_mark(slug, "ln-tile", 20, themed=True)
    inner = f"{tile}<span>{e(name)}</span>"
    return f'<a class="ln-src" href="{href}">{inner}</a>' if href else f'<span class="ln-src">{inner}</span>'


def card(i, l):
    chips = "".join(source_chip(s) for s in l["sources"])
    return f'''
        <li class="ln-card">
          <span class="ln-no" aria-hidden="true">{i:02d}</span>
          <div class="ln-body">
            <h2>{e(l["habit"])}</h2>
            <p>{e(l["why"])}</p>
            <dl class="ln-meta">
              <div><dt>From</dt><dd>{chips}</dd></div>
              <div><dt>Now enforced by</dt><dd>{e(l["enforced"])}</dd></div>
            </dl>
          </div>
        </li>'''


CSS = """
    .ln-wrap { padding-top: 12px; padding-bottom: 72px; }
    .ln-wrap .ln-list { max-width: 780px; }
    .ln-list { list-style: none; padding: 0; margin: 0; display: grid; gap: 14px; }
    .ln-card { display: grid; grid-template-columns: 48px 1fr; gap: 16px; border: 1px solid var(--line); border-radius: 16px; padding: 20px; background: var(--paper, transparent); }
    .ln-no { font: 500 13px/1.9 'JetBrains Mono', ui-monospace, monospace; color: var(--ink-2); }
    .ln-body { min-width: 0; }
    .ln-body h2 { font: 600 20px/1.3 Poppins, sans-serif; margin: 0 0 6px; }
    .ln-body > p { margin: 0; color: var(--ink-2); }
    .ln-meta { display: grid; gap: 8px; margin: 14px 0 0; padding-top: 12px; border-top: 1px solid var(--line); }
    .ln-meta div { display: grid; grid-template-columns: 140px 1fr; gap: 12px; align-items: baseline; }
    .ln-meta dt { font: 500 12px/1.6 'JetBrains Mono', ui-monospace, monospace; color: var(--ink-2); }
    .ln-meta dd { margin: 0; font-size: 14.5px; display: flex; flex-wrap: wrap; gap: 8px; }
    .ln-src { display: inline-flex; align-items: center; gap: 7px; font-size: 14px; font-weight: 500; color: inherit; text-decoration: none; background-image: none; border: 1px solid var(--line); border-radius: 999px; padding: 4px 11px 4px 5px; }
    .ln-src:not(:has(img)) { padding-left: 11px; }
    a.ln-src:hover, a.ln-src:focus-visible { border-color: var(--accent); }
    .ln-tile { display: block; border-radius: 22%; }
    @media (max-width: 600px) {
      .ln-card { grid-template-columns: 1fr; gap: 4px; padding: 16px; }
      .ln-meta div { grid-template-columns: 1fr; gap: 4px; }
    }
"""


def page():
    cards = "".join(card(i, l) for i, l in enumerate(LESSONS, 1))
    builds = len({s for l in LESSONS for s in l["sources"]})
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
  <meta property="og:image" content="{page_og('learnings')}">
  <link rel="canonical" href="{SITE_URL}/projects/learnings">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{CASE_HEAD_ASSETS}
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500&display=swap">
  <style>{CSS}  </style>
</head>
<body class="v v-stamp case sec-builds">
  <a class="skip" href="#main">Skip to content</a>
{CASE_TOP}

  <main id="main">
    <section class="case-hero wrap">
      <a class="case-hero__back" href="/projects/product-blueprint">← Product Blueprint</a>
      <p class="eyebrow">learnings · every build · 2026</p>
      <h1 class="case-hero__title">{e(HEADLINE)}</h1>
      <p class="tldr">Every build teaches me something, usually the hard way. I write each lesson down with where it came from, then change a check so the next build can't skip it. A lesson nobody enforces is just a memory.</p>
      <p class="meta-line"><b>Lessons</b> {len(LESSONS)} · <b>From</b> {builds} builds · <b>Kept in</b> <a href="/projects/product-blueprint">Product Blueprint</a></p>
    </section>

    <section class="wrap ln-wrap">
      <ol class="ln-list">{cards}
      </ol>
    </section>
  </main>

{CASE_FOOT}
{CASE_SCRIPTS}
</body>
</html>
'''


if __name__ == "__main__":
    out = ROOT / "projects" / "learnings.html"
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(finish(page()))
    print(f"wrote projects/learnings.html ({len(LESSONS)} lessons)")
