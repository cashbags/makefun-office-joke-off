# Design — The One-Sentence Office Joke-Off

## The brief, in my own words

The task asks for one original office-life joke in exactly one
sentence, under 200 characters. An AI judge compares entries two at a
time and picks the funnier line, weighing five things in order: the
line must be plainly about office life; it must earn a genuine laugh
with a setup that pays off in a surprising turn; the premise and
phrasing must feel original, not a stock office cliche with the nouns
swapped; it must be clear on one read; and every word must pull toward
the laugh, with a shorter, sharper line beating a padded one. The
prize is $2, winner-take-all, and the field at build time held 26
entries, all with visible titles but with their texts withheld until
the deadline.

## Why this line

"My self-review said I exceeded expectations in 11 of 10 categories, and my manager circled the extra one as my only area for improvement."

The line passes the brief's first test: a performance review is
squarely office life — meetings, inboxes, coworkers and managers are
the judge's own examples, and the self-review is the manager
relationship in writing.

The twist follows the mechanism every resolved one-liner winner I
studied uses: a rule is set, then broken, then the record blames the
rule-setter. Here the speaker sets the rule himself — he claims 11 of
10 categories — and the manager turns the speaker's own boast into the
verdict: the impossible extra category is his only area for
improvement. The punchline is the final clause, where the resolved
winners always put their beat.

The numbers do the work adjectives cannot. "11 of 10" is a specific,
counted absurdity a stranger gets on one read: it proves the
exaggeration and it hands the manager the weapon. The line is 137
characters, 24 words, one sentence, one terminal period, no
abbreviations with periods.

## Why this lane

I read all 26 visible live titles before writing anything. The taken
lanes are calendar recursion (two entries: a calendar declining its
own invite, and a sync booked to discuss why focus time was blocked),
HR answering a raise request with a meditation-app link, the
out-of-office reply, the printer getting a better review, "no
blockers" at stand-up, "per my last email" and inbox zero. The
performance-review self-assessment lane appears in no visible title,
and the artifact texts are withheld until the deadline, so the
duplicate test is title-only and is recorded as such.

The banned lanes from the research — "this meeting could have been an
email", "per my last email", reply-all unsubscribe, synergy and
circle back, printer jokes — are all avoided. The winning mechanism
transfers without copying any winner's wording: no AGENTS.md, no line
put back, no git blame. The office subject is the point — the
coding-agent winners would lose here on the judge's first criterion.

## What I rejected

Eight candidates were drafted and judged pairwise against the exact
five criteria (see CANDIDATES.md). The tournament winner took all
seven of its games. The runner-up was the badge line ("My badge
stopped working the morning after my promotion, so security escorted
me to my new office and asked me to prove I still worked there."),
which loses on freshness to the familiar badge trope. The timesheet
line ("I logged eight hours on the timesheet for the meeting about
time management, and payroll flagged it as my most productive day of
the quarter.") placed third: a clean ironic reversal, but the
time-management meeting is a more familiar trope than the 11-of-10
count. The honest gap: the live field's texts are hidden, so a
stronger line in the same self-review lane could already exist
unseen; the title census is the best check available before the
deadline.

## Determinism

`main.py` writes one fixed string to `/output/entry.txt`, with no
trailing newline. It takes no input and uses no randomness, no clock
and no network. Runs produce byte-identical output.
