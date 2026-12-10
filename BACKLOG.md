# Backlog

## Fixes to run at the end of the world pass
- 2026-10-12 · **Reverse mirroring pass.** Agents mirror what others hold INTO their own card,
  never back. So a later card can hold a fact the earlier one lacks: North Korea sent
  troops to fight Ukraine (Kursk, 2024-25) and Ukraine's card has no PRK stance or row.
  After each region (and at the very end) run a pass: for every actor, list the rows and
  stances other cards hold toward it that have no counterpart, and add the counterpart
  with the same sources. Known cases: UKR ← PRK troops; UKR ← IRN drones; UKR ← CHN
  dual-use trade.

- 2026-10-16 · **Mobile.** Davide: on a phone the site "si vede proprio male e compresso". The layout has two media queries and was never designed for a narrow screen: the map, the sidebar, the 13-entry menu, the ledger tables. To be reviewed as a whole, not patched.
- ~~2026-10-16 · **Payload.**~~ DONE 2026-10-29: data.json 2.2 MB (0.24 gz), bundles on demand. Left: no loading text before the ledger or the dossier appears; the bundles still carry the vote rows the site filters out; the tooltip clubs/recognition branch looked broken before and was not touched.
- 2026-10-16 · **Safety net.** No tests, no CI: a GitHub Action that runs tools/build.py on every push and a JavaScript syntax check (a stray parenthesis went live on 16 Oct). Davide: later.
- 2026-10-16 · **Build constants.** The thresholds of every computed page (five members, 60% formed, twelve shown, 6° radius, 50% readby...) sit inside a 700-line main(); gather them in one block at the top.
- 2026-10-16 · **Menu.** Thirteen entries on four rows; the ten reading pages could sit under one entry.
- 2026-10-22 · **Vocabulary gaps seen by the W43 scans**: a `talks` action (a negotiation round with no outcome, Israel-Lebanon in Tampa), domestic turns with a foreign bearing (an election, a government change, an arrest warrant) that have no counterpart row, an envoy's meeting that is not a `visit`. Decide whether to widen `action` or keep them in the card text.
- 2026-10-22 · **Stance moves suggested by the week, for the hand**: Hungary-Ukraine (Magyar-Zelenskyy reset, objection to accession talks lifted), Colombia-Israel (embassy in Jerusalem, FTA restored), eastern Libya-Turkey (2019 maritime deal approved), Egypt-Saudi (declared defence commitment). Rows are in; grades and trends only after reading the cards.
- 2026-10-22 · **Italian translation**: site strings and cards done (23 Oct). Stance notes and row summaries stay English (Davide, 23 Oct). Standing rule: new card texts, site strings and names are always translated, one pass a day at most (`i18n.py extract --kinds=cards,ui`, Haiku, two Write files per batch, merge).
- 2026-10-29 · **Ideas parked after the performance work** (Davide picked the free ones): per-actor history in the dossier from `data/snapshots`; a coherence audit by program (allies without rows, rivals with only trade rows, warming trends with old rows); lenses from existing rows (who sanctions Russia, who buys Russian energy, foreign troops, debt to China); printable or downloadable card; `watch` dates in cards with a 90-day horizon on Watch (Haiku pass to extract them); a source-finding pass on the C-grade readings (2-3M tokens, by theatre). The heat history now accumulates weekly for a future curve on Watch and Theatres.
- ~~2026-11-20 · **From the warnings report**~~ DONE 2026-11-26 (Sonnet): CAF->CMR row and stance written from Cameroon's sources; IRN->VEN and VEN->IRN 2022 plan retyped `action/agreement`; GUY->SUR stance written (Tigri claim, structural); ONTOLOGY mirror text aligned to the code. **Left**: HND->NIC `rival` looks unsupported (HND's sources are an ICJ page and a maritime treaty item; a 2021 boundary treaty was ratified in March 2024): review the grade (partner or neutral) with the hand. The unconfirmed USA-Venezuela "treaty" rows of 18 Nov were deleted on 20 Nov (talks only, no second source).
- 2026-11-19 · **Build warnings 146 -> 177** after the evening wave (new neighbour stances: partner-of-an-adversary's-ally checks and the like): read them and justify or regrade. Remaining neighbour gaps: MOZ-MDG, ZMB-NAM, COD-SDN, CMR-COG, COG-CAF; France and Venezuela (7 unread each) not yet done.
- ~~2026-11-19 · **Borders dataset**~~ DONE 2026-11-26: `tools/datasets/borders_check.py` (P47 against the Natural Earth geometry), six false pairs excluded in `borders.py`. Left for a human: Albania-Serbia (Kosovo), Afghanistan-India (Kashmir), Djibouti-Somalia (Somaliland), the maritime-only pairs; report in `data/datasets/wikidata/borders_check.txt`.
- 2026-12-10 · **After W50**: the Israeli confidence vote on the Eisenkot government (10 Dec, 17:30): if sworn in, an ISR
  delta (government change, Sonnet) and the ISR -> counterparts notes; the assassination attempt on Colombia's president
  by drone (10 Dec, Sa'ar's condemnation) for the next portal window; Lana Nusseibeh (UAE) pulling ahead in the UN
  Secretary-General race, vote planned 11 Dec, Guterres leaves 31 Dec (org-un and ARE cards); the "end of 2026 (month assumed
  December)" watch items of about fifteen cards (BGD Ganges treaty, CAN submarines, CHE UBS, CZE Dukovany, EGY IMF 15 Dec,
  HTI election 13 Dec, LBN UNIFIL 31 Dec, LBR UNSC presidency, MDA Moldovagaz, MNE chapters, MOZ IMF, NAM constitution, SSD
  election 22 Dec, SWE Gripens, TUR Akkuyu, CYP presidency) for the last cycle of December; the Kosovo GDELT spike of 2-8 Dec
  (2.8 times) unexplained; whether the UPDF left Lubero; the Pakistan-Afghanistan talks channel after Nimroz; the Danish and
  French official texts of 3 Dec; Spain's investiture (Cortes 23 Dec, debate aimed at 15-20 Jan 2027).
