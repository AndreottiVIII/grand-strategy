# Ontology (draft 2, 2026-10-12)

What the data is made of. Change this only with a JOURNAL entry. `?` marks the points
still open; everything else was agreed with Davide on 2026-10-12. Draft 2 adds what
the Serbia pilot taught (see "Lessons from the pilot" at the end).

## Design constraints

1. Adding an actor = adding files. No site change, no schema change.
2. Every row has a source, a date and a confidence grade. A row without a source does not exist.
3. Data is descriptive; interpretation lives in the grand-strategy card.
4. Relations are **directed**: what Serbia holds toward Kosovo is a different row from
   what Kosovo holds toward Serbia. The graph can still draw them as one edge.

## Actor

One file: `data/actors/<id>.yaml`.

```yaml
id: SRB                     # ISO 3166-1 alpha-3 for states (XKX Kosovo); org-nato, nsa-houthis, inst-gazprom, sub-rs for the rest
name: Serbia
type: state                 # state | org | armed-non-state | state-instrument | sub-state
seat: Belgrade
coords: [20.46, 44.82]      # seat as [lon, lat]; where the map draws arrows from and to
iso2: rs                    # flag via flagcdn.com; non-states use `flag: flags/<file>.svg` in docs/flags instead
wikipedia: https://en.wikipedia.org/wiki/Serbia   # every actor links to English Wikipedia
regions: [western-balkans]  # an actor can be in several (Turkey: balkans, middle-east, caucasus)
card: full                  # full = has a grand-strategy card; stub = exists only as a node others relate to
tier: protagonist           # protagonist | secondary | minor - how deep the card goes (METHOD.md)
last_verified: 2026-10-12   # full cards only
recognition:                # only where it matters (Kosovo, Taiwan, Palestine, SADR...)
  note: ...
  source: ...

grand_strategy:             # the Luttwak card; each bullet carries a source
  objectives:               # ranked, what the actor wants
    - text: Prevent Kosovo's consolidation as a recognised state
      rank: 1
      sources: [...]
  means:                    # DIME: diplomatic, informational, military, economic
    - ...
  constraints:              # what it cannot do, and why
    - ...
  paradoxes:                # Luttwak: where the actor's own moves work against it
    - text: Blocking Kosovo keeps Serbia dependent on Russia, which weakens the EU path it also wants
      sources: [...]
  reading: |                # short interpretive note, the only free prose in the data
    ...
```

## Stance (the per-actor map)

How actor A grades every other actor and territory, as A sees it. One file:
`data/stances/<id>.yaml`. This feeds the "world as Belgrade sees it" map.

```yaml
actor: SRB
stances:
  - toward: XKX
    grade: claimed_territory
    trend: stable             # warming | stable | cooling - the direction, since two "partners" can be moving opposite ways
    bond: grievance           # kin | affinity | none | grievance - the structure under the posture (see below)
    since: 2008-02-17
    last_verified: 2026-10-12
    confidence: A
    sources: [...]
  - toward: RUS
    grade: ally
    ...
  - toward: org-eu
    grade: reluctant_partner
    ...
```

Grades (nine, agreed):

| grade | meaning |
|---|---|
| `own_territory` | controlled and claimed |
| `claimed_territory` | claimed, not controlled |
| `ally` | treaty or stable de facto alignment |
| `reluctant_ally` | aligned by necessity, with visible friction |
| `partner` | transactional cooperation, no alignment |
| `reluctant_partner` | cooperates out of necessity while resisting alignment (Serbia toward the EU) |
| `neutral` | no significant posture |
| `rival` | competing interests, friction, even arms races - but no will to destroy (Serbia toward Croatia, the US toward China) |
| `adversary` | mortal enemy: the other side's existence or regime is the problem (Iran and Israel, Ukraine toward Russia, Armenia and Azerbaijan until 2023). Rare by design |

Actors not listed default to `neutral` on the map, drawn in grey.

