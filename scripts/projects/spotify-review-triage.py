from casekit import artifact_grid, bullets, cover, links, paras, stat_grid, table

PROJECT = dict(slug="spotify-review-triage", title="Spotify Review Triage",
  kicker="ai/ml coursework · final project · 2026",
  heading="Turning a flood of app reviews into one clear product priority.",
  desc="A multi-agent LLM pipeline that labels Spotify app reviews, checks its own work, and recommends where next quarter's product effort should go.",
  tldr="660,622 Spotify reviews in, one recommendation out. A small model labels a declared 100,000-review sample under a $10 cap, a different model checks a blind sample, and a public dashboard traces the ranking down to single reviews. The answer: usability.",
  role="Builder", team="Solo, built with Claude Code", timeline="October 2026",
  cover=cover("/assets/img/spotify-review-triage/spotify-review-triage.jpg", "The live dashboard: 660,622 reviews in file, 100,000 in scope, $4.36 measured spend, and the recommendation: usability", 1600, 1000),
  sections=[
    ("assignment", "The assignment", paras(
      "Nobody can read 660,000 reviews, but someone still has to decide what to fix. The question I gave the pipeline is the one a product lead would give an analyst: should next quarter's effort go to access, usability, playback, or billing and support?",
      "Finished work is a ranked answer, a memo that weighs all four options, and a way to trace any number back to a real review.",
      'This page follows the nine sections I use in <a href="/projects/how-i-build-agents">How I build and evaluate agents</a>.')),
    ("success", "What counts as done", bullets(
      "Every one of the 660,622 input reviews is accounted for, with none missing or duplicated.",
      "The sample is declared, and API spend stays under $10.",
      "Every label uses an allowed value, and its evidence quote is the review's exact words.",
      "Every number in the memo matches a saved calculation and cites its source. Code rejects the memo if one doesn't.",
      "The ranking can be recomputed from saved files and comes out identical.")),
    ("stack", "The stack", table(("Layer", "What it is here"),
      ("Product", "A memo with a recommendation, and a public dashboard that goes from the ranking down to a single review."),
      ("Harness", "Six stages with saved handoffs: prepare, label, verify, group, rank, write. Around them, a cache so each distinct text is labeled once, a spend limit checked before every call, retries, and a way to stop and resume."),
      ("Models", "GPT-6 Luna labels reviews and names issues. Claude Haiku 4.5 checks a sample. Claude Sonnet 5.5 takes the longest reviews and writes the memo."),
      ("Evaluation", "A blind second model, planted errors, prompt-injection reviews, and 50 labels I made by hand.")) + "\n" + paras(
      "Models only read and write language. Code does all the counting, ranking and arithmetic.")),
    ("data", "Environment and data", paras(
      "The input is one file of Google Play reviews from May 2022 to November 2023, checked against the course's own checksum. The pipeline labels a declared sample of 100,000 nonempty reviews, which is 78,220 distinct texts.",
      "The model that writes the memo never sees the raw file. It gets the totals, the top 12 issues and 12 quotes.")),
    ("evaluation", "Evaluation", stat_grid(("84.4%", "topic agreement with a blind second model, 781 reviews"), ("42%", "topic agreement with my 50 hand labels"), ("20 / 20", "planted wrong labels caught"), ("5 / 5", "prompt injections resisted")) + "\n" + paras(
      "On intent, the second model agreed 91.0% of the time and my labels 80%. On severity within one point, it was 98.9% and 94%. The ranking recomputed identically, and the live dashboard matched the saved files.")),
    ("failures", "What failed, and why", bullets(
      "<b>The 42% was mostly me.</b> I later reread all 29 topic disagreements. By my reading, the model had followed the label guide on about 25 of them and my hand labels hadn't. Thirteen were general reviews like \"Excellent\" that I filed under usability and the guide files under other.",
      "<b>Cautious at the top.</b> The three reviews I scored as severity 5 got a 2, a 3 and a 4 from the model.",
      "<b>Slogans read as complaints.</b> Of the nine reviews I marked unclear, the model caught four.",
      "<b>Quotes that were almost right.</b> 64 reviews in the sample were set aside, 60 of them because the model's quote wasn't an exact match for the review.") + "\n" + paras(
      'That first finding became its own project, <a href="/projects/review-labeler">Review Labeler</a>: a clearer guide and a fresh set of labels before judging any model.')),
    ("fixes", "Fixes, by layer", table(("Layer", "What I changed", "What happened"),
      ("Model", "Compared four setups on 94 reviews, with the selection rule written down first.", "Picked the one with the best topic agreement, at about a thirtieth of Sonnet's cost."),
      ("Harness", "Asked for short word stems when grouping complaints, and matched only at the start of a word. Before that, \"ads\" matched \"downloads\".", "Complaints stuck in catch-all issues fell from about 56% to 45.1%."),
      ("Harness", "Put rate-limited requests back in the queue, separate from bad labels, and shared one rate limiter.", "The resumed run had no transport failures."),
      ("Harness", "Made the memo's evidence identical from run to run, so saved results could be reused.", "Repeating the 100-review pilot made no model calls and cost $0.00.")) + "\n" + links(("Decision log", "https://github.com/chaekim96/spotify-review-triage/blob/main/DECISIONS.md"), ("Human evaluation", "https://github.com/chaekim96/spotify-review-triage/blob/main/evals/golden/golden_eval.md"), ("Resume demonstration", "https://github.com/chaekim96/spotify-review-triage/releases/tag/resume-demo-2026-10-20"))),
    ("cost", "Cost and time", stat_grid(("$4.36", "API spend for the 100,000-review sample"), ("~$0.04", "per 1,000 reviews"), ("21,780", "reviews labeled from the cache, at no cost"), ("3.2 h", "of run time")) + "\n" + paras(
      "Labeling took $3.84 of the spend, checking $0.43, the memo $0.07 and grouping $0.02. The time was mostly waiting: my account allowed 10 requests a minute.")),
    ("limits", "Limits and what's next", paras(
      "The answer is usability, at 35.5% of complaint severity in the sample, ahead of billing and support at 19.1%. These limits come with it:") + "\n" + bullets(
      "<b>Coverage:</b> 99,936 of 660,609 nonempty reviews are labeled, about 15%. A full run would cost an estimated $25 to $48.",
      "<b>Human labels:</b> only 50, and many of them broke the guide. The answer leans on the model and its checker.",
      "<b>Who writes reviews:</b> people who choose to. Saying \"I'm cancelling\" isn't the same as cancelling.",
      "<b>Next:</b> relabel the 50 with the new guide, accept quotes that differ only in case or spacing, then label every review.") + "\n" + paras(
      "If I did it again, I'd label more reviews by hand early, and check my own labels against the guide before comparing any model to them.")),
  ],
  artifacts=links(("Open the dashboard", "https://spotify-review-triage.vercel.app"), ("Source and evidence on GitHub", "https://github.com/chaekim96/spotify-review-triage")) + "\n" + artifact_grid(("/assets/img/spotify-review-triage/spotify-alternatives.jpg", "The memo weighs every alternative: billing and support, playback, and access, each with its evidence and review links.")),
  live=("Spotify Review Triage", "https://spotify-review-triage.vercel.app", ""),
  card=r"""
          <div class="stage" style="--g: var(--g-mobility)"><div class="art"><div class="browser"><div class="browser__bar"><i></i><i></i><i></i><span>spotify-review-triage</span></div><img src="/assets/img/spotify-review-triage/spotify-review-triage-card.jpg" alt="The Spotify Review Triage dashboard: 660,622 reviews, $4.36 spend, and the recommendation" width="960" height="600" loading="lazy"></div></div><span class="pill">Spotify Review Triage <em>2026</em></span></div>
          <h3 class="w-title">Turning a flood of app reviews into one clear product priority.</h3>
          <p class="meta">A multi-agent LLM pipeline over 660,622 reviews, with an independent checker and a live dashboard.</p>
""",
)