- 2026-11-26 · **After W48**: the Australia-Solomon Islands treaty text (consultation clauses, entry into force) and the
  fate of the 2022 China pact in early 2027 (SLB -> AUS grade to revisit then); a US or Treasury source for the Hungary
  waiver extension of 17 Nov (TASS only, C); HND -> NIC `rival` to review by hand; the GDELT spikes of Vanuatu, Panama and
  Laos unexplained (local press: Vientiane Times, La Prensa); the first run of the new CI job `dati.yml` to watch (the
  freshness check may need tuning); the Benghazi strike aftermath (eastern Libya's "response", Russian naval presence);
  Italy's complaint to Iran over the Kuwait deaths (a row only if an act follows).
- 2026-11-19 · **After W47**: Shenzhen APEC outcome (19 Nov trilateral Xi-Trump-Putin and the Xi-Trump bilateral) still unsourced: CHN and USA cards and the USA->CHN row's joint declaration to confirm; the US-Venezuela military agreement of 18 Nov (both rows at C) to confirm or delete; the Qatar-Pakistan memorandum of 19 Nov; Estonia's closure effective date; Macron's Cambodia visit date.
- 2026-11-05 · **After W45**: the USA card records the midterm result but the foreign-policy consequences (Ukraine aid, tariffs, Taiwan, NATO) are still unsourced: a second pass once the new majorities speak. Iran-US Hormuz exchange of 2-3 Nov: attribution of the first shot differs between sources (IRGC fire vs surface-to-air missiles), recorded at B. The RWA 28 Oct row now cites the Treasury bulletin (W44 flag closed).
- 2026-10-29 · **Left by the review of 29 Oct** (reports in `tools/briefs/review/`): VCT is a full card with no relations file (needs research); HUN-BIH and ISR-NOR asymmetric readings to reread (HUN probably aged with the Magyar government); an 'eastern Libya' actor would resolve ARE-LBY and GRC-LBY; `ONTOLOGY.md` and `tools/build.py:439` still say 'every NATO member would be pulled between Cyprus and Turkey' (Cyprus is not in NATO); the Data page's bond list omits 'unknown'; Fiji's own label falls outside its frame; the short name 'the gangs' for nsa-haiti-gangs; nine unverified items (U1-U9) in the text report; the 12 co-member reciprocals with a hand-written 'partner' source were kept on purpose; the tier generator was fixed but `_recognition.yaml` was edited by hand, regenerate on the next dataset run. At the domain move: og/twitter URLs, canonical, four hard-coded repo links (site report item 16).
Ideas and deferred steps, with the date they were parked. Davide: "keep them in mind,
like every improving idea that comes to you".

- 2026-10-13 · **Thin minor cards to thicken later**: (Bahamas, Antigua and Grenada were completed on 16 Oct; the note that they were stubs was stale, checked 19 Nov) El Salvador (2 stances, 2 rows), Saint Vincent (2 stances, no rows), Dominica (2/3), Barbados (2/3), Haiti (4/2), Jamaica (3/3), Trinidad (3/2), Saint Kitts (3/2), Dominican Republic (2 stances, 2 rows), Nicaragua (4/2), Costa Rica (3/3), Honduras (2 stances, 1 row, no US stance), Suriname (1 stance, 2 rows), Paraguay (2 stances, 2 rows), Equatorial Guinea (2 stances, 3 rows), Sao Tome (3/2), Gabon (1 stance, 2 rows), Eswatini (2/2), Zimbabwe (2 stances, 2 rows), Cape Verde (2 stances, 1 row), Guinea-Bissau (4/2), Togo (1 stance, 1 row: a stub in all but name), Guinea (4 stances, 2 rows), Cameroon (4/4), Cote d'Ivoire (3/6), Solomon Islands (6 stances, 11 rows; no UK, Japan, EU stance), Eritrea (6 stances, 9 rows, one paradox; no US, Israel, Saudi, Somalia stance), Tonga (6 stances, 9 rows), South Sudan (6 stances, 9 rows, one paradox), Mauritania (2 stances, 4 rows), Laos (4 stances, 6 rows: the shared search budget ran out with twenty agents in parallel), Bahrain has no stance toward Saudi Arabia (its patron since 2011) or the UK base; the Haiku budget ran out. Revisit with the Gulf reverse pass.
- 2026-10-16 · **One-sided readings review** (Davide): before the atlas is shown as complete, list every pair where one side is hand-written and the other holds only a provisional reciprocal or nothing, and review them with him. Tool ready: `python tools/onesided.py` (toward full cards first).
- 2026-10-14 · **Derived treaty allies are not real allies** (Davide, looking at Kazakhstan -> Armenia/Belarus "Treaty ally: both members of CSTO"): the dataset floor grades co-members of NATO/EU/CSTO "ally" and paints them green like a written ally. Options: a separate grade `treaty_ally` shown paler, or a lower weight for derived stances in every computed page (seams already ignore them; theatres and gatherings count them). CSTO is the worst case (Armenia frozen, Kazakhstan hedging).
- 2026-10-13 · **Great-state autism index** (Luttwak on China): per big actor, the share of counterparts
  that grade it hostile or cooling while it grades them partner or ally. Zero research; best once
  USA, CHN, RUS are written.
- 2026-10-13 · **Byzantine index** (attrition vs relational manoeuvre): per actor, the mix of instruments
  in its relation rows - military actions against agreements, money and dependencies created.
- 2026-10-13 · **Paradox taxonomy**: classify every card's paradoxes by type (the patron that costs, the
  deterrence that provokes, the sanction that hits the sanctioner, enlargement that paralyses, the
  victory that summons the coalition) with one reading agent; count which recur where.