**Alignment without a treaty** (added 2026-10-16, the China-Russia question). A `partner` stance may
carry `alignment: de_facto` when the two move together without any defence clause: a joint statement
of alignment, joint exercises, arms or sanctuary, coordination at the UN. The grade stays `partner`
(no commitment to the other's defence) and the bond stays what it is; the field records the bloc
of fact. Hand-written only, with a source naming the alignment, confidence A or B, reviewed like a
grade; the build adds `alignment: treaty` by itself where a defence treaty or alliance membership
binds the pair. A de facto alignment counts as an allied leg in Seams, Clients and Gatherings and
shows on the map as a dashed band inside the border. First pairs: China-Russia, Russia-Iran,
Japan-Taiwan, India-Japan, Qatar-Hamas (Turkey-Azerbaijan is already ally by the Shusha treaty).

Hostility has two grades and the gap between them is deliberate: `rival` covers almost all
bad relationships; `adversary` is reserved for enemies in the mortal sense, where a
declared aim is the other's defeat or disappearance. Serbia in 2026 has rivals and no
adversary; Israel and Iran are the reference case (Davide, 2026-10-12).

**A grade is never our own judgement.** Every stance must cite at least one source
that uses that reading (an analysis calling the relationship "reluctant", a treaty for
"ally", a government statement for "adversary"). If no source says it, the stance is
not recorded and the gap goes in JOURNAL.md. This is slower; it was chosen knowingly.

**Provisional reciprocals as readings** (Davide, 2026-10-16, after the world run). Where a card grades X
partner, neutral, ally or reluctant ally and X's card has written nothing back, the provisional
reciprocal the build adds (mapped grade as in the table below, confidence C, flagged) is the atlas's
reading until a card contradicts it: the mirror of a partner is a partner. A hostile one-sided reading
(rival or adversary) is mirrored too, but it is answered by hand all the same, because there the silence
carries information; `tools/onesided.py` lists them and `tools/recip_briefs.py` writes the brief for the
silent side.

**But the grade follows the structural position, not the rhetoric.** A government
calling a neighbour "a reliable partner" is a tier-1 source for the statement, not for
the grade. If B is the kin or treaty ally of someone A treats as claimed territory or
adversary, A's grade of B cannot be better than `rival` unless a source explains why
(the Serbia-Albania mistake of draft 2: Tirana is Pristina's motherland and signed the
2025 defence pact Belgrade calls its "greatest threat", yet Open Balkan rhetoric had
it graded "partner"). The build script warns on "partner of an adversary's ally" and on
asymmetric pairs (A: partner, B: adversary); each warning needs an answer in the note.

**Bond: the structure under the posture.** Two actors can both be "partner" today and
mean opposite things. `bond` records the standing tie, which changes over decades:

| bond | meaning | Serbia examples |
|---|---|---|
| `kin` | shared identity - faith, language, history | Russia, Montenegro, Republika Srpska |
| `affinity` | sympathy without kinship | Hungary, China |
| `none` | pure interest, nothing underneath | UAE, Azerbaijan |
| `grievance` | an open historical wound | United States and NATO (1999), Croatia, Kosovo |
| `unknown` | not assessed; allowed only on dataset-derived stances | treaty allies generated from alliance memberships |

**Reciprocal stances (Davide, 2026-10-12).** If A's hand-written stance grades B and B
holds no stance toward A, the build adds a provisional B → A. The grade is not copied: it
goes through a fixed mapping (`RECIP` in `tools/build.py`, structural since 2026-10-16):

| A's grade toward B | B's provisional grade toward A |
|---|---|
| `ally` | `partner`, unless the dataset floor already makes B an `ally` of A (co-membership of NATO, CSTO or the EU), then `ally` |
| `reluctant_ally` | `partner`, or `ally` on the same floor |
| `partner` | `partner` |
| `reluctant_partner` | `partner` (reluctance is felt by the side that wrote it) |
| `neutral` | `neutral` |
| `rival` | `rival` |
| `adversary` | `adversary` |
| `claimed_territory` | `rival` |
| `own_territory` | not mirrored |

The mirror carries A's sources, `since` and `last_verified`; the trend is `stable` and the bond
`unknown` (neither is ever copied); the confidence is always `C` (not "one lower"); it is flagged
`dataset: reciprocal`, and the build warns so that B's own side gets written in the reverse pass.
A signed defence treaty that is not an alliance membership does not lift the mirror above `partner`:
it takes a hand-written stance on B's side (the Cameroon-Central African Republic pact is the case).
A hand stance always replaces it.

**Dataset-derived stances.** The build generates `ally` stances between co-members of a
defence alliance (NATO Art. 5, CSTO Art. 4, EU Art. 42(7)), confidence A, bond
`unknown`, flagged `dataset`. They are the floor, not the reading: a hand-written
stance for the same pair always replaces them. No other grade is ever derived.

Posture and bond are independent: Russia is partner + kin (cooling), the United
States partner + grievance (warming), Montenegro rival + kin. On the map the posture
is the colour and the bond a screen over it (dots for kin, crosses for grievance).

## Relation

Directed rows, one file per source actor: `data/relations/<from>.yaml`.

```yaml
from: SRB
relations:
  - to: XKX
    layer: objective          # objective | alignment | dependency | action
    type: territorial_claim   # vocabulary per layer, see below
    summary: Serbia does not recognise Kosovo and treats it as its province under UNSCR 1244
    since: 2008-02-17
    until: null
    last_verified: 2026-10-12
    confidence: A
    sources:
      - url: ...
        title: ...              # English; for a source in another language this is the translation
        title_original: ...     # optional, the title as published
        lang: sr                # optional, ISO 639-1, when not English
        publisher: ...
        date: ...
        tier: 1
        dataset: unga-votes     # optional: rows imported by tools/datasets/ name their script here
```

Type vocabulary (?: to grow with the pilot, but never freely):

- `objective`: territorial_claim, recognition_sought, recognition_denied, regime_goal, influence_goal, membership_goal
- `alignment`: treaty, membership, candidate, security_guarantee, recognition, non_recognition
- `dependency`: energy_import, energy_export, trade_share, debt, arms_supply, remittances, investment, military_presence
- `action`: un_vote, sanction, visit, exercise, expulsion, agreement, incident

Rows under `dependency` carry a `value` and `unit` (e.g. `value: 0.62, unit: share_of_gas_imports`).

## Disputes are not objects

Decided: no dispute files. The focus is grand strategies; disputes exist *because of*
them, so the status of Kosovo is fully described by the objectives and stances of the
actors involved. The site may offer a view that gathers all rows mentioning an actor or
territory, but that is presentation, not data.

## Evidence

Confidence:

- **A**: official document (treaty, law, UN record, statistical office) or two independent tier-1/2 sources agreeing
- **B**: one tier-1 or tier-2 source
- **C**: tier-3 reporting, or an inference by us; shown with a visible mark on the site

Source tiers (agreed; names grow as the pilot meets them):

1. Official and statistical: governments, treaties, UN, EU, IMF, World Bank, Eurostat, SIPRI, UN Comtrade
2. Established research: IISS, International Crisis Group, ECFR, CFR, Chatham House, Carnegie, RUSI, ISPI
3. Quality press: Reuters, AP, FT, Economist, BIRN (Balkans), Al-Monitor (Middle East)
4. Everything else: usable only as a pointer, needs corroboration before it supports a row

Staleness: a row whose `last_verified` is older than 12 months is flagged on the site.

## Build

`data/` is the truth. `tools/build.py` compiles it into `docs/data.json` and validates:
ids exist, every row has a source, grades and types are in the vocabulary, dates parse,
dependency rows carry a value and a unit. The site never reads YAML directly.

## Lessons from the pilot (Serbia, 2026-10-12)

1. **Sub-state entities are actors.** Republika Srpska is neither a state nor an
   organisation but it signs agreements and receives patronage. Type `sub-state`,
   id prefix `sub-`, with a `parent` field.
2. **Stances carry a `trend`.** Russia and the United States were both "partner" for
   Serbia in 2026 and moving in opposite directions. Without the trend the map lies.
3. **Figures conflict.** Russian gas was "about 75%" (Energy Community) or "around 90%"
   (press) of Serbian consumption. Rule: the most recent figure with an official basis
   wins and the discrepancy is written in the row's `note`.
4. **Contested counts are two claims, not a number.** Kosovo's recognitions are 84 for
   Belgrade and about 120 for Pristina. A row may carry a `claims` list (`by`, `text`,
   `source`) instead of pretending to know.
5. **State media are tier 1 for what the government says, tier 4 for facts.** Tanjug,
   Xinhua and the like are cited as "(state agency, official statement)" and only for
   the statement itself.
6. **Non-events are signals, not rows.** Vučić skipping the 2026 Moscow parade matters,
   but there is no row type for an absence. It goes in the card's `reading`.
7. **Stubs.** An actor can exist as a stub (id, name, type, seat, coords, regions) so
   that others can relate to it before it has a card. The site shows stubs greyed.

## Dataset layers (2026-10-12)

Some evidence covers every actor at once and enters without an agent:

| dataset | script | produces |
|---|---|---|
| Wikidata states | `tools/datasets/wikidata.py` | one stub per sovereign state (flag code, seat, coords, Wikipedia) |
| Wikidata memberships | same | `membership` rows toward 22 organisations, citing the official member list |
| UNGA recorded votes | `tools/datasets/unga_page.js` run in the browser pane | `un_vote` rows for the landmark resolutions in `unga-landmarks.yaml`; a 193x193 voting-affinity matrix |
| Wikipedia recognition | `tools/datasets/recognition.py` | `recognition` / `non_recognition` rows toward Kosovo, Palestine, Taiwan, with the citation under each Wikipedia row as the source |
| derived allies | `tools/build.py` | `ally` stances between alliance co-members |

Rule for Wikipedia: it is the index, never the source of record. A fact is taken with
the citation under it; where Wikipedia is the only source the row says so (tier 4).

## Lessons from the first review (Davide, 2026-10-12, same day)

8. **One axis is not enough.** "Partner" hid that Russia and the United States are
   opposite cases. Hence `bond`.
9. **Rhetoric is not structure.** Hence the Albania rule above and the build warnings.
10. **The graph drawn in a void says nothing.** Relations are drawn on the map as
    arrows between seats, by layer, with toggles. A circular board may come later at scale.
11. **The map must have a character**: a 1970s situation map, paper and ink, screens
    and hatching, condensed capitals. Not a dashboard.

## Seams (added 2026-10-13)

A **seam** is an actor pulled two ways: Y is an ally (or reluctant ally) of both A and X while A
and X are rivals or adversaries of each other. The word is Luttwak's: relational manoeuvre aims
at the seams between an opponent and its allies. Seams are never written by hand; `tools/build.py`
computes them and the site shows them (Seams page; a dashed outline on the map, when switched on).

Rule, decided with Davide: **every leg must be a written reading** - a hand-written stance of
confidence A or B, from either side of the leg. The treaty floor alone (NATO, EU, CSTO
co-membership from the dataset) never makes a seam, or every state in both NATO and the EU would
be "pulled" between Cyprus (EU) and Turkey (NATO); provisional reciprocals (`reciprocal_of`) never count either. The
list therefore grows only as cards are written on both sides of a rivalry.

**Hedging and buffers** (buffers added 2026-10-16, Davide: "tracciamo anche chi e' partner di due
rivali"; split 2026-10-18, Davide: an allied leg on one side is graver than a buffer). Two lighter
tiers under the seams, same hostile leg (A rival or adversary of X) and same evidence rules:
- **hedging** (the hedger): Y is allied with one of the two (ally, reluctant ally or de facto) and a
  partner (or reluctant partner) of the other. It has chosen a side and keeps the door open,
  insurance against both outcomes. Australia between the United States and China. The word is the
  literature's (Goh, Kuik), not Luttwak's, who describes the Australian case in the China book
  without naming it. Two cautions, Davide 2026-10-18: the atlas sees the position, not the
  intention; and hedging in the literature often means no full alignment, while here one side has
  been chosen (hedging within an alliance).
- **buffer**: Y is a partner (or reluctant partner) of both and the ally of neither. Luttwak's Roman
  grand strategy (the client-state system of the hegemonic empire) kept such states between the
  empire and its enemies on purpose.
A triple already counted as a seam is neither; organisations never hedge or buffer. Computed by
`tools/build.py` (`hedges`, `buffers`), shown under the seams.

## Clients (added 2026-10-13)

Luttwak's client system (the hegemonic early Roman empire: client kings more loyal to Rome than
Rome was committed to them). For every pair read from both sides (hand-written stances of
confidence A or B, no dataset, no reciprocals) the **lean** is the gap in steps between A's grade
of X and X's grade of A on the scale ally 4, reluctant ally 3, partner 2, reluctant partner 1,
neutral 0, rival -1, adversary -2. Pairs count only when at least one side is an alliance. The
higher-grading side is the client, the other the patron; a client bound by kin or affinity is
loyal, one bound by nothing or by a grievance is bought. Two guards added on 2026-10-16 after the
United States appeared as a client of the United Kingdom (ally against reluctant ally): a pair in
which both sides read an alliance and differ only in warmth is a **tepid alliance**, listed apart
(`tepid`), not a client system; and the patron must carry at least half the weight of the client,
weight being for now the number of cards that read each actor (a proper weight, GDP or forces,
is in BACKLOG). Computed by `tools/build.py` (`clients`), shown on the Clients page and as the
lean column of the ledger.

## Weight and borders (datasets, added 2026-10-16)

Davide: "fallo, prendendo da un database importante ma non duemila ricerche separate". Two
dataset passes, one call each, no agents:
- **Weight** (`tools/datasets/worldbank.py`, `data/datasets/worldbank/weight.json`): GDP, military
  spending (SIPRI's series as the World Bank republishes it) and population for every economy,
  latest year available, as shares of the world total; `weight` = half GDP share + half military
  share. The EU is the Bank's EUU aggregate; Taiwan is not in the Bank's tables and stays blank.
  Used by gatherings (the weight of the crowd against the weight of the target), flanks (the
  heaviest open ones), encirclement and levers. Never a judgement: a measure of mass.
- **Borders** (`tools/datasets/borders.py`, `data/datasets/wikidata/borders.json`): Wikidata P47
  "shares border with", land and sea, symmetrised, only between states the atlas knows.

## News heat (dataset, added 2026-10-22)

Davide: "vedere senza spendere quali paesi hanno generato tante notizie, e indicare le aree calde".
`tools/datasets/gdelt.py` downloads the GDELT 1.0 daily event export (every event its monitors code
from the world's news, with the two actors' country codes, a conflict class and the article count)
for the last seven days and four weeks of baseline, and writes `data/datasets/gdelt/heat.json`:
per actor the week's events and articles, the baseline (mean events per week over the four weeks
before), **ratio** = week over baseline (smoothed), the conflict events and their ratio to the
baseline, the conflict share, the mean Goldstein score. Two ranks: **surging** (ratio, among actors
with at least 150 events) and **burning** (conflict share times conflict ratio, same floor, share at
least 30%). Never a judgement: attention of English-language and major-language media, not truth;
the francophone Sahel and the Pacific read quiet for lack of coverage. Shown on the **Watch** page (Davide, 2026-10-22: a menu entry, not a block in the header; the
name from Luttwak's second Byzantine rule, "monitor his movements continuously", and the Bureau of
Barbarians named in the text) with the surging, the burning and the loud, and as the `#/heat` lens
on the home map (fill by ratio, four bins from 1.25x). Raw
zips cached in `data/datasets/gdelt/raw/`, ignored by git. Its use in the update cycle: the scan
starts from the hot countries instead of searching blind.

## Encirclement (added 2026-10-16)

Luttwak on China: the neighbours are the first the logic of strategy summons. For every full card
with borders: the neighbours that read it hostile or that it reads hostile (hand-written, A or B),
the friendly ones (ally, reluctant ally, partner on either side, or a treaty), the unread ones.
Share = hostile over all neighbours; the hostile and friendly weights are summed. Computed by
`tools/build.py` (`siege`), shown under the gatherings.

## Levers (added 2026-10-16, first cut)

Luttwak, *From Geopolitics to Geo-Economics* (The National Interest, 1990): the logic of conflict
in the grammar of commerce. Every dependency row that carries a value between two actors of which at
least one grades the other rival or adversary (hand-written, A or B). The row is written from the
card's side and describes the link, so it does not say who holds the handle: the summary does, and
the same lever can appear from both cards. Organisations count (the dependency is material).
Computed by `tools/build.py` (`levers`, `lever_index`), Levers page. Davide: "proviamo con una
piccola parte e se funziona espandi"; next cuts would be a `holder` field on dependency rows and
the levers between partners.

## Flanks (added 2026-10-16)

The enemies of my enemies, Luttwak's Byzantine rule (find the enemy behind the enemy and pay him).
For every actor A and every X that A grades rival or adversary (hand-written, A or B), every Z
that grades X hostile too (states and non-state actors; organisations never). Z is **recruited** if
A or Z reads the other ally, reluctant ally or partner, or a treaty or de facto alignment binds
them; **false** if either reads the other hostile; **open** otherwise. The index per actor counts
open, recruited and false flanks and the enemies that have no enemies at all (the actor stands
alone). Each flank carries the weight of both actors; the page shows the thirty heaviest open ones
(ranked by the product of the two weights, so a flank counts when both sides matter), the index,
and folds the rest (Davide, 2026-10-16: the full tables were unreadable). Computed by
`tools/build.py` (`flanks`, `flank_index`), shown on the Flanks page.

## Faults (added 2026-10-13)

Luttwak's levels: the bond is the deep level, the posture the surface; a relationship whose two
levels contradict each other rests on a fault. **Feud** = bond kin with posture rival or adversary, or with a claim on the other's territory (`claimed_territory` + kin: the claim denies the kin state's existence; China-Taiwan is the type case, added 2026-10-16).
**Byzantine alliance** = bond grievance with posture ally or reluctant ally. **Strained** = bond kin
with a reluctant posture: a warning, not a fault, shown only in the ledger. A fault written by both
sides is mutual and weighs double. Trend read against the kind: a warming feud is healing, a
cooling Byzantine alliance is tearing. Hand-written A/B stances only. Computed by `tools/build.py`
(`faults`), shown on the Faults page, in the ledger's fault column and, on the map, as a bond band
that contradicts the colour of its outline.

