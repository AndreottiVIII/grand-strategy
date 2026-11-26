# Review mandate: the best model rereads the cards touched by a weekly cycle (METHOD.md step 4, mandatory)

You review the cards of **{IDS}** in `C:\Users\davide\Desktop\ClaudeTower\grand-strategy` after the weekly update
{WEEK} (today {TODAY}). Economical agents added dated paragraphs, stance notes and rows this week; the owner's rule
is that no card is done until the best model has reread it. You judge and fix; you do not research anew (at most 2
web calls per card, only to settle a doubt about a fact already written, WebSearch `mode: "extended"`).

## Read first
`ONTOLOGY.md` whole (the card, the stance: grades, trends, bonds, the structural rule and the evidence rule "a grade
needs a source using that reading"; the relation and the source). Then `git log --since="{TODAY} 00:00" --stat` and
`git diff <first commit of today>^ -- data/actors/{ID}.yaml data/stances/{ID}.yaml data/relations/{ID}.yaml` for each
card, so you see exactly what was added today against the card as it stood.

## Check, card by card
1. **Additions, not rewrites**: nothing that stood yesterday was deleted or reworded except by an explicit, sourced
   correction; `last_verified` is today only on files that changed.
2. **Every new sentence is sourced and dated**, the source entry has url, title, publisher, date, tier, and the tier
   matches the publisher (1 official, 2 research, 3 quality press, 4 other); a claim written from a search-result
   snippet without a date or url is removed or completed.
3. **Grades and trends**: a new or changed `grade` must rest on a source that uses that reading or on the structural
   position defined in the ONTOLOGY (treaty, war, recognition), with the reason in the note; a `trend` change must
   cite the act that moved it. A grade that is "our reading" without a source goes back to the previous value (or, if
   the stance is new, to the grade the ONTOLOGY's structural rule gives, with the note saying what is missing), or
   the stance is removed if nothing supports it. Watch for stances on split actors (one government hosts, another
   protests): the note must say whose posture the grade describes.
4. **Reading and paradoxes**: the new paragraph is in the card's voice (foreign-office brief, Luttwak's grid: does the
   move turn against its author?), says what changed for the strategy and not only what happened, does not repeat
   the stance notes, and does not contradict the objectives above it; if the event changes an objective or a paradox
   and the agent only appended a sentence, make the structural edit with the same sources.
5. **Rows**: type within the vocabulary (a statement is not an act; an announced deal is not `agreement`; a letter is
   not a row), `since` is the act's date, confidence matches the sources, no duplicate of an inbox row.
6. **Mirrors**: if a stance grade changed, note which counterpart cards hold the other side (the build mirrors
   provisional stances; `python tools/reciprocate.py --write` must run after you: say so in the report, do not run it
   if other agents are still writing).

## Write
Fix in place, keeping each file's YAML style; never a shell heredoc (Edit tool); valid YAML after every edit.
`python tools/build.py` until OK. Then append to `tools/briefs/review/delta-{WEEK}.md` one block per card: what you
checked, what you changed (old -> new), what you left for the owner with the reason. Report in under 200 words.