- 2026-10-13 · **Seams on the map**: dashed outline built, switched off (`SEAMS_ON_MAP`) until Davide approves.
- 2026-10-13 · **Colophon contact**: still "to be added".
- 2026-10-13 · **An `aid` dependency type**: grants and development aid have no type in the relation vocabulary, so Bhutan, Nepal and others record them as `agreement` actions. Decide with a JOURNAL entry and an ONTOLOGY change.
- 2026-10-12 · **Territorial claims from Wikidata** (P1336 "territory claimed by"): hatched
  "claimed" territories for every claimant (Taiwan for China, Crimea, Kashmir, Golan,
  Falklands, Essequibo, Western Sahara...). Zero tokens, one script.
- 2026-10-12 · **Dependency datasets**: World Bank remittances and bilateral matrix,
  WITS/Comtrade trade-partner shares, SIPRI arms transfers, IMF debt. Would give a
  fourth lens, "who depends on whom", for every state without an agent.
- 2026-10-12 · **Wikipedia bilateral-pages index**: list every "X–Y relations" page with
  its size as a salience index of pairs and a reading list for agents.
- 2026-10-12 · **Organisation seats on the map**: orgs have coords 0,0; give each its
  seat so EU/NATO/BRICS appear as squares where they sit.
- 2026-10-12 · **Memberships Wikidata covers badly** (CELAC, SAARC, EAC, PIF, ICC, NAM):
  hand-kept lists or Wikipedia categories, as done for GCC/CEFTA/Sahel.