## Gatherings (added 2026-10-13)

Luttwak, *The Rise of China vs. the Logic of Strategy*: the counter-coalition an actor's weight
summons. For every X, the gathering is every state or armed actor that grades X rival or adversary
(hand-written, A or B; organisations left out, only those who move). Since 2026-10-16 (Davide: the
gathering against ISIS is a hunt, not a counter-coalition) X must be a state and the crowd at least
five; each gathering carries its **weight** (sum of the members') against the target's, the members
that border X, and the **unseen**: the members X itself does not grade hostile, the part of the
gathering it has not noticed (the great state is the last to see it). The page shows the formed and
forming ones and folds the waiting crowds. **Maturity** = share of pairs
within the gathering already allied, by a written reading on either side or by treaty (NATO, EU,
CSTO): here, unlike seams, the question is whether the coalition exists. formed >= 60%, forming
>= 25%, waiting below; a member is enlisted if allied with at least half of the others. The
**convergences** of A are the actors that share one of A's rivals and are not A's allies. Computed
by `tools/build.py` (`gatherings`, `convergences`); Gatherings page and the dossier.

## Currents (added 2026-10-13)

Luttwak's culminating point: the trends are the first derivative of the postures. Per actor,
over hand-written A/B stances, each weighted by its grade on a doubling scale (ally and adversary
8, reluctant ally and rival 4, partner 2, reluctant partner and neutral 1; Davide: a movement with
an ally or an adversary must weigh much more than one with a partner): **drift** = (weighted
warming - weighted cooling) / weight of all, **turbulence** = (weighted warming + weighted
cooling) / weight of all. Alarms: allies (ally, reluctant ally) cooling = the culminating point of
an alliance; rivals (rival, adversary) warming = detente. Each build writes a snapshot of every
grade and trend to `data/snapshots/<date>.json` and reports what changed since the previous one.
On the map (posture lens) warming outlines breathe, cooling ones flicker. Computed by
`tools/build.py` (`currents`, `alarms`, `changes`); Currents page.

## Theatres (added 2026-10-13)

The map draws each theatre as a zone (16 Oct 2026, Davide: "deve essere rosso e caldo la zona di scontro,
non gli attori coinvolti"): a circle of hand-set angular `radius` (degrees) around the theatre's
`centre`, lit in proportion to its heat; the members are outlined only when the theatre is chosen.

Luttwak's theatre level: hand-kept spaces (`data/theatres.yaml`, seventeen of them, an actor may
sit in several, organisations never) where several actors' forces add up. **Heat** per theatre,
over the pairs of its members: adversary 16, rival 6, claimed territory 6, reluctant ally or
reluctant partner 1, a movement with stakes (ally cooling, rival warming) 3, each feud inside 6,
each seam whose three actors are inside 4 (Davide: adversaries very high, rivals high, reluctant
postures low); sum divided by the number of possible pairs, then scaled so the hottest
theatre reads 100. Hand-written A/B stances only. Computed by `tools/build.py` (`theatres`); the
Theatres page has its own map, never the flag map.