- 2026-10-12 · **Labels for small countries** at low zoom (leader lines).
- 2026-10-12 · **Dossier length**: collapsible sections or a layer filter at scale.
- 2026-10-12 · **Source spot-check**: a dozen URLs per card opened by a human before the
  site is shown to anyone outside.
- 2026-10-12 · **Periodic update scan**: a cheap-model pass over news for existing
  actors proposing new rows; never re-research from scratch.
- 2026-10-12 · **Circular board** of relations at scale (actors grouped by region).
- 2026-10-12 · **Non-state actors beyond the first eight** (Wagner/Africa Corps, PKK,
  Polisario, Somaliland, Houthis' rivals...), and state instruments (Gazprom, Huawei).

- **Eastern Libya as an actor.** The Libya card (16/10) treats the Haftar authority inside objectives and actions only; the GNU's main rival is therefore invisible on the map. Consider a sub-state actor (like sub-rs, sub-somaliland) once the unification talks settle.

- **Dataset recognition rows to check**: KIR -> XKX (Kiribati recognising Kosovo since 2010 rests on one image URL; the Kiribati foreign-relations page does not list it), TON -> XKX (2014 citation unchecked).

- **EAC membership dataset gap**: the Wikidata memberships hold only Rwanda for org-eac; Tanzania's card added its own row by hand. Check the other EAC members (KEN, UGA, BDI, SSD, COD, SOM) and fix the generator or memberships-manual.yaml.

- **Alignment without a treaty (China-Russia question, Davide 16/10) - DONE 16/10 as `alignment: de_facto`, see ONTOLOGY.** Both read each other as partner with affinity: no defence clause, Beijing refuses the alliance Moscow would sign. The grade is right by the ontology, but the map does not show their de facto bloc. Idea: a marker 'aligned, no treaty' (a stance flag or a third bond value) that the build can use for gatherings and the map, for pairs like China-Russia, China-Pakistan, Russia-Iran, Turkey-Azerbaijan. Needs an ONTOLOGY decision.

- ~~**Actor weight.**~~ DONE 2026-10-16: World Bank dataset (`tools/datasets/worldbank.py`), used by gatherings, flanks, encirclement, levers. Still to do: use it in Clients (the `readby` guard) and in theatre heat.
- 2026-10-16 · **Levers, next cuts** if the first holds: a `holder` field on dependency rows (who holds the handle), levers between partners that could turn, a lever lens on the map.
- 2026-10-16 · **Taiwan has no weight** (not in the World Bank tables): add by hand from the IMF WEO with a source, or leave blank and say so.

- **Dossier formatting pass (Davide, 16/10, for the final checks).** Many dossiers (Somalia for one) read badly: fix the form into proper paragraphs, above all the **reading** (one dense block today: split into paragraphs), never the content.

- **USA card stale on tariffs (found by the Canada and Mexico passes, 16/10):** the USA stance notes and rows still describe the 25% IEEPA tariffs as current; the Supreme Court struck IEEPA tariffs down on 20 Feb 2026, replaced by Section 122 (10%) then Section 301 (10%) and Section 232 sectoral duties. Fix the USA card's USA->CAN, USA->MEX notes and the tariff rows.
