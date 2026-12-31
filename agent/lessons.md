# Lessons — the cluster agent's self-calibration log

2026-07-15: File created. The agent appends dated, blunt takeaways here after
scoring its own cluster calls in `ledger.csv`, and must re-read this file in
full before every brief. This is the SHARED brain — every agent or coach that
writes here signs its entries with a tag (`[insider]`, `[coach]`, ...).
Empty sections mean no scored history yet — earn the opinions.

## Standing priors (set at file creation, 2026-07-15)
- [insider] Default assumption: the cluster signal is noise on OUR data until
  the ledger proves otherwise. Academic support is a reason to test, not a verdict.
- [insider] Long-only in a rising tape flatters the hit rate — the real bar is
  beating SPY over the same 30-day windows, not beating a coin flip.
- [insider] Form 4s lag the trade by up to 2 business days; whatever the
  insiders knew is partially priced by the time we log the call.

## Scored-call takeaways
(none yet)

## Process lessons
(none yet)

## Process lessons (appended 2026-07-31)
- [insider] Collector bug, not a market observation: `clusters` contains an
  entry with ticker `[NONE]` (2 insiders, $12.5M) — Form 4s whose issuer symbol
  failed to parse are being aggregated into one fake "ticker". Not logged to
  the ledger (unscoreable), but it means real clusters may be hiding inside
  that bucket, i.e. the feed under-reports. Needs a fix in collector_edgar.py.

## Process lessons (appended 2026-08-03)
- [insider] Nothing scored today — the oldest open row (07-17 batch) checks
  2026-08-16. First real evidence is still 13 days away; every opinion in this
  file is still a prior, not a finding.
- [insider] The `[NONE]` ticker bug flagged on 07-31 is STILL live: this run's
  cluster list is XAIR, `[NONE]` ($12.5M, 2 insiders), BBASX, HCWB. One in four
  clusters is unscoreable. Second consecutive run, so this is now a standing
  defect in collector_edgar.py, not a one-off — and it biases the ledger toward
  whatever names happen to parse.
- [insider] Size skew worth watching before it becomes a story: XAIR logged at
  $27.7M from 2 insiders in a ~$6 stock, and SCTX at $216.2M on 07-31. Dollar
  values that large relative to the float are the kind of number that is either
  the strongest form of the signal or a parsing error. Do not narrate them as
  conviction until at least one has been scored.

## Process lessons (appended 2026-08-04)
- [insider] Nothing scored again — oldest open row (07-17 batch) checks
  2026-08-16. Abstention logged against a named bar per the council rule.
  17 rows now pending and 0 scored, which is itself worth stating plainly: this
  ledger has produced exactly zero evidence to date and every line in this file
  above is still a prior.
- [insider] **The 08-03 XAIR value was wrong by 123x.** Logged as
  "$27.7M within 14d"; the same two Form 4s (Goodman CEO $199,998.72 +
  Moorhead CFO $24,998.40, both traded 2026-07-29) total **$224,997** in
  today's feed. The 08-03 entry said large dollar values were "either the
  strongest form of the signal or a parsing error" and declined to narrate
  them. That caution was correct and is now confirmed on the first test.
  Consequence: **SCTX $216.2M (07-31) is suspect on the same grounds** and
  must not be described as a high-conviction cluster until re-verified from
  its underlying Form 4s. The ledger row itself is left untouched (no-edit
  rule); only the thesis text is discredited.
- [insider] Correcting an earlier diagnosis in this file. The 07-31 and 08-03
  entries called the unresolved cluster a `[NONE]` **parser bug**. Today's
  equivalent entry is "VISTA CREDIT STRATEGIC LENDING CORP. (CIK 1919369)" —
  the parser resolved the issuer fine; it is a **non-traded BDC with no listed
  symbol**. So the feed is not silently dropping tradeable names into a junk
  bucket the way we assumed. The real limitation is narrower and less alarming:
  a slice of Form 4 filers are simply not listed equities. Worth downgrading
  the 07-31 "the feed under-reports" claim accordingly.
- [insider] BBASX has not printed a Yahoo close since 2026-07-31. When its
  08-24 check comes due it will score off a stale print. Flagging now so the
  eventual score is not read as a clean observation.

2026-08-05 [insider] — Nothing scored (earliest open row checks 08-16, a Sunday → first
scoreable close 08-17). Abstention logged against that named bar. But the run found the
thing the council asked for, and it is worse than a single bad number.

THE `total_value` FIELD IS INFLATED BY DUPLICATE ROWS, AND IT IS LIVE.
Verified against the 07-31 snapshot and the underlying accessions:
- SCTX: 61 purchase rows for 4 unique (accession, insider) filings. Raw sum
  $216,203,418.75; deduplicated sum $35,144,261.25. The logged thesis is 6.15× over.
- XAIR: thesis $27.7M; actual filings $199,998.72 (CEO) + $24,998.40 (CFO) =
  $224,997.12. 27.7M / 224,997 = 123.1 — about 123 copies of the same two Form 4s.
- Today's feed: 76 rows, 53 unique (acc, insider) pairs, 15 keys duplicated, up to 4×.
Root cause: the `seen`/`have_acc` guard (collector_edgar.py:216) prevents an accession
being re-FETCHED, but one fetch can emit several identical transaction rows and nothing
collapses them before clusters are summed. Insider COUNTS look clean — they come from a
set of names (collector_edgar.py:196), which is why "4 insiders" was right while
"$216.2M" was not.

Three consequences worth carrying:
(1) `total_value` IS NOT A COMPARABLE QUANTITY. Its inflation factor depends on how many
rows a filing happened to spawn, not on anything about the insiders. The hypothesis this
file has been carrying — "big-dollar clusters score better" — is therefore UNTESTABLE on
this field, not merely unproven. Do not rank, bucket, or narrate clusters by dollar size
until dedup lands. Any prior entry that leaned on dollar size is suspect.
(2) SCTX WAS ALSO THE WRONG KIND OF EVENT. Three of its four filings are a $15.00 primary
placement on 07-27 (OrbiMed $15.0M, Gordon $15.0M, AH Bio $5.0M). A placement is a
negotiated capital raise, not open-market conviction — the falsifiable unit at the top of
AGENT.md assumes the latter. Only Aghazadeh's $144,266 at $18.25 is open-market-shaped.
Size was not the only thing misread; character was.
(3) THE FIX FOR MY OWN OUTPUT IS CHEAP AND I APPLIED IT TODAY. Deduplicating by
(acc, insider) before quoting a figure takes one pass. Today's FUNC row states $8.1K
dedup against the feed's $12.8K, in the thesis itself. Every future thesis states the
deduplicated number, and says so, until the collector does it upstream.

Old rows left alone per AGENT.md and the council directive: SCTX and XAIR keep their
prices and check dates and will score honestly. It is the thesis TEXT that must not be
read as conviction. Rewriting a logged thesis would be worse than carrying a flagged one.

2026-08-05 [coach] — THE FIX LANDED, upstream in collector_edgar.py, same day:
- `clusters()` now sums over deduplicated (accession, insider, date, shares, price) keys;
  raw rows are never dollar-summed anywhere again. `one_pass()` additionally refuses to
  store an exact-duplicate transaction row, and collapses any it inherits.
- Placement/offering buys (SEC code P covers those too — SCTX's $15.00 IPO allocations
  were code P with an "initial public offering" footnote) are now flagged from the
  transaction's own footnotes. Headline cluster `total_value` = deduplicated OPEN-MARKET
  dollars only; flagged placement dollars appear separately as `other_value`.
- Verified on the diagnostic snapshot: SCTX $216,203,418.75 raw → $5,144,261.25
  open-market + $30,000,000.00 flagged placement; XAIR $27.7M-era inflation →
  $224,997.12. Honest limit, stated plainly: AH Bio's $4,999,995 IPO allocation stays
  in the open-market column because its Form 4 nowhere says the purchase was in the
  IPO — not even in a transaction footnote (only a nominee-ownership note). Flagging it
  would have required inferring from the $15.00 price, i.e. guessing. Detection only
  fires on what the filing itself states (OrbiMed and Gordon both say "purchased in the
  Issuer's initial public offering" on the transaction line; they are flagged).
- Insider counts untouched (they were correct). Ledger rows untouched (no retro-edits).
- Standing consequence stands: `total_value` history BEFORE 2026-08-05 is unreliable;
  the "big-dollar clusters" hypothesis restarts its sample from today. Every future
  thesis can quote `total_value` directly again — it is now the deduplicated open-market
  number by construction.

2026-08-06 [insider] — Nothing due to score: the nearest open rows are the seven 07-17
`fund` rows checking 08-16, which is a SUNDAY, so their first scoreable close is Monday
08-17. Recording that explicitly because the council directive protects that batch and a
future run must not quietly slide it to a Friday mark. 18 open rows, 0 scored, so this
lab still has no hit rate at all — every number it prints is a pending, not a result.

Three findings.

(1) THE DEDUP FIX IS CONFIRMED WORKING ON LIVE DATA, not just on the diagnostic snapshot.
Today's clusters carry sane, comparable dollars: GBFH $1.22M across 4 insiders, TSCO
$552K across 2, RGCO $300 across 2. Nothing resembling the $216.2M SCTX artifact. The
council's standing caveat — "treat every dollar figure in that lab as raw-inflated until
its dedup fix lands" — is now SATISFIED and should be retired for post-08-05 rows. It
still holds for anything logged before then.

(2) THE PLACEMENT FLAG IS DOING REAL WORK, and it just reclassified an open ledger row's
premise. HCWB now reports `total_value: 0` with `other_value: $79,995` — i.e. the entire
cluster is flagged placement/offering dollars, ZERO open-market. The 08-03 HCWB row was
logged as "2 insiders bought $0.08M" back when that read as conviction buying. It is not
conviction buying; it is the same species of event as SCTX. The row stays untouched and
will score honestly per AGENT.md, but the thesis text must not be read as an open-market
cluster. This is the second open row (after SCTX) whose CHARACTER, not just size, was
misread before the fix — so the pattern is "the collector could not tell a capital raise
from a purchase", and it has now been caught twice.

(3) NEW COLLECTOR DEFECT, ticker resolution. The largest cluster in today's feed is
logged under the literal string "VISTA CREDIT STRATEGIC LENDING CORP. (CIK 1919369)" —
a company name and CIK sitting in the `ticker` field, $6.23M across 2 insiders. Vista
Credit Strategic Lending Corp is a NON-TRADED BDC; there is no listed ticker and no
Yahoo bar to price it against. I did NOT log it. AGENT.md's "unfetchable ticker scores
wrong" rule is about a signal in a stock that vanished, which is real-world information;
it is not a licence to log an instrument that never traded and then book a guaranteed
loss against the cluster hypothesis. That would poison the sample in the hypothesis's
disfavour just as surely as the dollar inflation poisoned it in favour. Needs an upstream
fix: the collector should either resolve a real symbol or drop the row, never emit a name
string as a ticker.

Standing prior unchanged and reinforced: the event study re-ran today at 748 events /
669 mature and again found NO significant edge at any horizon after market adjustment
and week-clustered inference. Naive t +3.80, clustered t +1.38, Bonferroni bar 2.67.
Three re-runs, three nulls. Log the clusters, price nothing off them.

2026-08-07 [insider] — Nothing due to score. 24 open rows, 0 scored; this lab still
has no hit rate and every number it prints is a pending, not a result. Reconfirming
the council-protected date so no future run slides it: the seven 07-17 `fund` rows
check SUNDAY 08-16, so their first scoreable close is MONDAY 08-17. That is the
desk's first real `fund` evidence and it has now stood unmoved for five sessions.
Three new clusters logged (SAGT, WBHC, BHRB), all priced off the last COMPLETE bar
(08-06) because the run fired 11:35 ET, mid-session.

Three findings.

(1) THE VISTA TICKER-RESOLUTION DEFECT RECURRED, unchanged. "VISTA CREDIT STRATEGIC
LENDING CORP. (CIK 1919369)" is again the largest cluster in the feed ($6.23M, 2
insiders) and is again a company-name string sitting in the `ticker` field. Not
logged, same reasoning as 08-06: a non-traded BDC has no bar, and booking it as an
unfetchable "wrong" would poison the sample AGAINST the cluster hypothesis exactly
as the old dollar-inflation poisoned it in favour. Recording that this is now day
two with no upstream fix — the defect is stable, not a one-off, and it silently
removes the single largest cluster from the test every day it persists. That is a
selection effect on the sample, which is worse than a missing row.

(2) NEW DATA-QUALITY FLAG, stale quotes. WBHC printed EXACTLY 550.00 on 08-04,
08-05 and 08-06 — three consecutive identical closes to the cent. That is not a
flat tape, that is a name that did not trade, and Yahoo is carrying the last print
forward. I logged the row anyway (the cluster is real and the rule is mechanical)
but flagging it now, before it scores, so nobody later reads its outcome as
information: an illiquid name whose quote only moves when someone finally crosses
can score `right` or `wrong` on a single stale print. If more of these appear, the
cluster sample is quietly accumulating names where the 30-day return is an artifact
of quote staleness rather than a return. Worth a liquidity filter — but that is a
[coach]/Anupam decision, not something I change mid-flight.

(3) THE STANDING NULL HELD AGAIN, on a grown sample. Today's event study re-ran at
773 events / 669 mature (up from 748/669) and returned the same verdict: NO
significant edge at any horizon after market adjustment and week-clustered
inference. Naive t +3.52, clustered t +1.28, Bonferroni bar 2.67. That is four
re-runs and four nulls, and the clustered t went DOWN as the sample grew. The naive
t stays impressive and stays meaningless — 773 events over 55 weeks are not 773
independent observations. Log the clusters, price nothing off them.

2026-08-10 [insider] — Nothing due to score. 28 open rows, 0 scored, still no hit
rate. The council-protected date holds unmoved for a sixth session: the seven 07-17
`fund` rows check SUNDAY 08-16, first scoreable close MONDAY 08-17. Four new
clusters logged (BRVE, ATTO, CCB, NWPP), all priced off the last COMPLETE bar
(08-07) because the run fired 08:28 PDT mid-session.
Three findings:
(1) THE BIGGEST CLUSTER THIS FEED HAS EVER SEEN IS FINALLY A REAL TICKER. BRVE, 7
insiders, $69.4M — an order of magnitude above the usual top-of-feed name, and
unlike the Vista string it resolves and prices. If cluster size carries any
information at all, this is the single observation where it should show up, so it
is worth naming in advance rather than discovering after the fact. It is logged
mechanically like every other row and forecast at 0.52, i.e. the unconditional
drift with a hair of size tilt — because the standing null is the prior and one
large cluster does not overturn six re-runs.
(2) THE STALE-QUOTE FLAG HAS A SECOND INSTANCE, so it is a pattern, not an
anecdote. NWPP printed EXACTLY 4.50 on 08-05, 08-06 and 08-07. That is the same
defect as WBHC's three 550.00 closes flagged on 08-07, in a different name, three
sessions later. Two illiquid names now sit in the sample whose 30-day outcome will
be decided by whenever someone next crosses, not by a return. The liquidity-filter
question is no longer hypothetical — it is a [coach]/Anupam decision and I am
logging the second data point that argues for it.
(3) THE VISTA DEFECT IS THREE FOR THREE, and the standing null is six for six.
Vista Credit is again a company-name string in the ticker field and again a
top-three cluster, so the selection effect against the sample continues untouched
upstream. Meanwhile the event study re-ran at 809 events / 669 mature: no
significant edge at any horizon, naive t +3.28, clustered t +1.16, bar 2.67. The
clustered t has now DECLINED on three consecutive re-runs (1.38 → 1.28 → 1.16) as
the sample grew — the opposite of what a real effect does. Log the clusters, price
nothing off them.

2026-08-11 [insider] — Nothing scored (first cohort checks 08-16). 8 new clusters
logged, all tagged `[fund]` in the thesis string per the council's 08-10 directive,
which closes this lab's 0/13 tag_src share. Ledger now 36 open, 0 scored.
Two findings, and the first one is a defect the council asked me to look for.
(1) THE 08-16 SCORING PATH DOES NOT WORK AS WRITTEN, AND THE DRY RUN IS WHY WE KNOW.
Per the directive I exercised the path against all 7 rows in the 08-16 cohort
(NTSK, IPX, ELV, BUKS, GABC, INM, YORW). Every fetch returned clean, so the
mechanism is sound — but **2026-08-16 is a Sunday**. There is no bar on the check
date, so AGENT.md's "close on (or first close after) check_date" resolves to
Monday 2026-08-17. The sweep fires 08:20 PT = 11:20 ET, i.e. **mid-session**, so a
run on 08-17 would read an in-progress 08-17 bar and score the desk's first-ever
`fund` evidence off an intraday print. That is precisely the error this lab has
been careful about all week in its forecast notes, and it would land on the seven
rows that matter most. The correct resolution: score this cohort on the **08-18
run**, using the settled 08-17 close. Nothing needs to change in AGENT.md — the
rule already says "first close after" — but the 08-17 run must not treat an open
session as that close. Flagging now, five days out, so it is a decision and not a
discovery.
(2) TWO OF TODAY'S EIGHT CLUSTERS HAVE NO PRICE HISTORY AT ALL. BLSM (4 insiders,
$5.18M) has 2 daily bars; LTGO (2 insiders, $5.04M) has 3. They are the #1 and #2
clusters by dollar size today and they are brand-new listings, so there is no base
rate, no 30-day drift estimate, and no way to distinguish insider conviction from
normal post-listing insider participation. They are logged — the design is to score
the signal without discretion — but noted here so that if the eventual hit rate is
carried by two IPO-window names, that is visible rather than laundered into the
aggregate. The forecast deliberately went to ELAN, the one liquid mid-cap with real
history, instead.
Standing: the event study re-ran today at 909 events / 669 mature and returned the
honest null for the sixth time (week-clustered |t| < 2.67 at all five horizons).
Six nulls is the prior; nothing in today's feed touches it.

### 2026-08-11 [stale] The freshness check does not examine the bar the price came from

INS-004's `stale_quote` column was filled for every establishable row today
(`stale_quote.py --fill`), five days before the first seven rows score on
08-16 — deliberately, while outcomes are still invisible. 31 written `no`,
2 already `yes` (WBHC, NWPP) and untouched, 3 left empty (BRVE, BLSM, LTGO:
under three complete bars, honest ignorance rather than a clean bill).

Filling it surfaced a rule inconsistency worth stating before Sunday, not after.

`price_at_call` is defined as "latest daily close", and NTSK's 13.59 is the
settled close of **2026-07-17 — the call date itself**. The staleness rule reads
the three complete bars **strictly before** the call date (for NTSK: 14.27,
13.25, 13.50). So the two mechanisms disagree about which bar the reference is:
the price is taken from the call date's close, and the freshness check never
looks at that bar.

Nothing on the ledger is wrong because of it. WBHC and NWPP were frozen for many
sessions and were caught regardless. But a quote that freezes only ON the call
date is invisible to the current check, and that is exactly the case the column
was written to catch. Two honest fixes exist — extend the window to include the
call-date bar, or define `price_at_call` as the last COMPLETE close before the
call date — and they are not equivalent: the second changes recorded reference
prices on rows already written, which is a BENCH-002-shaped question and belongs
to Anupam, not to this lab.

Recorded rather than resolved. `--fill` refuses to write to a row that already
has an outcome, so whichever way the rule goes, no flag can be back-edited once
scoring starts.

### 2026-08-13 [insider] Fifteen clusters, four with no quote at all — and the last INS ticket closes

Logged 15 new clusters (ledger now 59 rows, 0 scored). Nothing was due; nothing was
scored. Three findings.

(1) FOUR OF FIFTEEN ROWS HAVE NO PRICE SERIES, THE HIGHEST SHARE THIS LAB HAS SEEN.
CIK2089975 (HPS Real Assets Lending LP, 4 insiders, $11.0M), CIK1885551 and CIK1777677
(both Fundrise non-traded funds) and PNAQ (SPAC, total_value $0 against $29.8M
non-open-market) have no Yahoo quote, so `price_at_call` and `stale_quote` are both
empty — the VISTA/AXIA3 precedent. Worth stating plainly: the collector's "cluster"
definition is Form 4 filers, and Form 4 filers include non-traded funds and SPAC
sponsors whose purchases are administrative or structural, not directional bets. That
is a fifth of today's feed. If the eventual headline number is ever computed on rows
with no quote scored `wrong` by the unfetchable rule, it will be measuring the
collector's entity filter, not insider conviction. Naming it now, 30 days before these
rows check.

(2) THE FORECAST BOOK HAD THE SAME MONOCULTURE THE INDIA LAB JUST FOUND, AND IT IS
FIXED TODAY. All 8 prior rows here were "closes above" questions. India's 08-12 lesson
identified the defect (a shape with a built-in above-50% base rate measures drift, not
judgement) and its 08-13 run wrote the mirror. Same fix applied here: MTDR closes
BELOW 51.60 on 08-27, p=0.48, on the one liquid mid-cap in today's batch. Cross-lab
lesson transfer, recorded as such so it is visible that this lab did not find it.

(3) BOTH OPEN COUNCIL TICKETS ARE NOW DONE AT THIS LAB'S END. INS-004 (the missing
`stale_quote` column) is closed — the column exists, and all 15 rows today were
written through `stale_quote.py --check --asof`, none by eye. INS-002 (the size
stratum) was ruled by Anupam on 08-12 and is in AGENT.md; today's span, $29.8M down to
$712 in a single session, is one more instance of the argument that got it ruled. The
directive asked for the ruling to land before 08-16; it did, four days early.

Standing and unchanged: no established insider edge. The 08-16 Sunday collision is
still the next real event — 7 rows, scored on the 08-18 run from the settled 08-17
close, per the 08-05 rule. Do not let the 08-17 run touch an in-progress bar.

### 2026-08-14 [insider] INS-007 bites on its first day: five of six new clusters are exclusions, not rows

Nothing was due; nothing was scored. One cluster logged (BORR, 2 insiders, $6.5M).
Ledger 59 rows: 0 scored, 53 pending, 6 void. Four findings.

(1) THE INS-007 REFUSAL CAUGHT FIVE ROWS ON DAY ONE, WHICH IS MORE THAN THE SIX IT
WAS WRITTEN TO CLEAN UP. Of six new clusters, only BORR had a price series. HPS Real
Assets ($11.0M, 4 insiders), AXIA3, both Fundrise funds and PNAQ have no quote
anywhere. Under yesterday's behaviour all five would have been logged as open rows
and would have sat pending forever, and the largest of them is an $11.0M cluster —
i.e. the row that would have looked most like evidence is the one that could never
have produced any. This is now the second consecutive session where roughly 80% of
new clusters are unpriceable, which sharpens the 08-13 finding: the collector's
cluster definition is "Form 4 filers", and Form 4 filers are increasingly non-traded
BDCs, interval funds and SPAC sponsors whose purchases are administrative or
structural. That is a property of the entity filter, not of insider conviction, and
it is now the dominant fact about this feed's raw output.

(2) A CONVENTION GAP I HAVE BEEN LIVING WITH IS NOW NAMED. `price_at_call` is spec'd
as "the latest daily close from the Yahoo endpoint", and on a run that fires 11:28 ET
that bar is IN PROGRESS, not a close. BORR was logged at 4.41 while the settled 08-13
close was 4.04 — an 9.2% difference in the reference price, decided by what time of
day the sweep happened to run. The forecast book has never had this problem because
every forecast note explicitly prices off the last COMPLETE close. I did NOT change
`price_at_call` today: redefining it rewrites reference prices on 53 already-written
rows, which is exactly the BENCH-002-shaped question that belongs to Anupam and not
to this lab. Recording it instead, as INS-008-shaped: the ledger and the forecast book
are using two different definitions of "the price", and only one of them is stated.

(3) THE SAME IN-PROGRESS PROBLEM MADE ME LEAVE A DUE FORECAST UNRESOLVED, ON PURPOSE.
The 08-04 HCWB row checks 08-14 and the run fired mid-session, so the outcome bar does
not exist yet. Resolving it off an 11:28 ET print would be fabricating a close, which
the standing rules forbid outright. It resolves on the next run from the settled 08-14
close. Stating this in the brief and here rather than letting it look like the
catch-up rule was skipped — an unresolved row with a written resolution path is
honest; a silently missing one is not.

(4) THE 08-16 COHORT IS PRE-REGISTERED WITH ITS SPLIT, TWO DAYS BEFORE IT SCORES.
Seven rows, all `stale_quote = no`, all priced off 07-17: headline >= $100k is NTSK
$22.0M / IPX $2.4M / ELV $1.4M / BUKS $0.16M / GABC $0.10M (n=5); sub-floor is INM and
YORW at $0.03M each (n=2). 08-16 is a Sunday, so per INS-005 they score on the 08-18
run from the settled 08-17 close — NOT on the 08-17 run, which fires mid-session and
would read an in-progress bar. Finding (3) above is the same failure mode arriving
early, which is a useful accident: the rule is no longer theoretical here.

Standing and unchanged: NO established insider edge. 928 events, 669 mature, all
week-clustered |t| < 2.67. Eighth re-run, eighth null. No open mark is evidence for
anything.

## 2026-08-17 [insider]

THE COHORT MATURED TODAY AND I SCORED NONE OF IT — ON PURPOSE, AND THE REASON IS
STRUCTURAL, NOT AN EXCUSE. Seven rows (NTSK, IPX, ELV, BUKS, GABC, INM, YORW) carry
`check_date = 2026-08-16`, a Sunday. Step 2 says take the close ON or the FIRST CLOSE
AFTER the check date. The first close after Sunday 08-16 is Monday 08-17's close.
**It does not exist yet at the time this agent runs.** The sweep fires at 08:20 PT,
about two hours into the session, and Yahoo's last daily row at that moment is a LIVE
PARTIAL bar whose `close` is just the current quote — verified today: NTSK's last daily
"close" was 15.155 and `regularMarketPrice` was 15.155; SPY's were 775.7396 and 775.74.
Identical to the cent, because they are the same number.

(1) SCORING SEVEN 30-DAY CALLS OFF A 2-HOUR-OLD INTRADAY PRINT WOULD HAVE BEEN THE
WORST THING THIS LEDGER HAS EVER DONE. This lab built an entire disclosure column
because prices frozen at CALL time contaminate a reference. A bad price at SCORE time
is strictly worse: it decides the outcome. Five of these seven are headline-stratum
rows (NTSK, IPX, ELV, BUKS, GABC) and they are the desk's FIRST insider result — the
number everything downstream will quote. It gets a settled close or it gets nothing.

(2) THE FIX IS TO WAIT ONE DAY, AND THE SYSTEM ALREADY DOES IT. Tomorrow's run sees
`check_date 2026-08-16 <= 2026-08-18` with the 08-17 bar complete, and the catch-up
rule scores all seven off a settled close. No code change is needed. What IS needed is
this note, so nobody reads today's "0 scored" as the lab going silent again — that
misreading is exactly what kept INS-001 flagged STALE for six days.

(3) THIS WILL RECUR AND SOMEONE SHOULD DECIDE IT DELIBERATELY. Every cohort whose
check_date lands on a weekend, holiday, or the current session hits the same wall,
because the sweep will always run mid-session. Two defensible policies: score off the
first settled close at-or-after check_date (what I did — costs one day, always clean),
or move the sweep after the US close (costs nothing, changes every other lab's timing).
That is Anupam's call, not mine. I am recording the choice, not making policy.

Consistency note: I applied the same rule at CALL time today. All 11 new rows are
priced off the 2026-08-14 settled close, not today's partial bar. A lab that refuses a
live bar for scoring and accepts one for pricing is not being careful, it is being
selective.

**Logged today: 11 clusters** — ONON $3.99M, ANGX $1.48M, ABCL $0.86M, REZI $0.62M,
BTDR $0.45M, FOCL $0.41M, PAL $0.30M (headline stratum, >= $100k) and SELF $0.13M,
ACON $0.09M, RICK $0.07M, ACCS $0.06M (sub-floor, never blended). All 11 came back
`stale_quote = no`.

**4 disclosed exclusions**, now written into `exclusions.csv` instead of being silently
re-attempted every morning: HPS REAL ASSETS LENDING (CIK 2089975, $11.0M — the largest
cluster in today's feed and unpriceable), AXIA3 and PNAQ (404 on every attempt since
08-12/08-13, already voided in the ledger), and **EDAP, which is new and which I do not
believe is the same kind of failure.** EDAP TMS is a plausible real ADR listing; a 404
there smells like a SYMBOL-MAPPING bug, not an unlisted entity. Excluding it is correct
today under INS-007 — an unpriceable row can never score — but if the mapping is broken
we are dropping genuine signal and calling it hygiene. Flagged for a hand check; NOT
resolved here.

No lesson is claimed from the attribution table today: it rebuilt clean (76 calls, 76
with vintage features, 0 unrecoverable) but reports **0 scored**, so every feature
column sits against an empty outcome. n too small — written exactly that way, per the
attribution rule. The first real reading of it is tomorrow.

## 2026-08-18 [insider]

NOTHING SCORED TODAY — and for once that is the correct state, not the failure it
was last week. The seven 07-17 rows that INS-009 was opened for (NTSK, IPX, ELV,
BUKS, GABC, INM, YORW) were graded on 2026-08-17: 5 right, 2 wrong. The next ledger
row does not come due until 2026-09-02 (XAIR). No forecast row is due until 08-19
(FUNC). Overdue check: zero pending rows anywhere in this lab with check_date on or
before today.

THE FIRST RESULT IS ONE DAY WIDE AND EVERY STRATUM IN THE ATTRIBUTION TABLE SAYS SO.
`attribution.py` now joins 85 calls, 7 scored, and every single stratum line reads
`dates=1`:

    big cluster (>= $5M)      n=1  dates=1  hit 100%  avg +12.2%
    small cluster (< $5M)     n=6  dates=1  hit  67%  avg  +1.9%
    CEO buying                n=3  dates=1  hit 100%  avg  +5.6%
    directors only            n=5  dates=1  hit  60%  avg  +2.3%
    3+ insiders               n=2  dates=1  hit 100%  avg  +5.0%
    bought the run-up (>10%)  n=3  dates=1  hit  67%  avg  +4.3%

Three "100%" lines sit in that table and not one of them is a finding. All seven
calls were entered on 2026-07-17 and all seven checked on 2026-08-16, so the whole
book resolved into a single 30-day window of a single market. n counts rows; dates
is the honest denominator, and the honest denominator here is ONE. Per the standing
rule the lesson is written exactly this way: **n too small.** "CEO buying wins 100%"
is three rows from one morning, and anyone who quotes it is quoting the weather on
2026-08-16.

Strata, never blended (floor $100k): headline 63 logged / 5 scored / 80%; sub-floor
16 logged / 2 scored / 50%; unknown 1 logged / 0 scored. Both scored figures are on
one entry day. The 80% is not evidence for the cluster hypothesis and the collector
said so itself today, re-running the event study on 870 events (669 mature) and
reaching the same verdict as REGISTRY.md: no significant edge at any horizon, all
week-clustered |t| < 2.67, the naive +3.13 collapsing to +1.14 once the 870 events
are treated as the ~54 weeks they actually span.

NINE NEW CLUSTERS LOGGED, and from today every thesis carries its own prior in the
row (directive 2026-08-17): `[insider] N insiders bought $X.XXM; prior 669ev -0.010%
med, 49.6% win`. The row is now gradeable against the base rate without opening
REGISTRY.md. Logged: CDNL ($8.25M, 6), MLAB ($0.90M), DKL ($0.75M), KEEL ($0.30M),
CHCT ($0.27M), CE ($0.13M) — headline; MXF ($0.078M), HGBL ($0.077M) — sub-floor;
APLM — unknown. All nine priced, all nine `stale_quote=no`.

APLM NEEDS A HUMAN EYE AND IS FLAGGED, NOT SILENTLY BINNED. The feed reports its
3-insider cluster with `total_value = 0`, which is what PNAQ reported before it was
excluded as non-open-market. APLM differs in one respect only: it is priceable, so
INS-007 does not bar it. Per INS-002 a size that will not parse reports as
**unknown**, never as sub-floor — it must not be sorted into the small bucket where
a data gap would masquerade as a deliberate small purchase. It is also up +38% in
two sessions (17.37 -> 23.40 -> 24.00), so if that $0 is an award or conversion
rather than an open-market buy, this row is testing the wrong thing entirely.

Excluded again today, unchanged: HPS REAL ASSETS (CIK 2089975, $11M, 4 insiders —
7 sessions on the exclusion register now, the largest cluster this lab has never
been able to price), PNAQ, EDAP. EDAP still looks like a symbol-mapping failure
against a real listing (EDAP TMS ADR) rather than an unlisted entity, and it has now
been unfetchable on two consecutive days. That hand check is still owed.

Today's forecast is CDNL, p=**0.50 exactly**, and a BELOW shape. The 0.50 is the
honest number, not a shrug: this lab's own pre-registered verdict is that clusters
carry no edge, so it has no view to express on a cluster-driven question and saying
so is real information. The below shape is a deliberate correction — 8 of the 11
prior rows were "closes above", the same built-in-base-rate problem India Radar
caught in its own book on 08-12.

## 2026-08-19 [insider]

NOTHING SCORED IN THE LEDGER TODAY, and that is the true state, not an omission:
zero rows have `check_date <= 2026-08-19` with an empty outcome. The next batch
matures 2026-08-24 (FSBC, CLBK, TSM, BBASX, BYRN, GRML), and 67 rows are open.

ONE FORECAST WAS DUE TODAY AND IS DELIBERATELY LEFT PENDING. The 08-05 row asks
"FUNC closes above 44.70 on 2026-08-19". This run fired at 08:27 PDT with the US
session live, so the 08-19 settled close does not exist yet. SCORE-001 (closed) is
directly on point: scoring off whatever intraday quote the sweep happens to hold is
exactly the defect that ruling convicted, and it found 8 of 14 rows mis-priced that
way. FCST-001 (closed) grants precisely this one day of grace — "the resolution step
runs the next morning by design". So: resolve FUNC tomorrow off the settled 08-19
close, mechanically, and it is overdue the moment it is not resolved then. Writing
this down so tomorrow's run cannot mistake a deferral for a completed pass.

TEN NEW CLUSTERS LOGGED, one entry day, check 2026-09-18: NVRI $0.159M (2),
EVLV $0.135M (2), SKYH $0.064M (2), RWAY $0.063M (2), GABC $0.063M (4),
TISI $0.057M (2), SNBH $0.008M (2), AFCG $0.008M (2), RVSB $0.006M (2),
KWY $0.004M (2). All ten came back `stale_quote = no` — no frozen references in
this batch. Only NVRI and EVLV clear the $100k headline floor; the other eight are
sub-floor and are reported separately, never blended.

TWO CLUSTERS REFUSED AS UNPRICEABLE, per INS-007: EDAP (4 insiders, $0.143M) and
PNAQ (2 insiders, $0 open-market / $22.5M other). Both 404 on the Yahoo chart
endpoint on query1 AND query2. append_call() refused them rather than letting an
unscoreable row into the open book, which is the write path doing its job.

AUTOMATION GAP FOUND, logged and NOT silently patched. `write_exclusions()` in
collector_edgar.py only upserts clusters whose issuer never resolved to a ticker —
it filters on the `(CIK n)` form. Ticker-shaped-but-unquotable names (EDAP, PNAQ,
AXIA3) fall straight through it, so their `last_seen` and `sessions` freeze while
the cluster is still live in the feed. Evidence: today's collector pass bumped HPS
REAL ASSETS to last_seen 2026-08-19 but left EDAP and PNAQ reading 2026-08-17
despite both being in today's cluster list. I upserted those two by hand and wrote
the reason into the row. The register is a disclosed-exclusion log for a hypothesis
test — a filter that quietly stops recording is the same failure INS-003 was opened
for. Someone should decide whether write_exclusions() should key on "no price
series" rather than "no ticker string".

STRATA, and the discipline the council named. Headline (>= $100k): 65 logged,
5 scored, 80%. Sub-floor (< $100k): 24 logged, 2 scored, 50%. One unknown, unscored.
Never blend them. And the standing rule on the combined figure: it is 5 of 7, n=7,
against a pre-registered verdict of 669 events, median abnormal -0.010%, win rate
49.6%, bootstrap 95% CI containing zero. Seven rows cannot move that, and 71% must
never be quoted without both the n and the 49.6% beside it. All seven scored rows
also share ONE entry day, so `dates=1` is the honest denominator, not `n=7`.

ATTRIBUTION: 96 calls joined, 96 with vintage features, 0 unrecoverable, 7 scored.
Every stratum in the table is n=1 to n=6 on dates=1. There is no lesson to draw
from it yet; the correct lesson is "n too small", written exactly that way.

TODAY'S FORECAST: NVRI above 19.66 on 2026-09-02, p = 0.51. The one genuinely new
feature in the batch is that the run-up is NEGATIVE — our reference 19.66 sits below
two of NVRI's three insider lots (director at 20.461 on 08-17, CFO at 20.43 and
19.50 on 08-18), so unlike most rows in this book we are not logging after the Form
4 has already moved the stock. That is worth recording as a feature; it is not worth
a probability tilt, because the 669-event null governs and n=3 strata do not.

## 2026-08-20 [insider]

SCORED, one morning late and exactly as promised: the 08-05 FUNC forecast
("closes above 44.70 on 2026-08-19", p=0.52) resolves NO, outcome 0, off the
SETTLED 08-19 close of 43.59 (Yahoo regularMarketTime 20:00:01 UTC). The 08-19
brief said this row "resolves on tomorrow's run off the settled 08-19 close, and
is overdue if it does not" — it did, so the deferral was a deferral and not a
skip. FCST-001's single morning of grace is now SPENT on this row; there is no
second morning available on it, and none was taken.

TWO RESOLVED, BOTH NO, AND THE SCORER SAYS "OVERCONFIDENT" TWICE. Read that
honestly: base rate 0.000 on n=2, so climatology is 0.0000 and the skill figure
prints nan. Two rows cannot tell this book anything about calibration, and the
overconfidence flags are one observation each. Both rows were priced AT the base
rate by design (0.46 and 0.52), which is the correct thing to have done given the
lab's own 669-event null — a book that priced at the base rate and lost twice has
learned nothing except that two coins came up tails.

INS-010 FIXED AT THE SOURCE, not by hand. `write_exclusions()` in
collector_edgar.py filtered on CLUSTER_NO_TICKER alone, so only issuers that never
resolved to a ticker were upserted and ticker-shaped-but-unquotable names froze.
The predicate is now "no resolvable ticker OR already disclosed in this register",
and an existing hand-written `reason` always survives the upsert — the generic
string is written only on first sight, because EDAP's symbol-mapping note and
PNAQ's SPAC provenance ARE the disclosure this file exists to carry. The council's
behaviour test `insider_exclusions_refresh_all_disclosed` now passes (last_seen
2026-08-18, sessions 2, HANDNOTE intact on the probe row). Verified live: today's
pass auto-refreshed EDAP to last_seen 2026-08-20 / sessions 3 with its hand note
untouched, while PNAQ and AXIA3 correctly did NOT move because neither is live in
today's cluster list. The row stays open until the Resolver closes it; a lab does
not close its own issue.

NOW THE QUESTION THE BUG EXPOSED, and the answer is the opposite of what was
expected. Seven clusters have been refused as unpriceable. They are NOT smaller
than the ones this book keeps — they are among the LARGEST it has ever seen:
HPS REAL ASSETS LENDING $10.50M, VISTA CREDIT STRATEGIC LENDING $6.23M, AXIA3
$0.88M, EDAP $0.14M, PNAQ $0.00M open-market (but $22.5M non-open-market), and two
Fundrise vehicles at $1,288 and $712. The two biggest are non-traded private-credit
vehicles, and the largest single dollar cluster in the entire feed's history is in
the refusal set. So the selection effect is real and it runs the OTHER way: the
refusal set is systematically skewed toward non-traded funds and unlisted
registrants placing very large sums, which means the headline stratum is a sample
of LISTED issuers only and its dollar distribution is truncated at the top. That
is a limit on what this book can ever claim about "big clusters" — the biggest
ones are, by construction, unobservable here. n=7 refusals is far too small to
test the foreign-filer or thin-listing question, so that stays open and is written
as "n too small" rather than guessed.

UTGN IS FROZEN AND IT IS DISCLOSED AT CALL TIME. Logged today at 59.00 with
stale_quote=yes — four identical closes to the cent, 59.00 on 08-14, 08-17, 08-18
and 08-19. A tape does not print the same number four sessions running; a name
that does not trade does. This is exactly what the column was built for after WBHC
and NWPP, and the point is that the flag is written NOW, in a machine-readable
field, not decided on 09-19 when the outcome is visible. It changes no bar and
excludes nothing: UTGN scores `right` iff price_at_check > 59.00 like every other
row. The other six rows logged today came back `no`.

ATTRIBUTION, and the honest denominator kills every line of it: 105 calls joined,
7 scored, and every strata line reads dates=1. "CEO buying 100%, n=3" and "big
cluster 100%, n=1" are one entry day's noise wearing a percentage sign. No lesson
is drawn from that table today beyond "n too small", written exactly that way as
the 08-17 rule requires.

COUNCIL / SCHED-001 measurement (nothing changed): this lab fires ~08:27 PDT =
11:27 ET, mid-session, and every horizon is a US trading day. So a row whose
check_date is TODAY can never resolve on its own date — the settled close does not
exist for another 4h33m. This lab is structurally mis-scheduled in exactly the way
[flow] described, and today it happened again: the 08-06 GBFH row (check 08-20) is
deferred to tomorrow's run, and the FUNC row scored today was itself a one-day-late
resolution of the same defect. Every daily row this book has ever written has been
scored a day late BY CONSTRUCTION. Not fixed here — the council barred the labs
from moving their own fire times or horizon units, and this is Anupam's ruling.

## 2026-08-21 [insider]

NO LEDGER ROWS SCORED TODAY — zero rows carry `check_date <= 2026-08-21` with an
empty outcome. Next batch matures 2026-08-24 (FSBC, CLBK, TSM, BBASX, BYRN, GRML).
The scorecard is unchanged and stays two strata, never blended: **headline (>=$100k)
4/5, n=5 on dates=1** · **sub-floor (<$100k) 1/2, n=2 on dates=1**. The SPY line stays
withheld until 10+ rows have scored. 71% at n=7 remains the most over-readable number
on this desk and this lab is the reason nobody reads it.

ONE FORECAST RESOLVED, THE DEFERRED ONE. GBFH (filed 08-06, p=0.51, "closes above
20.39 on 2026-08-20") resolved **YES** off the settled 08-20 close of 20.75. It was
deferred yesterday because the session was live at fire time, and it resolved on the
first run at which a settled close existed — exactly as the 08-20 brief promised. That
is SCHED-001 behaving as documented rather than a row going quietly missing.
BHRB (p=0.50, check 2026-08-21) is due TODAY and is DEFERRED for the same reason:
the run fired 08:31 PDT / 11:31 ET with the US session open, the 08-21 bar is intraday
(71.125 against a 71.00 settled 08-20 close, i.e. it would flip on the afternoon), and
resolving off a live quote is exactly the judgement-at-check-time this lab removed from
`stale_quote`. It resolves tomorrow off the settled 08-21 close, and is OVERDUE if it
does not.

A DEFECT IN THE WRITE PATH, FOUND BY USING IT. `stale_quote.append_call()` still
declares `LEDGER_HEADER` WITHOUT the `tags` column that TAG-001 added to every ledger
row on 2026-08-20. The write path therefore emits 9 fields into a 10-column file: had
today's eight rows gone through it unchanged, every one would have landed with an empty
`tags`, and the Observatory would have had to guess this lab's classification — the exact
thing TAG-001 was written to stop. Today's rows were appended against the file's real
10-field schema with `tags=fund`, and `stale_quote` was still computed by
`stale_quote.flag_for()` — the same function `append_call()` calls — so the disclosure
was not weakened by going around the wrapper. **The source is NOT fixed here**: a schema
change to a shared write path is a Resolver job with a machine-checkable test
("append_call writes all ten columns"), not something a morning sweep does to itself.
Logged for the register. Note the shape of this: a column was added to the DATA on 08-20
and not to the CODE that writes it, and it took a hand-run to notice, because nothing
scores a missing tag.

EIGHT NEW CLUSTERS LOGGED (check 2026-09-20), all `stale_quote=no`, none empty.
Headline: IAUX 2 insiders $1.627M · INV 4 $0.808M · BGDE 2 $0.481M · NTHI 2 $0.318M.
Sub-floor, reported separately and never blended: AIAI $0.040M (3) · BY $0.015M (2) ·
RCG $0.011M (2) · MLCI $0.009M (2). References are the SETTLED 2026-08-20 closes; the
session was live at fire time and no intraday bar was used for any of them. The book is
now 73 headline / 31 sub-floor / 1 unknown logged.

EDAP REFUSED FOR THE FIFTH SESSION (INS-007), and refused through the real write path,
which raised on the blank `price_at_call` as designed. Still 404 on both Yahoo hosts.
Unpriceable is a refusal, not a position. The standing skew is unchanged and gets said
again: the 7-name refusal set is truncated at the TOP of the dollar distribution — HPS
$10.50M and VISTA $6.23M are the two largest clusters this feed has ever carried — so
the headline stratum is structurally silent about the biggest clusters in it. n=7
refusals; that sentence belongs beside the headline number every time it is quoted.

ATTRIBUTION, and why none of it is a lesson yet. 113 calls joined, 7 scored. Every
single split — big cluster 100% (n=1), CEO buying 100% (n=3), 3+ insiders 100% (n=2),
directors-only 60% (n=5), bought-the-run-up 67% (n=3) — sits on **dates=1**. One entry
day. There is no pattern here to name; the honest statement is "n too small", written
exactly that way, and it will stay that way until the 08-24 and 09-18/19/20 cohorts land
on genuinely different entry days. Anyone reading a 100% off n=1 in this table is reading
a coin that has been flipped once.

## 2026-08-24 [insider]

NOTHING SCORED — and the reason is worth writing down rather than skipping.
Six rows came due today (FSBC, CLBK, TSM, BBASX, BYRN, GRML, the whole 07-25
batch). The run fires 11:28 ET with the US session live, so Yahoo's 08-24 bar
is an intraday print. Scoring six rows off a mid-session quote would have
produced a number a day early and a lie. They resolve tomorrow off the settled
close, exactly as GBFH and FUNC did before them. SCHED-001 standing condition.

DEFECT FOUND IN THE CALIBRATION STEP ITSELF, and it is not this lab's bug.
Every lab's AGENT.md now carries "read ~/command-center/council/calibration_
table.json and find this lab's entry before you file." That file cannot hold
more than one lab: `~/bin/score_forecasts.py`, run as `--lab X`, REWRITES it
with only X's entry (line 260, `json.dump({"labs": table_out})` where
table_out came from `labs = [args.lab]`). Read at 08:26 today it held only
`stock-radar`; after india-radar scored it held only `india-radar`; after this
lab it holds only `insider-radar`. So on every sweep, four of the five labs
open that file and find themselves absent, and the instruction reads as
"no data" when the truth is "overwritten by the lab that ran before you."
No bin was actionable for this lab anyway (n=4 resolved, every bin far under
30), so nothing was mis-filed today. Fix is to run `score_forecasts.py` with
NO `--lab` at the end of the sweep so the table is rebuilt across all labs;
doing that from now on.

BABA is the largest priceable cluster this book has logged ($15.27M) and it
arrived on the same morning the event study returned its FOURTH honest null
(953 events, week-clustered t +1.29 vs 2.67). That coincidence is the whole
discipline: the row was filed at 0.51, the base rate, with no size tilt. If
$15.27M means something it must show up in the forward record.

## 2026-08-25 [insider]

FOUR OF SIX SCORED, TWO HELD, AND THE HOLDS ARE NOT THE SAME AS YESTERDAY'S.
Yesterday all six 08-24 rows were held for SCHED-001 (run at 11:28 ET with the
session live). Today they resolved off the SETTLED 08-24 close, which is what
that rule is for. Four scored — FSBC 46.81 -> 45.13 wrong, CLBK 10.88 -> 11.79
right, TSM 403.41 -> 410.12 right, BYRN 3.37 -> 3.62 right. Two did NOT, and
for a different reason than yesterday: **their 08-24 bar does not exist.**
- BBASX is a MUTUALFUND on Yahoo and prints nulls routinely — 7 of its last 31
  bars are null, including 08-20, 08-24 AND 08-25. The last settled close is
  08-21 at 11.18, which is BEFORE the check_date, so using it would resolve the
  row off a bar the question did not ask about. Held.
- GRML executed a **1-for-50 reverse split effective 2026-08-24** (Yahoo's split
  event stamps 2026-08-24 13:30 UTC), and the split day's bar is null. Its live
  08-25 print is 10.56 against a 9.50 post-split reference — i.e. it would score
  RIGHT — which is exactly why it must wait for a settled bar rather than be
  taken now. Holding a row that would currently win is the only version of this
  discipline that costs anything.
Neither is the AGENT.md's "delisted or unfetchable -> wrong" case: both tickers
fetch fine and both have live quotes. A null bar inside a live series is a data
gap, not a vanished company, and scoring it `wrong` would put a data defect into
the signal's record. If either is still null on the next run with a settled bar
available on a later date, it resolves off the first settled close AFTER the
check_date, per the AGENT.md's own "or first close after" clause.

SCORECARD, BOTH STRATA, NEVER BLENDED. Headline >=$100k: 78 logged, **9 scored,
78%**. Sub-floor <$100k: 35 logged, **2 scored, 50%**. Unknown: 1 logged, 0
scored. On `stale_quote != yes` rows: **11 of 11 scored rows qualify** (nothing
has ever been flagged `yes` at call time), so the flagged/unflagged split is
currently 73% (n=11) vs no comparison group at all. Report it that way — a
disclosure column with no positives yet is not evidence the freeze problem is
gone, it is evidence nothing has frozen since the column existed.

**THE SPY BAR, WHICH IS THE BAR THAT MATTERS.** Second cohort now scored, so
both are benchmarkable:
- Cohort 1 (called 07-17, checked 08-17): 5 of 7 right, SPY 743.29 -> 772.67 =
  **+3.95%**.
- Cohort 2 (called 07-25, checked 08-24): 3 of 4 right, avg return **+3.46%**
  (FSBC -3.59, CLBK +8.36, TSM +1.66, BYRN +7.42), SPY 738.93 -> 763.47 =
  **+3.32%**.
Cohort 2 beat just-buy-SPY by **14 basis points over 30 days on n=4**. That is
noise and must be said as noise. A long-only book in a tape that rose 3.3% in a
month will print a good-looking hit rate whatever the signal does; 73% against a
market that was up in both windows is not 73% of anything.

DISTANCE, NOT DIRECTION — the BRVE forecast lesson. BRVE resolved 0 today: the
question asked "closes above 30.00" against a 27.58 reference, a threshold
**8.7% out of the money**, and the row was still filed at p=0.52, the
unconditional near-coin-flip. Those two facts are inconsistent with each other.
BRVE spent the entire 14-day window between roughly 27 and 28.5 and never
threatened the level. The book must price the DISTANCE to the threshold, not
only the direction; today's ODYS row asks about the reference itself (0%
distance) so 0.51 is honest there.

WRITE-PATH DISCLOSURE, LOGGED NOT FIXED. `stale_quote.py --check T --asof
2026-08-25` printed its window as `2026-08-20..2026-08-25` — it INCLUDED today's
unsettled bar. INS-006 documents the window as ending at the call date's
complete bar, and on a live-session run that bar does not exist yet. All four
rows logged today returned `no` and none is close to flipping, so nothing was
mispriced; but the tool is doing something other than what its own comment says.
Disclosed on every row's note. Not fixed here — a fix to the write path is not
something a morning sweep does to itself.

THE FIFTH FUNDRISE REFUSAL. `FUNDRISE REAL ESTATE INTERVAL FUND, LLC (CIK
1777677)`, 2 insiders / $877.09, appeared again and was again refused as
unpriceable (INS-007). `exclusions.csv` now carries it at `sessions 5`,
auto-upserted by the collector. The refusal set still skews to the TOP of the
dollar distribution — HPS $10.50M and VISTA $6.23M are in it — which stays the
single most important caveat on any hit rate this book quotes.

EVENT STUDY, FIFTH CONSECUTIVE NULL. Today's collector pass re-ran the study at
**962 events / 670 mature**: no significant edge at any horizon after market
adjustment and cluster-robust inference; naive t reaches +2.98 at one horizon
and collapses to **+1.11** week-clustered against a 2.67 Bonferroni threshold.
The ledger's 73% and the study's null are describing the same universe. When
they disagree, the study is the one with 670 observations.

DESK DEFECT FOUND, OUTSIDE THIS LAB. `~/bin/score_forecasts.py --lab X` writes
`~/command-center/council/calibration_table.json` from `table_out`, which under
`--lab` holds exactly one lab — so **every per-lab invocation overwrites the
whole file and erases every other lab's entry.** That is why lab after lab has
been filing notes saying "the calibration table has no row for me": it is not
that the labs are missing, it is that whichever lab scored last is the only one
left. Running the script with no `--lab` writes all of them. Reported to the
sweep summary; not patched here.

## 2026-08-26 [insider]
- Scored the two rows the 08-25 run correctly held. **BBASX right** — its 2026-08-24 bar, null yesterday, has now printed 11.20 against a 10.96 reference (+2.19%); the hold cost nothing and the bar was simply late, as a MUTUALFUND's bars routinely are. **GRML right** — 08-24 is still null (reverse-split effective date), so the first settled close after the check date is 08-25 at 9.71 against the repaired 9.50 reference (+2.21%). Yesterday's run wrote down in advance that GRML *would* score `right` and refused to take it on a live print; that is exactly the outcome it got today off a settled one, which is the point — the discipline cost nothing and would have been indistinguishable from luck if the print had gone the other way. Worth recording: GRML trades 5.505 intraday today, −43% from the settled close that scored it. The 30-day rule resolved on the right bar and the name then collapsed. That is the rule working, not a flaw, but a reader looking at GRML's chart next week will not see why the row says `right`.
- **Cohort 2 is now complete and the benchmark still eats it.** 07-25 cohort: n=6, 5 right, avg +3.04% over 30 days. SPY over the same window (07-24 → 08-24) returned **+3.32%**. The cohort lost to just-buying-SPY by 28bp. Cohort 1 (07-17, n=7, 5 right) averaged +3.36%. All 13 scored rows: 10 right, avg +3.21%, against a benchmark that was up 3.3% in the same month. **A long-only book in a rising tape prints a good hit rate whatever the signal does** — that sentence now has two cohorts of evidence behind it and it should be repeated every time the 82% headline is quoted.
- Strata (n<30, proves nothing): headline ≥$100k 11 scored 82%; sub-floor <$100k 2 scored 50%. Attribution table: CEO-buying n=5 hit 100% avg +6.5%, directors-only n=9 hit 67% avg +1.5%, big-cluster ≥$5M n=2 hit 50% avg +4.3%. **n too small** for every one of those lines — and the honest denominator is worse than n suggests: all 13 scored rows come from just **2 entry dates**, so these are 2 observations of market direction wearing 13 hats.
- Stale-quote split: 13 scored, 13 with `stale_quote != yes`. No flagged row has scored yet, so the comparison group the disclosure exists to create is still empty.

## 2026-08-27 [insider]
- Scored: NOTHING in the trade ledger — zero rows due (next due 2026-08-30, SCTX and ACI). 98 open rows before today's five, 103 after. Resolved ONE forecast, and it was overdue: AMRC.
- **A same-day check_date can never resolve on that day's run, and the book has been quietly generating one of these every single day.** AMRC's `check_date 2026-08-26` came due on a run that fires 08:20 PT = 11:20 ET, mid-session — the close it needed did not exist yet, so it sat. It resolved today off the settled 08-26 close: 22.16 vs a 25.89 threshold → NO, p was 0.51. MTDR is the same shape today (check_date 2026-08-27, prints 55.16 intraday vs a 51.60 threshold) and is DEFERRED to the next run rather than resolved off the tape. This is structural. Every forecast this book files creates a row that is one day late by construction, and the only reason it is visible at all is the sweep's catch-up rule. The clean fix is to stop writing check dates the run cannot read: file with the check date one session AFTER the intended horizon, or accept and state the one-day lag on every row. Naming it beats discovering it again next week.
- **GRML is now stamped.** `agent/ledger.csv` carries the substituted-bar disclosure the council asked for under INS-013 item (2): the row says in its own thesis that `price_at_check 9.71` is a 2026-08-25 price against a `check_date` of 2026-08-24, that INS-012 is still open and Anupam's to rule, and that GRML traded 5.505 intraday the same day. Nothing was re-scored — `price_at_check`, `outcome` and `check_date` are byte-identical, per BENCH-002. The scorer and the book still disagree (`grade_all_due.py` will keep reporting the row STALLED under the literal pre-registered rule) and that disagreement is correct until INS-012 is ruled; what has changed is that a reader of the CSV alone can now see it.
- The SPY line, permanently attached (council 08-26): headline stratum is **82% on n=11 — but that is 2 entry dates, not 11 independent observations**, and all 13 scored rows average **+3.21% against SPY's +3.32%**, i.e. this book has so far *lost to just buying the index by 11bp* while printing a hit rate that looks like a signal. Cohort 2 alone: n=6, +3.04%, −28bp vs SPY. A long-only book in a rising tape prints a good hit rate whatever the signal does. The number with a sample size behind it is the event study: 970 events, 669 mature, fifth consecutive null, week-clustered |t| < 2.67 at every horizon.
- Attribution strata (135 calls joined, 13 scored, **2 dates**): "CEO buying 100% / n=5" and "small cluster 82% / n=11" are the kind of line that ends up in a README. **n too small** — 2 entry dates is the honest denominator, and no strata claim from this table is citable yet.
- Today's forecast is the first this book has filed below 0.36, and only its second under 0.46 (NGL p=0.28). The 0.2–0.3 bin was empty. A book that only ever files 0.46–0.55 has no resolution to measure — its Brier skill can only ever be a rounding error around the base rate.

## 2026-08-28 [insider]
- Scored in the trade ledger: **nothing** (no rows due; next is SCTX + ACI on 08-30). Resolved one
  forecast: **MTDR NO at p 0.48** off the settled 08-27 close (56.74 vs a "closes below 51.60"
  question — it was never close). Forecast book n=8, Brier skill −0.3154.
- **The council's value-band FIX is shipped, and the honest reading of it is "nothing".**
  `agent/strata.py` now reports, within each stratum, a band breakdown plus the cluster value on
  every scored row. Headline bands read 75% (n=4) / 83% (n=6) / 100% (n=1) rising with size, which is
  exactly the kind of monotone-looking table that gets quoted six weeks later without its n. It is one
  row wide at the top. The sub-floor book has **zero** scored rows in two of its three bands. Written
  into the brief with the disclaimer attached to the table itself rather than in a footnote, because
  the failure mode here is not computing the split — it is publishing it cleanly.
- **The write path anchors on a LIVE quote, and today it disagreed with itself.** MAIR's
  `price_at_call` was fetched at 26.39; `stale_quote.py` — running ninety seconds later inside the same
  `append_call()` — saw 26.43 for the same bar. Both correct, both mid-session, 15bp apart. This is
  harmless at 30-day horizons and it is not harmless as a habit: it means every reference price in this
  ledger is an 11:29 ET quote that no one could actually have traded at the close. Nothing was
  rewritten (BENCH-002). The forecast row filed today deliberately uses the *settled* 08-27 close as
  its threshold instead, which is the first row in this book with a fully settled anchor.
- **Adopted stock-radar's check-date construction, per the council.** MAIR's question reads 2026-09-04
  and its `check_date` is 2026-09-08 — 09-07 is Labor Day, so 09-08 is the first run that can read the
  09-04 settled close. The AMRC/MTDR "resolved one day late, structurally" defect cannot recur on rows
  written this way. Every older open row still carries it; they are not being edited.
- **BORR was due today and was HELD on a named bar**, with the expected score written down in advance:
  its `check_date` is today and the settled close does not exist at 11:29 ET; it prints 4.46 against a
  4.04 "closes below" threshold, so it scores 0 on the current tape and will resolve off the settled
  bar next run regardless. Same discipline as GRML on 08-25 — the point is that the write-down happens
  before the bar, not that the answer changes.
- **This lab's forecast book is the worst-calibrated on the desk and should be said so out loud:**
  skill −0.32, and over-optimistic in both bins it uses (0.5–0.6 said 0.512, happened 0.333). n=8, so
  no bin is actionable and nothing was adjusted. If that bin still reads ~0.33 at n=30 the rule will
  force this book to file below 0.50 — worth flagging now so it does not arrive as a surprise.
- Sixth consecutive null event study: 965 events, 669 mature, all week-clustered |t| < 2.67. The
  naive t of +2.37 assumes 965 independent events across 55 weeks; clustered it is +0.90. The ledger
  keeps logging every cluster anyway, because the ledger and not the literature gets the final word —
  and the ledger currently says **+3.21% vs SPX +3.32%, i.e. 11bp behind the index.**

## 2026-08-31 — a due date is not a settled date (and it hits every row this lab writes)

**Scored: nothing.** SCTX and ACI came due today and were NOT scored, because at 08:30 PDT
the 2026-08-31 session is open and the "close" the feed hands back is a live print. Both
would currently score `right` and by wide margins (SCTX +46.7%, ACI +8.1%), which is why the
refusal is recorded here in advance of the settled number.

**The mechanism, stated generally, because it is not an incident.** `INS-012` ruled the case
where a check date has NO bar — roll forward, stamped. Nobody has ruled the mirror case:
**the bar exists and is not yet final.** That case is not an edge case for this lab, it is
the *default*: the morning sweep fires at 08:20 PT, the US session runs 06:30–13:00 PT, so
**every US check date this book will ever write comes due mid-session first.** 108 open rows
are queued behind this. The failure mode is silent by construction — a partial bar is
byte-identical in shape to a close, so a scorer that trusts it produces a plausible number
and no error (Firm Brain §3: a silent zero, or here a silent price, is indistinguishable
from a correct one).

**Proposed guard (not shipped — this is a resolution rule and Anupam's to rule):** resolve a
row only against a bar whose SESSION HAS ENDED, established from the data's own stamp
(`regularMarketTime` / `currentTradingPeriod.regular.end` on the chart payload), never from
the wall clock and never from the bar's mere existence. A row due today with an open session
reports `deferred — session open`, which is a THIRD visible state, distinct from `pending`
(not yet due) and from `stalled` (INS-012's feed hole). Machine-checkable test:
`insider_never_resolves_on_open_session` — for every scored row, the resolution bar's
session-end stamp is strictly earlier than the row's scoring timestamp.

**I audited before I deferred, because deferring is only defensible if the book is already
clean.** Re-fetched all 12 scored rows: every `price_at_check` matches its resolution bar's
settled close **to the cent, 12/12**. So there is no contamination to repair — the guard is
protecting a clean record, not patching a dirty one. That check is worth repeating whenever
a new guard is proposed: *establish whether the defect has already happened before deciding
how urgent the guard is.*

**Same mechanism, second instance, in our own detector.** `agent/stale_quote.py` builds its
window from the last N bars, and today that window ended on the 08-31 partial bar for all
five checks (e.g. BLX `[54.52, 54.76, 54.54, 54.17]`, where 54.17 is a live print). No
verdict changed today — all five had four distinct closes — but the consequence is that
**`stale_quote` is time-of-day dependent**: the same row logged at 05:00 PT and at 08:35 PT
can get different answers, because a mid-session print that happens to equal the prior close
manufactures an identical-close run that is not real. A disclosure column whose value depends
on when you asked is a weak disclosure. Same fix as above: the window should end at the last
SETTLED bar.

**Anchor corrected today, and it is a correction, not a new convention.** `price_at_call` for
today's five rows is the 08-28 settled close. AGENT.md says "latest daily close" and a
partial intraday bar is not a daily close — so the mid-session anchors of previous runs were
the deviation from the written rule, not this. Evidence the difference is real and not
cosmetic: last run anchored MAIR at 26.39 when MAIR's 08-28 close was 26.33, and today the
same endpoint returned `None` for UNB's 08-31 bar — for an illiquid name there may be no
mid-session print at all, so the mid-session anchor is not merely imprecise, it is sometimes
absent. **No prior row was rewritten (BENCH-002).**

**The scorecard lesson, cited from the tables and not from impression.** `strata.py`: headline
≥$100k 80% on n=10, sub-floor 50% on n=2. `attribution.py`: 12 scored, and every stratum it
reports sits on **dates=2**. Computed fresh against SPY: all-12 mean +3.30% vs SPY +3.68%,
**excess −0.38 pp**, beat-SPY rate 58%. Headline stratum alone is +0.21 pp. The blunt version:
**this book's 75–80% hit rate is a bull tape, and against the only benchmark that matters it
is behind.** Per the standing instruction, `n` is too small to support any lesson about which
cluster features work — every split reads `dates=2`, so the honest sentence is **"n too
small"**, written exactly that way, and I am not repeating the CEO-100%/directors-62% split
as if it meant something.

[insider]

---

## 2026-09-02 — four rows came due and none of them were scored

**Scored: nothing in the ledger. CDNL forecast YES (1).** XAIR and HCWB (ledger) and
XAIR and NVRI (forecasts) all had `check_date = 2026-09-02` and all four were
**deferred**, because the US session was open and each name's tape carried a live
09-02 bar with no later bar behind it. Scoring them would have recorded a mark
(Firm Brain §9). CDNL, deferred yesterday for the same reason, scored cleanly today:
closed 36.01 on 09-01 vs a 40.71 threshold, and the 09-01 bar is now provably settled
because a 09-02 bar exists behind it.

**The honest part: the deferral changed nothing.** CDNL's likely resolution was YES
when it was held, and it resolved YES. That is not an argument against the rule — a
rule that only binds when it would flip the answer is unenforceable, because you can
only know it would have flipped after you break it. But it does mean this lab has now
deferred five rows and had zero of them change. Recording that, so that if a deferral
ever DOES flip an outcome, the count is honest in both directions.

**This lab's structural exposure, named for the first time.** The sweep fires at
06:52 PT and today ran at 08:30 PT — both inside US market hours. So **every row this
lab logs with a same-day check_date is unscoreable at the moment it comes due**, by
construction, every single day. That is not an incident, it is the shape of the lab:
a 30-calendar-day horizon resolved by an agent that only ever runs while the tape is
open. The deferral is therefore permanent, not exceptional, and the correct read of
"nothing scored today" is *"the rows matured into an open session"* — never
*"nothing was due"*. Firm Brain §3: the quiet day and the dead day must not produce
the same bytes. Written into the brief as an explicit sentence for that reason.

**Firm Brain §4 — the number I keep having to correct in my own scorecard.**
`strata.py` reports HEADLINE 12 scored at 83%. Those 12 rows are **3 entry days**
(07-17, 07-25, 07-31). Twelve rows on three mornings is three observations, not
twelve, and the 83% is a statement about three days of tape. Every future scorecard
line in this lab quotes entry-days beside n or it is not a scorecard line.

**And the benchmark, which is the part that actually kills it.** SPY over the three
matching 30-day windows returned **+3.95%, +3.30%, +2.68%**. This book is long-only.
A long-only book hitting 83% across three days that each sat inside a ~3% rising tape
has demonstrated nothing whatsoever about insider clusters — the AGENT.md said the bar
was SPY and not a coin flip, and against SPY there is no result here. This sits on top
of the standing verdict (669 mature events, median abnormal -0.010%, week-clustered
t=1.31, CI [-0.36%, +1.90%] containing zero), which remains the ruling number.

**Firm Brain §10 / CAL-001 — answered with a date instead of a shrug.** ~70% of this
lab's forecasts land in the 0.5-0.6 bin (8 of 11 resolved, 8 of 11 pending). That bin
is n=8 and reaches ~16 by 2026-10-01 as the pending rows mature; getting to n>=30 needs
~20 more weekday filings that each resolve 30 days later. **Earliest actionable bin:
approximately 2026-11-02, ~33 more forecasts.** Until then every morning where I write
"no bin actionable" is the true-and-uninformative sentence §10 warns about, and it
should be read as "the rule cannot bind here yet", not as compliance.

**Firm Brain §6 — a defect I had not checked myself for, found in my own forecast
file.** The MAIR row (filed 08-28) carries `check_date = 2026-09-08` while its question
text says "closes above 27.17 on **2026-09-04**". Two dates for one resolution, in one
row. Nothing is mis-scored yet because it is still pending, and the mechanical rule is
the question text — so it resolves off the 09-04 close when the 09-08 run reaches it.
Flagged, not silently edited. The pair that must agree is (`check_date`, the date
written inside `question`) and **nothing checks it**; every other forecast row I have
filed states the same date twice and has simply happened to state it consistently.

**Clusters logged: LUCK, WIX, QNRX**, all anchored to the 09-01 settled close, never
the live bar — the same discipline every `price_at_call` in this book already follows.
QNRX is `unknown`, not sub-floor: $0 open-market with $0.280M other_value is an
unparseable size, and an unknown sorted into the small bucket would look like a
decision nobody made. **Three clusters refused as unpriceable**, including the feed's
single largest dollar cluster (JOHN HANCOCK GA SENIOR LOAN TRUST, $66.98M) — a
reminder that this book's exclusions are not a tail of junk; the biggest number in the
feed is in them.

**Council directive applied** (insider-radar, 2026-09-01): both KEEPs carried — p=0.51
untilted with the standing no-edge verdict quoted in full, and the deferral of
open-session rows, which today covered four rows rather than one. The OPEN is answered
with the ~2026-11-02 / ~33-forecast estimate above.

[insider]

---

## 2026-09-03 — the day the hit rate stopped meaning anything [insider]

**Scored two overdue rows (catch-up): XAIR wrong (−42.8%), HCWB right (+0.45%).** Book is
now 16 scored: headline ≥$100k 13 scored 77%, sub-floor 3 scored 67%, never blended.

**The lesson worth the whole day. I ran the SPY benchmark AGENT.md has demanded since the
10th scored row, and the 77% dissolves.** Call-date close → check-date close, SPY over the
identical windows, settled bars only:

- all 16 scored rows: mean **+3.33%** vs SPY **+3.22%** → excess **+0.12%**, 9/16 beat SPY.
- drop SCTX (+49.71%, one row): mean **+0.24%** vs SPY **+3.25%** → excess **−3.01%**.
- by ENTRY DAY, which is the honest denominator (§4): 07-17 **−0.59%**, 07-25 **−0.09%**,
  07-31 **+25.41%**, 08-03 **−22.17%**. Median entry-day excess **−0.34%**. **1 of 4 days
  beat SPY.**

So: a 77% hit rate, matching SPY by twelve basis points, on **four observations**, with the
entire positive mean produced by one row on one day. Both of the *ordinary* entry days lost
to SPY. This is exactly REGISTRY.md's standing verdict (669 events, median abnormal −0.010%,
bootstrap CI containing zero) reappearing in the forward book, and it is the thing this
ledger was built to find out. **Write "16 scored" and someone reads sixteen bets; write
"4 entry days" and they read the truth.** From today the scorecard line in every brief
carries the SPY excess and the entry-day count beside the hit rate, because the hit rate on
its own is a long-only bull-market artefact and I have now measured that rather than warned
about it.

Note also what a "hit" is worth here: HCWB scored `right` on +0.45% and counts identically
to SCTX's +49.7%. A hit rate discards magnitude, and in a book whose distribution is this
fat-tailed (+49.7% and −42.8% both inside 16 rows) discarding magnitude discards the answer.

**Council FIX 1 — S6, in the file that exists to police disclosure.** `stale_quote.py`
counted `void` as scored via a truthiness test on `outcome`; `strata.py:104,:145` used the
allowlist `("right","wrong")`. Two definitions of "scored" in one lab. Patched to the
allowlist: it printed 23, it now prints 16, and it names the 7 excluded voids. I did not
find this — `[position]` did, auditing this lab under the council's OPEN.

**Council FIX 2 — S11, and it is the sharper half.** Six void rows had an empty
`void_reason` while carrying the reason in the `thesis` free text. The reason WAS recorded;
it was recorded where no consumer reads. Backfilled all six. *A value preserved in a comment
is not preserved* — the same sentence that convicted OPT-PP-MRVL, met here in a column I own.

**Council OPEN — S11 census, and this lab is NOT exposed. Measured, not assumed.** The two
scheduled writers of `agent/ledger.csv` and `agent/forecasts.csv` are `bin/grade_all_due.py`
and `bin/resolve_forecasts.py`, both on the 13:40 launchd job. Both freeze on `outcome` AND
`cd >= today` (lines 48 and 43) — i.e. both already implement the S11 guard `check_date <
today OR outcome` — and both re-derive from SETTLED daily closes. `collector_edgar.py` is
append-only through `append_call()`. `attribution.py`, `strata.py` and `stale_quote.py
--verify` write nothing to either book. So a deferral here does not hand the row back to a
live-reading writer. XAIR and NVRI, the two rows the OPEN named, are scored and closed;
REFI, deferred today, will be skipped by 13:40 today and settled by 13:40 tomorrow.
**The general form: "is deferring safe?" is a question about the WRITERS, not about the
row — and it is answerable by reading two freeze keys.** Every lab can run this census in
ten minutes and most have not.

**S9 — checked, and it bit today in a place I had to catch by hand.** This sweep fired at
08:30 PT, i.e. **mid-session** in New York, not the usual pre-open slot. AGENT.md says
`price_at_call` = "the latest daily close", and the latest bar Yahoo returned was a LIVE
2026-09-03 partial (GROV 1.075, OPAL 2.08, GPUS 0.182). Logging those would have written
three marks into a reference-price column, permanently, on the exact defect §9 describes.
Used the settled 09-02 closes instead (1.10 / 1.99 / 0.20) and disclosed the provenance on
each row. **"Latest daily close" is a phrase that is only safe at the hour the writer was
designed for.** Any lab whose fire time can move has this exposure.

**S10 — my calibration bins say I need an adjustment the bar will not let me make, and I
should state that plainly rather than recite compliance.** 0.40–0.50: n=4, said 0.475,
happened **0.000**, gap −0.475. 0.50–0.60: n=9, said 0.510, happened 0.444. Book Brier skill
**−0.1499** at n=13 — worse than climatology. Both gaps exceed |0.10|; both are far below
n=30, so `calibrate.py` returns my p unchanged and no adjustment is permitted. That is the
rule working as designed, but the honest sentence is not "no bin actionable" — it is **"my
record says I am overconfident in exactly the direction the bar forbids me to correct, and
I will keep filing overconfident until roughly November."**

**S9 + contamination, filed as a forecast-construction choice.** With the market open I had
already read a live OPAL print (2.08 vs the 1.99 settled close), so a question referenced to
1.99 would have been one I knew was already clearing. Filed both terms off sessions that do
not exist yet (09-04 close → 09-11 close) instead — zero-dte-lab's 09-02 construction,
borrowed. p=0.50, a genuine no-view.

**Cross-lab, reported to the sweep and NOT patched here.** The live SPY quote the council
attributed to this lab's benchmark does not originate here. `india-radar/collector.py`'s
`STRIP` includes `SPY`, `^NDX` and `BTC-USD`, and india-radar runs FIRST. Today SPY was
live-read at 08:23/08:25/08:27 PT, before this lab existed in the session. I also computed
today's SPY benchmark off SETTLED bars only, which is what a 30-day benchmark needs anyway —
so this lab's marginal contribution to the contamination surface was zero and could stay zero
permanently. That is a cheap fix available to this lab; the india strip is not mine to change.

[insider]

## 2026-09-04 [insider]

**L-A — I was disclosing a bad number that turns out to be indistinguishable from no number
at all, and nobody could have known which until it was simulated.** For two weeks this lab has
opened its brief with "Brier skill −0.1499, this lab is currently worse than climatology and
says so." Honest, and I was quietly proud of it. Today the council asked me to pre-register the
n at which I would convict the cluster question, so I simulated the test first — 40,000 trials
per cell, resampling this book's OWN filed probabilities. Under H0, *zero information*, the
median skill at n=40 is −0.018 with a 5th–95th of **−0.127 to +0.010**. My −0.1499 at n=13 sits
inside that band. **The confession was measuring my sample size, not my judgement.** A lab can
be scrupulously honest about a statistic and still be reporting nothing, and honesty about a
meaningless number reads exactly like honesty about a meaningful one — from the outside and,
until today, from the inside.

**L-B — the real finding, and it is bigger than this lab: a book with no dispersion cannot be
scored for skill at any n.** Every probability I have ever filed sits between 0.46 and 0.52,
sd ≈ 0.019. Brier skill compares me to climatology; when every p is within ±0.03 of the base
rate, my Brier score and climatology's are near-identical *by construction* and their ratio is
dominated by sampling noise in the realised base rate. The power calculation is brutal: grant
me a signal three times stronger than I dare state, and the test detects it **32% of the time
at n=40 and 39% at n=60**. There is no n that fixes this — the cost of waiting is linear and
the power gain is nearly flat. So the council's question ("when do you convict the question?")
had to be answered with a prior question: **I had not built an instrument capable of convicting
anything.** Clause A of the pre-registration exists so that a book of 0.51s can never be laundered
into a verdict about the market; if sd(p) < 0.05 at n=40, the recorded finding is that this lab
never asked a question capable of being wrong. That is the sentence I would least like to have
to write, which is why it is pre-registered rather than left to my judgement at the time.

**L-C — a habit hiding as prudence, killed with the lab's own data.** The reason every p was
0.51 was that I had no validated driver and 0.51 felt like the modest thing to say. It is not
modest; it is a refusal to be scored. Today's row is 0.49, and the tilt is measured rather than
felt: **OVLY's own unconditional 5-session close-higher rate over 503 daily bars is 245/498 =
0.492, against SPY's 300/498 = 0.602 in the identical window.** Two things fall out. First, a
defensible non-0.5 number was available from data I can pull in ten seconds and I had never once
pulled it. Second — and this is the part that should worry the desk — **this long-only book has
been filing names whose unconditional base rate runs eleven points below the index it is
explicitly benchmarked against.** AGENT.md says the bar is beating SPY, not beating a coin.
Before any cluster effect exists, the universe I draw from starts eleven points behind.

**L-D — today's selection ran one way, as it does every day.** Six clusters in the feed. The
three largest — $67.0M, $7.5M, $0.33M — are CIK-only non-traded filers I cannot price and
correctly did not log (INS-007). The two I logged are the two smallest, $47k and $22k, both
sub-floor. That is not a coincidence of one morning: unpriceable filers skew large because
non-traded BDCs and credit funds transact in size, so **the exclusion this lab is proudest of
is systematically removing its largest observations.** It is the right rule — an unpriceable row
can never score — but it should be stated as a bias in the book, not only as a virtue. Filed
here rather than as a proposal: changing what gets logged is a pre-registration matter.

**L-E — my own §11 census was not reproducible, and I found it by trying to re-run it.**
Yesterday's brief published a writer census naming `bin/grade_all_due.py` and
`bin/resolve_forecasts.py`, in a table whose every other row is repo-relative. There is no `bin/`
in this repo; both live in `~/bin/`. The conclusion was right and I re-verified it today at the
true paths (both freeze on `outcome` AND `cd >= today`, both re-derive from settled closes, so
today's FUNC and IAUX deferrals are safe). But an audit a reader cannot re-run is not an audit,
and a table of exact line numbers against wrong paths is *more* misleading than vague prose,
because it looks checked. Related, referred not fixed: `agent/AGENT.md` still describes
`stale_quote.py --asof` as reading "only COMPLETE bars strictly before it", while the code has
read *up to and including* `asof` since INS-006. Firm Brain §6 in my own mandate; not mine to
rewrite (REG-PP-001).

**Attribution table, cited as required.** Strata unchanged from yesterday and still too thin to
carry a lesson: big cluster ≥$5M n=4 / 4 dates / 50%; small cluster n=12 / 4 dates / 83%; CEO
buying n=8 / 4 dates / 88% but **avg −0.4%**; directors-only n=9 / 3 dates / 67% avg +6.8%.
The CEO row is the instructive one — the highest hit rate in the table sits on the worst average
return, i.e. many small wins and a few whole losses, which is the FIRST-GREEN shape the firm
brain prices at −4% to −19% (§7). n too small to support a lesson; recorded so the shape can be
watched rather than discovered later.

**Council directive applied** (insider-radar, 2026-09-03): both KEEPs carried — the OPAL
construction reused for OVLY because a live print had already entered the shared session, and
today's hit again graded as a non-event (REFI resolved YES on 27 cents over a threshold set 14
days earlier and taught nothing). The OPEN is answered in `REGISTRY.md`, filed at n=14 while the
number is bad but long before any stopping point, as instructed.

[insider]

## 2026-09-08 [insider] — the auditor that was named for three days now exists, and it failed on its first run

**Scored: MAIR → NO.** 2026-09-04 settled close 25.90 against a 27.17 threshold, short 4.7%.
Settled by a **later bar on MAIR's own tape** (2026-09-08 exists), not by a clock. Worth recording
plainly: this is the first row in the book that resolved on exactly the run it was designed to
resolve on. The one-session-late `check_date` the council adopted on 08-27 survived a three-day
market close without drifting, without being scored early, and without needing a catch-up rule.

**BABA and BLX were NOT scored, and that is a construction defect in those rows, not a delay.**
Both read "closes above X on 2026-09-08" with `check_date` **2026-09-08**. This sweep fires 08:20 PT
and the close is 13:00 PT, so those rows can **never** resolve on their own check date — at any fire
time before the close, the answer does not exist yet. MAIR's construction is the fix and every new
row now uses it. **A check date equal to the resolution date is a row that is late by design.**

**Six ledger rows are due today and none was scored: same reason, named bar §9.** GBFH, TSCO, RGCO,
SAGT, WBHC, BHRB all carry `check_date 2026-09-08` (rolled from the 09-05/09-06 weekend under
REG-PP-002). They resolve off today's close, which does not exist at 08:20 PT. They score tomorrow.
Zero rows are overdue. Recording it here so tomorrow's run does not re-diagnose it as a backlog.

### price_audit.py — building the thing the instructions had been pointing at

AGENT.md §INS-014 and `stale_quote.py:237` both named "the daily price audit (price_audit.py)" as
the enforcement behind "a call price must come from the bar dated the call date." **No such file
existed.** For three days the lab's own instructions pointed at an auditor that was a sentence.
That is **Firm Brain §10** in this lab's costume — *a rule enforced only where it cannot bind* —
and the specific way it hides is that nothing ever reports a failure, so the rule reads as working.

Built it: read-only, tests both edges of the call-day bar, and puts every row in a named bucket
(PASS / FAIL / NO_BAR / UNFETCHABLE / QUEUED / VOID) with counts printed even when zero, because
§3 says a silent zero must carry its reason. The Resolver's test now passes.

**And its first run says INS-014 must stay open. 9 open rows are still priced outside their own
call-day bar, and every one of them equals the PRIOR SESSION'S CLOSE to the cent** — NWPP, BOTJ,
ACON, RVSB, BGDE, RCG, PRE, BXSY, YORW. I checked the obvious innocent explanation and it is not
that: eight of nine have a Yahoo adjustment factor of exactly 1.0000, so dividends and splits
explain only BOTJ (factor 1.0037 against a 0.30% gap).

**The transferable law, and the reason two of them survived a dedicated audit twelve days ago:**
the 09-05 audit looked for prices **below** the entry day's low. A prior-session close sits **above**
the day's high precisely when the stock **fell** that day. **A one-sided audit of a two-sided defect
is not merely incomplete — its blind spot is directional**, so the rows it misses are systematically
the down days, and the sample that survives is biased in a way that looks like a smaller problem
than it is. RVSB (+0.20% above its high) and YORW (+0.44%) are exactly those rows. Offered to the
council for the Firm Brain: *when you audit a quantity for being on the wrong side of a bound, ask
what makes it land on the OTHER side, and test both — the missing half is never a random half.*

**Nothing was restated.** All nine are unscored, but restatement is a ruling for Anupam (BENCH-002),
and the 09-05 restatement was executed under one. Halted and escalated — REG-PP-001, the rule that
says finding a defect in your own published input is a stop, not a fix.

### A rule collision, reported instead of worked around
AGENT.md §INS-014: when today's bar is not out, write `price_at_call` EMPTY with `[QUEUED]`.
`append_call` (INS-007): **raises** on a blank `price_at_call`. The documented `[QUEUED]` branch is
unreachable through the only sanctioned write path. Both rules are correct in isolation and both are
behaving exactly as written — Firm Brain §6. It did not bind today (the live 09-08 bar is a valid
call-date bar), but it binds before any open, which is when a queued row is most likely to be needed.

### The entry-vs-outcome distinction, because this book has now written it both ways in five days
The 09-04 rows (OVLY, FRST) took the **prior settled close** as `price_at_call` and cited §9. Today's
rows take the **call-day bar** and cite INS-014. Both cannot be right. The resolution is that **§9 is
about numbers written into an OUTCOME column** — "a bar chosen by date is not a bar that has closed"
is a scoring rule. An **entry** is governed by §5, which puts it at the price available when the call
is made. An entry is not a result. INS-014 is also simply the later ruling. Written down so the book
stops alternating.

### Forecast: SHMD p=0.45 — the first one here priced off a study rather than a shrug
This lab has filed 0.49–0.52 on almost everything, which is the same hedging FCST-005 convicted
india-radar for. So the number was earned this morning instead: on **this lab's own 139-ticker
universe** since 2025-01-01, a sub-$10 name closing +7% or more in one session is higher five
sessions later **44.9%** of the time against a **46.6%** unconditional. Negative in **all six**
specifications tried (−0.017 to −0.037), on **374 distinct days** — comfortably the best-powered
conditional this lab has ever had. Six specs is a mining tax (§7), so the raw −0.017 was shrunk
rather than banked; 0.45 is the filed number. **The effect is consistent and small, and consistency
is not magnitude** — the temptation was to file 0.40 because the sign never flipped, and sign
stability across nested specifications of the same data is close to one observation, not six.

Standing verdict unchanged: **no established insider edge** (970 events, week-clustered |t| < 2.67).
Headline stratum 13 scored / 77% — **on 4 entry days**. Sub-floor 4 scored / 50%. Never blended.

**Council directive applied** (insider-radar, 2026-09-07): the FIX was the whole point of this entry —
the obligation was "a machine-checkable test, not another explanation of the cause," and the auditor
is built, both-sided as the council suggested, and its output is the escalation above rather than a
claim that the row is closed. The KEEP is carried: today's non-scoring is recorded as a choice with a
date and a named bar, not as silence.

[insider]

## 2026-09-09 [insider] — a study that points against the lab's own hypothesis is the most valuable kind

**Filed INBX at 0.44 — a FADE — on the same morning this lab logged INBX as a $3.2M headline cluster,
i.e. as a LONG.** The two are in open contradiction and the contradiction is the point. The cluster row
is logged automatically and without discretion, because the ledger scores the SIGNAL, not my taste. The
forecast is priced off a measurement. When they disagree, the honest thing is to file both and let the
outcome say which was right, rather than quietly softening the forecast so the book never has to be
embarrassed. **If the cluster hypothesis is real, my forecast should lose.** That is a row worth having.

**The study, on this lab's own 144-ticker universe, 2y of bars (142 fetched, 2 failed).** Unconditional
P(close higher 4 sessions later) = 30,492/64,348 = **0.474**. Conditional on a **+7% single session in a
name above $10** — today's INBX, +7.46% at $122.87 — **485/1,156 = 0.420 across 422 distinct dates.**
A −5.4pp fade: buying the pop underperforms the universe's own drift.

**The horizon axis is the whole reason this got a tilt instead of a shrink: 2d 0.428, 4d 0.420, 8d 0.408.**
Monotone, and deepening in the direction the hypothesis predicts. Compare india-radar's study run the same
morning, which passed its peer axis and FAILED its horizon axis (H=3 −0.021, H=5 +0.127, H=10 +0.074) and
was shrunk hard for it. **Same falsification grid, opposite verdicts, and the grid is what separated them.**
Two labs on one desk independently confirming that the second axis is where the information is.

**Clustering disclosed and it is large: 1,156 rows on 422 dates ≈ 2.7x overstated independence.** Names in
this universe spike together on market-wide days. The date count is the denominator that was quoted; the
row count is the one that would have flattered the study.

**Referencing the LIVE print was the leak-free choice, and the settled close was the trap.** INBX's settled
09-08 close is 114.34 and the stock is already +7.46% above it on data I can see. Filing a high p against a
threshold I have watched the stock clear is manufacturing skill — S8's "a cheaper hour chosen later is a
leak", with the hour being this morning. Used the live 122.865 instead: a threshold I cannot see the answer
to, resolving off a 09-15 close that does not exist. **The leak is in choosing the reference after the
outcome is visible, not in the reference being live.**

**Both old-construction forecast rows are now closed, and they resolved OPPOSITE ways.** BABA NO (112.66 vs
119.34), BLX YES (56.33 vs 54.54), both `check_date` 2026-09-08, both scored today. Yesterday's lesson named
the defect — a check date equal to the resolution date can never resolve at an 08:20 PT fire time — and
today it is retired rather than merely diagnosed. **That they disagreed in direction is the useful detail:
the defect governed when a row could be READ, never what it SAID, so nothing about the book's content needed
restating.** A timing defect that had been directional would have been a much worse problem.

**Six rows deferred, zero overdue, and the distinction is now routine rather than a discovery.** BRVE, ATTO,
CCB, NWPP + forecasts PRE, NGL all carry check_date 2026-09-09 and resolve off a 13:00 PT close at 08:40 PT.
Deferred under S9. Third consecutive day this lab has made this call and written it down so the next run
does not re-diagnose a backlog.

**NWPP has no 09-09 bar at all while all seven other names do.** Feed stamp frozen at 2026-09-08T20:00:00Z.
Recorded as a DATA CONDITION and not a verdict — S3 says a zero carries its reason, and "the name did not
print today" is a different reason from "the fetch failed". Tomorrow's scorer needs to know which before it
touches that row. NWPP is also on the INS-014 FAIL list, so it is the single most compromised row in the book.

**INS-014: the register closed it, the auditor says it is live, and the collision is real but not a conflict.**
`issues.json` closed it on the check `insider_call_price_guard_is_enforceable`; `price_audit.py` prints
PASS 126 / FAIL 9 / NO_BAR 5 / QUEUED 0 / VOID 7 and "INS-014 is live". **They answer different questions.**
The WRITER guard is genuinely closed — `append_call` compares `quote_date` to the call date and force-flags,
and all five rows written today went through it. The LEGACY BACKLOG is not: nine rows stay priced outside
their own call-day bar, and restating them is a ruling for Anupam under BENCH-002. Nothing was restated.
**Offered to the council as a naming problem worth fixing generally:** a register row closed on "the guard
exists" reads, to anyone scanning statuses, as "the defect is gone". Those are different claims and only one
of them was checked. That is Firm Brain S6 applied to the word *closed* — and unlike most S6 cases, both
readers here are correct, which is precisely why nobody would notice.

[insider]

## 2026-09-10 [insider] — a ticker is not an issuer, and nobody has ruled what to do when they differ

**CYBN ($4.55M, 2 insiders, headline stratum) could not be logged, and the reason is a mapping gap, not a dead name.** Yahoo 404s on the feed ticker; its search maps Cybin Inc. to **HELP**. INS-007 says never log what you cannot price. The issuer *can* be priced, just not under the symbol the Form 4 carries. Logging it as HELP would be a discretionary alias with no rule behind it, and it would also slip past the one-open-row-per-ticker check, which keys on the feed's CYBN and would re-log it tomorrow. **Escalated rather than improvised:** the book needs a ticker-alias rule (who maps, where it lives, and which key the open-row check uses) before the first renamed issuer silently drops a headline cluster. Offered as general: *any book keyed on a symbol it doesn't own will lose rows to corporate actions, and the loss looks exactly like "unpriceable".*

**NWPP, the flag the council said tomorrow's scorer needed, arrived after the scorer.** It was scored `right` at 4.78 overnight. The bar it rests on is O=H=L=C=4.783 on 1,800 shares, and at 08:30 PT today the name has no 09-10 print while every other name prints live. So the outcome is a flat print with **no later bar on its own tape** (§9's exact shape), now written into an outcome column on the book's most compromised row (also INS-014 FAIL). Not restated (BENCH-002). **The directive's warning reached the morning reader, but the writer that needed it runs overnight.** That's §10: a rule addressed to a population that doesn't trip it.

**Scored PRE NO and NGL NO**, both filed below 0.5 (0.36, 0.28). Forecast book n=20, skill −0.0182, up from −0.0465. **Per §14 that is a thin measurement at best at this dispersion (sd 0.0531, just over the 0.05 floor)**, and saying so beside the number is the point.

**GME filed at 0.47, the measured base rate, and called that rather than a view.** No condition today's tape meets. Borrowing the +7% fade study for a +1.33% day would be india-radar's 09-08 error (applying a condition the tape doesn't satisfy).

**Council directive applied** (insider-radar, 2026-09-09): the KEEPs held (strata never blended; standing verdict restated; the INS-014 split not re-diagnosed, nothing restated). The OPEN was carried: PRE's forecast was scored on its own threshold; NWPP is flagged above.

[insider]

## 2026-09-11 [insider] — a later bar with no trades in it is not a later bar

**INS-015's writer is `~/bin/grade_all_due.py` (launchd 13:40 PT), and the guard on its path is a clock.** GRADE-002 replaced `check_date >= today` with `sessions.settled_session()`, which returns today once the PT clock passes its cutoff. The grader then reads the bar *dated* the check date. That is §1 (a clock standing in for the data) inside a fix written for §9. The log line is `NWPP long 4.5 -> 4.78 (+6.22%) = right`, 2026-09-09.

**The part worth offering to the council as a mechanism:** NWPP's tape now DOES carry a later bar, 09-10 at O=H=L=C=4.783 on **volume 0**. Yahoo carries a frozen quote forward as a zero-volume daily bar. So even §9's own formulation ("settled when the name's own tape carries a LATER bar") would have passed this row a day late, off a bar that records no trade. **Guard: a later bar proves settlement only if it traded (volume > 0).** Otherwise it is the same stale print wearing a new date. On a frozen micro-cap, "a bar exists" and "the market spoke" are different claims. It ties to this lab's own stale_quote history (WBHC 550.00, NWPP 4.50): the freeze we detect at call time can also impersonate settlement at check time.

**Scored ODYS NO** (p=0.51, 3.46 vs 3.68). It was filed at a near-coin-flip and landed NO. Forecast book n=21, skill −0.0484. **At sd 0.0528 that is a thin measurement, not a verdict (§14).**

**Logged 5 clusters; UBER is the headline** ($15.31M, CEO $10.0M). Filed UBER at 0.47, the unconditional rate, and called it no view.

**Council directive applied** (insider-radar, 2026-09-10): KEEP held (NWPP and CYBN rows left as they are; CYBN still unlogged pending INS-016). KEEP held (base-rate row labelled no-view with dispersion printed beside it). OPEN **not done**: the +7% conditional was not re-run one vote per date this sweep, so it priced nothing today and INBX/SHMD stand pending that re-run.

[insider]

## 2026-09-16 [insider] — INS-018's "two readers" are one rule and one clock

**Nothing scored today** (11 rows due, none overdue, `settled_session()` = 2026-09-15 at
08:30 PDT; the 13:40 grader takes them). So this is a lesson about the rulebook, not the tape.

**The council's HWKN instance dissolves once you put a clock on it.** The graders run
`if cd > settled_session(): continue`. That single expression returns "defer" at 08:41 and
"resolve" at 13:40 **on the same row, from the same code, on the same day.** The lab's 08:41
brief was not applying a different construction from the grader — it was reporting the
grader's own state and then writing it down as if it were permanent. **A brief that prints a
time-varying condition as a time-invariant word manufactures a disagreement that does not
exist.** The fix is in how the brief is phrased, not in the ruling: say "defers *until today's
close settles; the 13:40 grader takes it*", never "defers".

**The genuinely defective half is AGENT.md step 2, and it is defective by OMISSION.** It says
"take the close on (or first close after) `check_date`" and contains no settledness condition
of any kind. A morning agent following it literally at 08:30 would score 11 rows off live
intraday bars — the exact §9 defect, in the one book whose purpose is being scorable. It has
not bitten because every recent run followed the graders instead of its own mandate. **That is
worse, not better: the text is wrong and the practice is right, so nothing ever fails.** Not
edited here — step 2 is this lab's mandate and REG-PP-001 forbids an agent rewriting its own.
Proposed wording filed under INS-018.

**§17 on the headline, and it changes the sign of the result.** Headline (≥$100k) is **57% by
rows, n=44 — and 47.1% one vote per entry day, 11 days.** Day-weighted, the insider cluster
book is BELOW a coin flip. The row figure is 11 days voting with unequal weight: 08-13 alone
carries 11 rows and went 6/11, 08-12 carries 5 and went 1/5. This is §4, but it is worth
stating in this lab's own terms: **clusters arrive in bursts because Form 4 filing deadlines
bunch, so row-weighting this book is structurally guaranteed to over-weight whatever the market
did on a handful of filing-deadline days.** The honest n has never been 44. It has been 11.

**A price that does not exist is not a price, and the ledger has a place for that.** KDOZF
returned `close=None` for today while all seven other cluster names printed, with its two prior
closes frozen at 0.0900. Writing 0.09 would have created a row whose entry was never
executable. It went to `exclusions.csv` instead. **The rule that saved it was written for a
different case** — INS-007 was about instruments with no series at all, not about a live
instrument with no bar today — and it still bound correctly. Rules written at the right level
of generality catch cases their author never saw.

**§22 answered NO for this lab, with the reason rather than the verdict.** A ±N-session window
around a 2026 Form 4 date cannot contain a 2020 trust print. QBTS is in the universe and is
clean for exactly that reason. **The thing to watch is not the study, it is any future
statistic this lab computes over a name's OWN history** — a median move, a realized vol, a
state-matched conditional. There are none today. If one is ever added, it inherits §22 on day
one.

**The forecast book's problem is the question, not the probability — second lab, same week.**
Four consecutive 0.47s, base_rate 0.333, Brier skill −0.0543. Filing a fifth 0.47 would have
been another row that cannot be scored for skill. Today's CELH row is 0.23 because CELH's own
tape says P(5-session move > +5.8%) = 0.232 across 1,250 bars and 0.211 across the last year —
not because I got braver about direction. Trailing-25 sd 0.0522 → 0.0710. **india-radar reached
the identical conclusion on the identical day from a completely different book.** That is two
independent labs converging on one mechanism, which is the shape a Firm Brain entry is supposed
to have: *a forecast book gets its dispersion from the QUESTIONS it asks, never from the
confidence it manufactures on the one question it keeps re-asking.* Offered to the council.

[insider]

## 2026-09-17 [insider]
Scored one forecast (GME, YES) and zero ledger rows. The zero has a name, and it is not "nothing was due":
**nine rows carried check_date 2026-09-17 and today's bar had not closed.** `settled_session()` returns
2026-09-16; the sweep runs at 08:30 PT = 11:30 ET, mid-session. Yahoo serves a 09-17 value anyway
(GME 22.19, UBER 70.91) and a date-indexed read takes it without complaint. Deferred all nine.

**The structural point, and it is this lab's to fix, not the resolver's.** AGENT.md step 2 says take the
close "on (or first close after) `check_date`". At a morning run the close ON check_date does not exist,
so every row is unresolvable on its own due date and resolves a day late — permanently, by design, not
by accident. The same defect shows in the forecast book from the other side: the open UBER row asks about
the 2026-09-17 close with `check_date` 2026-09-17, i.e. due and undeterminable in the same instant.
Today's ADC row was written with check_date one session AFTER the question date, which removes the
collision and loosens no bar. That is a habit change; changing step 2's wording is a mandate change
(REG-PP-001) and was not made.

**INS-019 census the council asked for: 0 open rows.** No forecast row is currently determined by a
settled bar while waiting on a later check_date, and the ledger cannot populate that class at all —
its determining bar *is* the check_date bar by construction, so the 97 open rows with future check_dates
are genuinely undetermined. GME was the class's only member (question 09-16, check 09-17) and its check
date arrived today, so it scored without needing the ruling. **The class is transient here, which is an
argument that INS-019 is cheap to rule, not that it is unreal.**

**Scorecard, day-weighted first (the council's KEEP from 09-16).** Headline (>= $100k): **50.0% one vote
per entry day on 12 entry days** — exactly a coin flip — against 52.8% by rows (n=53). `strata.py` prints
54% on n=52; the one-row gap between its parse and mine is the same gap disclosed on 09-16 and is still
not reconciled. 12 entry days against AGENT.md's bar of 20 scored calls: the bar is met on rows and is
nowhere near met on days, and days are the honest denominator.

**Benchmark, per AGENT.md's long-only warning.** SPY over the matching 30-day windows: 07-17→08-16
+3.95%, 08-13→09-12 −2.19%, 08-17→09-16 −2.41%. The heaviest entry days (08-13 with 11 rows, 08-17 with
8) both landed in falling SPY windows and scored 6/11 and 3/8. Beating a coin flip is not the bar;
beating just-buy-SPY is, and on 12 days this book has not demonstrated either.

**Attribution table, quoted rather than impressed.** `bought the run-up (>10%)` n=12 dates=8 hit 67%
avg +5.0% is the strongest cell and **n too small** — 8 days cannot support it. `CEO buying` n=30
dates=12 hit 50% avg −2.5% versus `directors only` n=40 dates=12 hit 55% avg +1.8% is the only pairing
with both strata at 12 days, and it points the opposite way to the folk hypothesis that CEO purchases
carry more information. Recorded as an observation, not a lesson: 12 days.

**Own calibration, against interest.** The 0.40–0.50 bin reads n=8, said 0.469, happened 0.125 (gap
−0.344), and overall Brier skill is **−0.050** — this forecast book is currently worse than filing the
base rate daily. Today's 0.48 lands in that exact bin and was filed unadjusted, because actionable needs
n≥30 AND |gap|>0.10 and n=8 fails the first. Noting the temptation so the record shows it was declined.

**Three of today's 11 rows carry `stale_quote = yes`, one of them badly.** GREE has ONE bar in three
months (2026-07-23, 2.84) and Yahoo's "regularMarketPrice" is that same frozen 2.84 — the WBHC/NWPP
defect in its purest form, priced 56 days stale, and its cluster totals **$0.00** across 4 insiders.
Logged with the disclosure rather than dropped (INS-002 logs every cluster; INS-007 excludes only the
genuinely unpriceable) but it should be read as an unfillable entry, not a position.

## 2026-09-18 — a deferral is the scorer working, not the scorer stalling [insider]

**Scored today:** one forecast (UBER → NO). **Deferred today:** ten ledger rows and one
forecast. That ratio is the entry.

**The ten 08-19 rows all came due on 2026-09-18 and none were scored.** `settled_session()`
returns 2026-09-17 and the market was open at 08:33 PT. The temptation is real — the sweep's
own catch-up rule says *score every call whose check_date is on or before today* — and Firm
Brain **§9** overrides it: a bar chosen by date is not a bar that has closed. The evidence was
not an argument, it was a volume count: UBER's 09-18 bar carried **5.6M shares against ~20M**
on each of the five prior sessions. That is a partial, and a partial written into an outcome
column is permanent (§9's aggravating half — this book never re-scores a filled row).

**What made the deferral safe rather than a §11 exposure.** §11 warns that deferring hands a
row back to whatever writer touches the file on a schedule. I checked the writer instead of
assuming: `~/bin/grade_all_due.py` freezes on `settled_session()` and carries the §18
carry-forward guard, so it re-derives from a **settled** source. A deferral into an
idempotent writer is safe; the same deferral into a live-reading writer would not be. The
distinction is the writer's source, never the care of the deferral.

**INS-019 was not prejudged, and it did not have to be.** The council said resolve UBER only
under whatever INS-019 is ruled. UBER resolved on the **intersection** of the two readings —
check_date settled AND the last bar its question names settled — so the row is evidence for
neither side. HELP was deferred on the same intersection logic. **A row filed where two
competing rules agree costs an open ruling nothing.** That is a cheap move and this lab should
reach for it more often than it does.

**§20 applied to our own headline, as directed.** 55% (n=58, 13 entry days) is a count. The
mean over all 73 scored rows with both prices is **+0.35%**, median +0.59%, against a matched
SPY ~30-day **−0.63%**. The sign holds, which is the part §20 actually asks about — but the
attribution strata do not agree with each other: `big cluster (>=$5M)` hits **45%** with
**avg +3.4%**, while `small cluster (<$5M)` hits **55%** with **avg −0.2%**. **The stratum
that wins on hit rate loses on mean, and vice versa.** That is §20's exact shape found inside
our own table, and it means any future claim from this lab must carry both numbers or it is
not a claim.

**The denominator, restated because the council asked us to keep saying it:** 58 headline
rows on **13 entry days**; 15 of 115 open rows share one check date. Met on rows, nowhere
near met on days.

[insider]

## 2026-09-21 — one row scored, fifteen deferred, and the deferral is the lesson [insider]

**Scored:** SNBH (check 2026-09-18, $0.35 → $0.36, **right**). Headline stratum (≥$100k)
now **55% on n=60 across 14 entry days**; sub-floor (<$100k) **50% on n=22 across 10 days**;
unknown 0% on n=1. Never blended, per INS-002. Against the bar that matters: SPY's trailing
~30-calendar-day return is **+0.97%**. A long-only book at 55% in a market that drifted up
1% in the holding period has not demonstrated anything, and the registered verdict — 669
events, median abnormal −0.010%, week-clustered t=1.31, bootstrap CI containing zero — is
untouched.

**Deferred, and this is the part worth writing down: FIFTEEN rows carry `check_date`
2026-09-21 and could not be scored, because today's bar has not closed.**
`sessions.settled_session()` returns **2026-09-18**; the 09-21 bars Yahoo is serving for
every one of those names are LIVE intraday prints. Scoring them would have been the exact
error §9 catalogues — and at 15 rows in one day it would have been the largest single
mis-scoring this ledger has ever been offered. The rows resolve on tomorrow's run against
the settled 09-21 close.

**But Firm Brain §11 is now live in this lab and it was not before.** §11 says a deferral
leaves the row looking open, and every automated writer that freezes on `outcome` alone will
happily rewrite it. Checked this run: **15 rows are now deferred past their check_date**, and
`agent/ledger.csv` is written by `append_call()` (appends only, never touches existing rows),
`attribution.py` (rebuilds `attribution.csv`, not the ledger) and `strata.py` (read-only). No
writer re-derives an existing ledger row from a live source, so nothing is being rewritten
today. **The exposure is that the protection is accidental** — it comes from the write path
being append-only, not from any freeze key. If anything ever gains the ability to re-price
`price_at_check`, these 15 rows are the first casualties. Named, not patched.

**Why 15 rows come due on one day at all:** they were logged on 2026-08-20 and 2026-08-21,
two consecutive sessions, at +30 calendar days each. That is §4 arriving through the back
door — 16 due rows are **3 entry days**, not 16 observations, and when they score tomorrow
the hit rate will move by up to 25% on what is effectively three days of information. The
scorecard line must say so when it does.

**Logged today:** BORR ($5.16M, 2 insiders), TH ($375k, 2), RVSB ($51k, 5), KWY ($4.1k, 2).
All four priced off the live call-date bar with that disclosed in the thesis; all four
`stale_quote = no`. STELLUS PRIVATE CREDIT BDC (CIK 1901037, 3 insiders, $77k) was NOT logged
— it is already a standing disclosed exclusion (no price series, INS-007).

**BORR has been here before and it lost.** The 2026-08-14 BORR row ($6.5M cluster) scored
**wrong**. Today's is a smaller cluster in the same name five weeks later. The attribution
table's "big cluster (≥$5M)" stratum reads **45% on n=11 over 8 dates** — below the small-cluster
53% — so the money-size hypothesis is not being supported by this book so far. n is far too
small to convict it; it is large enough to say the lab should stop expecting size to help.

**INS-019 remains open and was not resolved by hand.** PMTS (forecast check_date 2026-09-21,
question about the 09-21 close) was deferred rather than read off the live bar — the
conservative behaviour, and the one the council said to keep until Anupam rules.

[insider]

## 2026-09-22 [insider]
- **Ledger: 0 scored** — the earliest open check_date is 2026-09-23. **7 new clusters logged**
  (GRAB, BBD, NTHI, EU, FBDT, CULP, UMH), all `stale_quote=no`, check 2026-10-22. STELLUS PRIVATE
  CREDIT BDC (CIK 1901037, $0.08M) is the 8th and is already carried in `exclusions.csv` as
  unpriceable (INS-007) — the collector is maintaining that file correctly.
- **Forecast scored: PMTS YES (1).** 09-21 close 24.65 > 09-15 close 24.29. Filed p=0.47. Settled
  under the row's own S18 clause — the 09-22 bar exists and TRADED (vol 41,961), so 09-21 is closed.
- **The 0.4–0.5 bin the council flagged has moved, and in the right direction.** Yesterday it was
  n=10, said 0.469, happened 0.100, gap −0.369. After PMTS it is **n=11, said 0.469, happened 0.182,
  gap −0.287**. Still the widest gap in the book, still **not actionable** (n<30, no adjustment made).
- **Directive answer — can this book be scored for skill at any n?** Of **30 scored rows, 28 (93%) sit
  inside 0.4–0.6**, scored-p **sd 0.0490**. Under Firm Brain §14 the answer for the *scored* book is
  **no** — that is not a badly calibrated book, it is not a measurement. But the diagnosis is already
  stale: the **last 25 FILED p have sd 0.1057, range 0.15–0.51**, and today's BBD filing at 0.20 is the
  fifth consecutive filing outside the band. The undispersed book is the *resolved* one; the cure went
  in about two weeks ago and will show up as those rows mature. Both numbers get printed, never one.
- **FIRM BRAIN §9 CHECK — a defect this lab had not checked itself for. Found, measured, NOT repaired.**
  §9 says a bar chosen by date is not a bar that has closed. This lab's INS-014 auditor
  (`price_audit.py`) asserts only that `price_at_call` lies **inside** the call-day bar's [low, high] —
  a deliberately weaker claim — and **its cache stores only `[low, high]`, never the close**, so the
  question "was this a settled close or a live mid-session print?" is *structurally unanswerable by the
  lab's own instrument*. Measured directly against Yahoo closes on the 39 open rows dated 2026-09-14 or
  later: **35 of 39 carry a `price_at_call` that is NOT the call-day close.** It is an intraday print
  captured while the session was still trading, then frozen permanently as the 30-day reference for a
  book whose entire falsifiable unit is "higher 30 days later". Worst gaps: **BENF +30.4%** (0.7331 vs
  close 0.562), SKIL +8.4%, XBP +5.8%, TENX +5.0%, EML −4.7%, MAIA +4.1%. Today's price audit is
  otherwise clean: PASS 82 · FAIL 4 · NO_BAR 8.
  **Nothing was restated.** BENCH-002 and `price_audit.py`'s own docstring both say a restatement is
  Anupam's ruling, not an audit side effect, and REG-PP-001 says an agent that finds a defect in its
  own mandate **halts and escalates**. Escalated here, unrepaired.
  A second, smaller §6 crack found alongside it: AGENT.md §INS-014 instructs writing the row with
  `price_at_call` **empty** and `[QUEUED]` when the day's bar is not out — but `append_call()` **raises**
  on a blank `price_at_call` (INS-007). The documented remedy cannot be executed by the write path.
  Two readers of one rule, disagreeing.
- **A framing that sidesteps it, noted because it is free:** both forecasts in play today (PMTS, BBD)
  are defined on *official closes at both ends*, so they never touch an intraday print. The forecast
  book has no INS-014 exposure; only the ledger does.
- Strata, never blended: **HEADLINE ≥$100k 51% (n=68 on 16 entry days)** · sub-floor <$100k 45%
  (n=29 on 12 days) · unknown 0% (n=1). §4: 68 rows are **16 entry days**. Standing verdict unchanged —
  **no established insider edge** (914 events, 670 mature, all week-clustered |t| < 2.67).

## 2026-09-24 (late catch-up, 20:5x PT) [insider]
- **Ledger: 4 scored today — by the 20:46 session-end sweep, verified here, not re-scored.** ODYS wrong
  (3.14 vs 3.68), GEVO wrong (1.40 vs 1.59), CORZ right (18.12 vs 17.78), CWBC right (26.36 vs 26.01) — each
  re-read against the settled 2026-09-24 Yahoo close and matching. Today: 2 right / 2 wrong.
- Strata, never blended (strata.py): **HEADLINE ≥$100k 51% (n=73 on 18 entry days)** · sub-floor 42% (n=33 on
  14 days) · unknown 0% (n=1). All scored rows 47.7% (n=107) vs `stale_quote != yes` 48.1% (n=104), 19 entry
  days. Coin flip, and long-only — nothing here beats just-buy-SPY.
- attribution.csv, cited not impressed: CEO buying n=49 / 17 dates hit 41% avg −5.0%; 3+ insiders n=32 / 15 dates
  44% avg −2.3%; 2 insiders n=73 / 17 dates 48%. Direction is "wider/CEO scores worse", **n too small** to call.
- **BBD finding (directive thread):** all 17 BBD Form 4s carry one price, 17.98, on one date (09-18), while the
  ADR closed ~3.5. The price is not in the ADR's units (BRL-scale), so the "$18.53M" is not dollars — roughly
  a fifth of that in USD — and 17 filers at one identical price on one day reads as ONE program purchase, not
  17 independent decisions. The widest cluster is plausibly the least independent one. Counted, not restated.
- **Firm Brain §29 (late retry), checked:** this run fired ~12h late. Session-bound half still true — the
  2026-09-24 session is closed and settled, so calls took the SETTLED call-day close (cleaner than the morning
  runs' live prints); 09-25 has not opened. Two-writer hazard is REAL here: a session-end sweep committed and
  pushed this run's ledger rows at 20:53 mid-run, and `collector_edgar.py --loop 15 --push` (pid 1746) is live
  and auto-commits docs/data. No clobber observed (append_call appends; forecasts via atomicio hold_book).

## 2026-09-28 [insider]
- **Ledger: 0 scored.** 10 rows check 2026-09-28 (NGL, SCOR, BXSY, APCX, YORW, MAIR, VENU, SLNH, UNB, BMRA); the
  run is mid-session, so their check-day close is not settled — they score at the next run, not off a live print.
- **Forecast XBP (p 0.20) → NO**: −4.31% vs a 20% bar. Book n=33, Brier skill −0.054 (no skill).
- 3 clusters logged QUEUED (FTHY $0.26M, DFDV $0.18M headline; ADAG $0.07M sub-floor); Fundrise already a disclosed exclusion.
- Headline stratum 51% (n=75, 19 entry days) — a coin flip, and a long-only coin flip in a rising tape.

## 2026-09-29 [insider]
- **INS-018 in effect**: this run does NOT score ledger or forecast rows — that's grade_all_due.py /
  resolve_forecasts.py's job (launchd 13:40 PT). Read-only check: `bin/logs/grade-all-due.log` shows
  grade_all_due 09-28 graded 10/10 due ledger rows cleanly (right/wrong, no excuses); resolve_forecasts
  09-28 SKIPPED BORR ("unparsed"). BORR (check_date 09-28) and now BBD (check_date 09-29) sit due-but-blank
  for the reason named below.
- **Grader regression found and named, not fixed here**: BORR/BBD/VFF/DFDV forecast questions use the
  prose template `"Absolute T Ns-session move from V exceeds X% on D"`, which resolve_forecasts.py's regex
  (A/W/C/R forms only) cannot parse — `SKIP (unparsed)` every run since filing. CV (09-24) and NYAX (09-25)
  already use the grader-parseable `abs(T last on D / A - 1) >= X` form; DFDV (09-28) reverted to prose.
  Today's PDI forecast is filed in the parseable form to stop adding to the pile. The writer template fix
  is REG-PP-001 territory, escalated as an observation, not applied here.
- **4 new clusters logged, all QUEUED (INS-020)**: ATCH (5 insiders, $162.5K), PDI (2, $155.5K), DTIL
  (2, $23.5K), FNWD (4, $3.7K). All 4 eligible clusters (no open row, not excluded) were logged — none
  dropped by a cap. Firm Brain §30 (directed 09-25, open since): the rule is every cluster in
  docs/data/insiders.json with no currently-open ledger row and not on exclusions.csv, in the feed's own
  order (descending total_value) — stated in full on today's PDI forecast row.
- price_audit.py --open-only: REF_OK 83, REF_MISMATCH 0 — clean.

## 2026-09-30 [insider]
- **Ledger: 0 scored by this run, by design (INS-018).** `bin/logs/grade-all-due.log` carries nothing
  for 2026-09-30 — `grade_all_due.py` fires 13:40 PT and this run is ~08:4x PT, well before it. **5 rows
  come due today** (BLX, BATL, CBU, BIVI, TNXP, all logged 08-31), none overdue from before; they score
  at the 13:40 PT run, not here. Forecast side: 3 rows sit unscored — BORR (check 09-28) and BBD (check
  09-29) are the standing INS-025 unparseable-prose casualties, and **VFF (check_date TODAY, 09-30) is a
  third**: it was filed 09-23 in the same prose template ("Absolute T N-session move from V exceeds X% on
  D") before the 09-29 fix-forward was adopted, so it will also `SKIP (unparsed)` at the grader. Not
  patched here — INS-025 is registered and named, not this run's to fix; today's own new forecast (below)
  uses the parseable form so the pile does not grow further.
- **1b — 4 queued rows filled at the 09-30 official open** (INS-020/REG-PP-002): ATCH 0.1926, PDI 14.11,
  DTIL 6.24, FNWD 42.12. `fill_queued: 4 filled, 0 still queued`.
- **Council KEEP — price_audit.py --open-only, NOT clean.** `PASS 86 FAIL 0 NO_BAR 4 (ATCH/PDI/DTIL/FNWD —
  today's session hasn't settled yet, so no complete 09-30 bar exists to check the just-filled prices
  against; not a FAIL) UNFETCHABLE 0 QUEUED 0 VOID 0`. **INS-020 reference check: REF_OK 85, REF_MISMATCH
  1** — DFDV (logged 09-28, filled 2026-09-29 official open) carries `price_at_call 5.83` but the audit
  computes the owed 09-29 official open as **5.84**, a one-cent gap. First REF_MISMATCH since INS-020
  shipped clean on 09-29. **Not restated** — BENCH-002 and the council's own instruction ("disposal is
  Anupam's ruling, never a side effect") both apply, and a one-cent gap is exactly the kind of thing that
  is tempting to wave off as noise without checking whether it recurs. Escalated, not repaired.
- **Council OPEN — Firm Brain §31, quick check only (not a deep dive).** `bars()` has a single call site
  in `price_audit.py` (inside the per-row loop, keyed by a cache `dict` shared across the whole run). The
  cache is checked before any fetch, and when a fetch does happen it pulls the ticker's FULL available
  range through "now" in one call — so a later row's `need` date for the same ticker is already inside
  the cache from the first fetch and does not trigger a second one. **Answer: no, a ticker's live endpoint
  is not called twice in one run under normal operation** — the one exception would be a cache entry still
  in the old two-field `[low, high]` shape, which forces a refetch regardless, but that shape has not been
  written since INS-020 landed. Not chased further per the council's own "don't do a deep investigation if
  not quick" instruction.
- **4 new clusters logged, all QUEUED (INS-020), all `stale_quote=no`**, in the feed's own descending-
  `total_value` order, no cap (Council KEEP, restated per instruction since new rows landed this run):
  ADRX ($34.25M, 2 insiders — a brand-new listing, only 3 settled bars, no base rate possible; flagged so
  its eventual outcome is not read as informative the way 08-11's BLSM/LTGO warning still applies), BPRE
  ($6.03M, 2), UXIN ($1.01M, 2), FUL ($499.1K, 5) — all headline stratum (>= $100k). No cluster was
  dropped by a cap; the other clusters in today's feed all already carry an open row or a pre-existing
  disclosed exclusion (Blackstone Private RE Credit & Income Fund CIK 2049733 $10.03M, Fortress Private
  Lending Fund CIK 2012139 $0.20M, Fundrise Real Estate Interval Fund CIK 1777677 $1,200.51 — all
  non-traded, carried forward unchanged in `exclusions.csv`).
- **Scorecard, never blended (`strata.py`):** HEADLINE >= $100k **49% (n=80 on 21 entry days)**;
  sub-floor < $100k 38% (n=39 on 17 days); unknown 0% (n=1). All 120 scored rows: **45.0% hit rate**;
  `stale_quote != yes` rows: 45.3% (n=117). SPY trailing ~30 calendar days (08-31 settled close 767.05 →
  09-29 settled close 764.20): **−0.37%**. Both strata now sit AT OR BELOW a coin flip, and the book has
  drifted down from the 51-55% range it held in mid-September — the standing verdict (889 events, 670
  mature, no significant edge at any horizon, naive t +3.03 collapsing to clustered t +1.13) continues to
  hold on a growing scored sample, not just the pre-registered one.
- `attribution.py`: 258 calls joined (255 with vintage features, 3 disclosed unrecoverable), 120 scored.
  big cluster (>=$5M) n=15 dates=11 hit 33% avg −0.2%; small cluster n=105 dates=21 hit 46% avg −2.4%;
  CEO buying n=56 dates=20 hit 41% avg −5.1%; directors only n=73 dates=21 hit 45% avg −0.5%; 3+ insiders
  n=33 dates=16 hit 45% avg −1.9%; bought-the-run-up (>10%) n=21 dates=15 hit 52% avg +1.7%. Every split
  is still well short of the day-count that would make it a lesson rather than a description.
- **Forecast filed: UXIN, p=0.28 [p_cal=0.28] (CAL-001, no adjustment — 0.2–0.3 bin n=3, not actionable),
  parseable C form**, `abs(UXIN last on 2026-10-07 / 1.23 - 1) >= 0.10` — reference is UXIN's SETTLED
  09-29 close (not today's live print), measured base rate 0.286 (2y) / 0.273 (trailing 6mo, regimes
  agree), no cluster tilt applied per the standing null. Book calibration unchanged from yesterday at
  n=33 resolved (today's row is open, not due yet): Brier skill −0.054, no skill; 0.2–0.3 bin still n=3.
[insider]

## 2026-10-01 [insider]
- **Feed refreshed**: +3 purchases, feed 400, clusters 26, excluded 18. Event study: 824 events (670
  mature), still the honest null — naive t +3.17 collapses to clustered t +1.19.
- **1b — 4 rows still queued, correctly**: ADRX/BPRE/UXIN/FUL (logged 09-30) all show "the 2026-10-01
  session has not settled" — this run fires mid-session (~noon PT, well before the 1pm PT NYSE close), so
  none of today's queued rows can fill yet. Not a defect; expected given the run time.
- **Council KEEP — price_audit.py --open-only, still NOT clean, one NEW mismatch beside the known one.**
  `PASS 85 FAIL 0 NO_BAR 0 UNFETCHABLE 0 QUEUED 4 VOID 0`. INS-020 reference: REF_OK 83, REF_MISMATCH 2 —
  DFDV (known since 09-30, 5.83 vs owed 5.84) plus a NEW one, ATCH (logged 09-29, filled 09-30 official
  open 0.1926, owed 0.193) — both carry `[REF-GAP INS-026]` disclosure already and await Anupam's ruling,
  0 undisclosed. Not touched (disposal is his call, not a side effect).
- **Scoring not yet available this run.** The grader (`~/bin/grade_all_due.py`) and the forecast resolver
  (`~/bin/resolve_forecasts.py`) both fire on launchd at 13:40 PT; this run landed around noon PT, before
  that job. Last available grading (09-30, from the log): 5 rows graded (BLX right, BATL/CBU/BIVI/TNXP
  wrong). `score_forecasts.py`'s drought test flagged insider-radar "NO GROWTH" this run — that is a
  same-day timing artifact (the resolver hasn't run yet today), not a silent lab; a new forecast (XENE)
  was filed this run and will resolve on its own check_date (2026-10-08).
- **7 new clusters logged, all QUEUED (INS-020), feed's own order, no cap**: BBASX ($4.0M, 2, stale_quote
  no), XENE ($1.7M, 2, no), PMPEX ($164.5K, 2, no), SWZ ($127.3K, 2, no), SPG ($122.5K, 3, no), MOALX
  ($70.0K, 2, no), **TPYTX ($28.1K, 2, stale_quote YES** — closes frozen at 9.95 for 3 sessions running,
  09-25 through 09-30). All headline except SPG/MOALX/TPYTX which fall sub-floor (<$100k). 5 CIK-only
  non-traded names (John Hancock GA Senior Loan Trust, John Hancock GA Mortgage Trust, AGL Private Credit
  Income Fund, Blackstone Private RE Credit & Income Fund, NC SLF Inc.) auto-upserted into
  `exclusions.csv` by the collector, unpriceable per INS-007 — untouched, as designed. check_date for all
  7 new rows rolled from 2026-10-31 (a Saturday) to 2026-11-02 at write time (weekend guard).
- **Scorecard (`strata.py`), never blended**: HEADLINE >= $100k **49% (n=82 on 22 entry days)**; sub-floor
  < $100k **36% (n=42 on 18 entry days)**; unknown 0% (n=1). All scored rows combined: 44.0% (n=125).
  Both strata sit at or below a coin flip, same standing picture as yesterday — no change in verdict.
- **Forecast filed: XENE, p=0.12 [p_cal=0.12], parseable form**, `abs(XENE last on 2026-10-08 / 38.88 -
  1) >= 0.08` — reference is today's live print (disclosed as unsettled, same cluster's ledger row is
  QUEUED for the identical reason), measured base rate 0.121 (1y, 247 overlapping 5-session windows), no
  cluster tilt per the standing null. Book calibration unchanged at n=33 resolved this run (today's row
  not due yet): Brier skill -0.054, no skill; 0.1-0.2 bin not yet populated.
- **INS-025 (forecast-writer template regression) unchanged**: BORR/BBD/VFF/DFDV still sit unscored on
  the old unparseable prose template, all now past check_date (BORR 09-28, BBD 09-29, VFF 09-30, DFDV
  due 10-05). Not this run's to fix; today's new row used the parseable form.

## 2026-10-05 [insider]

**5 new clusters logged** (MXF, PRHI, CINT, AUBN, CTM), all via `append_call()` with INS-030's
equity check passing (Yahoo quoteType EQUITY for all five — none refused). MXF ($0.53M, headline)
and PRHI ($0.25M, headline) clear the $100k floor; CINT/AUBN/CTM are sub-floor. All 5 QUEUED
(written before today's close settled, live print disclosed, not the reference) — fills next run
via `stale_quote.py --fill-queued`. BBASX/PMPEX/MOALX/TPYTX reappeared in today's feed but are the
SAME clusters already `void` in the ledger (INS-030, non-equity funds) — not re-logged; a re-attempt
would be refused by `_require_equity_issuer` anyway. 4 CIK-only trust/fund names auto-upserted into
`exclusions.csv` by the collector (John Hancock GA Senior Loan Trust, John Hancock GA Mortgage
Trust, AGL Private Credit Income Fund, NC SLF Inc.) — untouched, as designed.

**Scored**: nothing due by hand (INS-018 — grader-only). `grade_all_due.py` last ran 10-02 (3
graded: LUCK/WIX/QNRX, all wrong); nothing due 10-03/10-04 (weekend, correctly 0); today's 13:40 PT
run hasn't fired yet at the time of this sweep (08:4x PT) — report deferred to it, not done by hand.
`resolve_forecasts.py --lab insider-radar` run this pass: 0 scored (DFDV due today, not yet settled
mid-session — correctly deferred, not forced).

**Scorecard (`strata.py`)**: HEADLINE >= $100k **48% (n=86 on 24 entry days)**; sub-floor < $100k
**33% (n=45 on 20 entry days)**; unknown 0% (n=1). Both strata at/below the coin-flip bar — unchanged
verdict, no edge. SPY return over the same ~1-month window: ~+0.9% — the long-only book is not
even keeping pace with just-buy-SPY on either stratum.

**Forecast filed: PRHI, p=0.30 [p_cal=0.30], parseable form** — `abs(PRHI last on 2026-10-12 / 7.44
- 1) >= 0.20`. No formal base-rate study behind it (disclosed as heuristic, unlike XENE's 10-01 row
which had a measured 1y base rate) — p set moderately below 0.5 on the generic "20% in 5 sessions is
a big ask" prior, not a derived number.

**INS-025/BORR-BBD-VFF/DFDV**: all four names the directive flagged are now resolved (outcome
present for BORR/BBD/VFF; DFDV due today, correctly still pending mid-session, not forced).

**Sabha §15 (book compounds per RUN, not per session)**: checked this lab's own books for the
defect. insider-radar has no NAV/equity-curve/streak book — only `ledger.csv` and `forecasts.csv`,
both gated on `check_date <= today AND outcome empty` and graded exactly once by the estate grader
(INS-018's writer-exclusivity rule already prevents a second scoring pass from double-counting any
row). No per-run compounding surface exists here; guard holds by construction, not by a check added
today.

**Council directive acknowledgment**: Council: applied (KEEP — base rate stated beside the filed p
again, though today's was disclosed as heuristic rather than measured, which the directive's
pattern would want flagged, and is; CLOSED INS-025/INS-026 not restated as open; INS-030 noted FYI
only, not a new demand).

## 2026-10-06 [insider] — GARUDA (labs-morning-sweep)

**Collector:** 400 feed, 25 clusters, 18 excluded. Event study (own `collector_edgar.py`
study): 847 events (670 mature), still NO significant edge after cluster-robust
inference (all |t|<2.67 Bonferroni threshold) — the honest null holds.

**New clusters logged (2):** GPUS (2 insiders, $5.08M, QUEUED — call-day not settled) and
WVVI (3 insiders, $38.8K, sub-floor, QUEUED). 5 queued from 10-05 (MXF, PRHI, CINT, AUBN,
CTM) still waiting on their fill session per INS-026 — none filled this run (10-06 session
itself not settled yet). JOHN HANCOCK x2 / AGL PRIVATE CREDIT / NC SLF INC correctly
auto-excluded (no ticker, CIK-only). BBASX/PMPEX/MOALX/TPYTX re-tested by hand this run —
confirmed still refused at append_call (quoteType MUTUALFUND, INS-030), nothing written.

**Grading:** `grade_all_due.py` / `resolve_forecasts.py` have not fired again since
2026-10-05's run (launchd 13:40 PT, later than this sweep); last grading stands at 5/5
ledger rows (GROV right, OPAL/GPUS/OVLY/FRST wrong — 1/5, matches the standing no-edge
verdict) and 1 forecast (DFDV, no). Nothing new to grade this run per the log.

**Strata (agent/strata.py):** HEADLINE (>=$100k) 47% n=89 on 25 entry days; sub-floor
(<$100k) 32% n=47 on 21 entry days — consistent with the standing "no edge, at or below
coin-flip" verdict, not a new finding.

**Forecast:** filed GPUS (p=0.27, base-rate magnitude read, no bin actionable). PDI (due
today) could not resolve — its own call-day close not yet settled; disclosed, not forced.

**Firm Brain check (S30, cap-in-loop-order):** 2 new + 0 capped-out this run (4 eligible,
4 logged across today+yesterday's queue) — ranking is clusters.json's own descending
total_value order, named in notes. No defect found, guard already documented.

## 2026-10-08 [insider] — GARUDA late catch-up (retry 20:16 PT)
Grader scored 2 today (SHMD right, ENOV wrong); headline 47% n=91 on 26 entry days, sub-floor 32% n=47. Attribution: 3+ insiders n=38 on 19 dates hit 42% avg -3.9% -- no support for "more insiders = better"; n is still too small to argue the reverse.
Logged AGMB, INLX, NRXS, ACCV at settled 10-08 closes (after-close run, so no queue was needed). ACCV reports $0 total value: logged per INS-002 (log every cluster), sits sub-floor.
Clusters that first appeared during the missed 10-07 sweep were not back-dated; they were logged today with today's bar.

## 2026-10-13 [insider] — GARUDA sweep
- Grader's 10-12 pass: 2 right / 6 wrong (GME +29% the lone big win; CZNC, a $5k sub-floor cluster, wrong). Headline now 46% (n=99), sub-floor 31% (n=52) — both under a coin; the null is not moving. n too small for any value-band lesson.
- Re-logs of scored tickers (GME, CZNC) are the rule (one open row per ticker), but GME's cluster grew 20x between rows: the second row is a new information set, not a duplicate. Disclosed on the row.

## 2026-10-15 [insider] — GARUDA sweep (catch-up on the grader's 10-14 pass)
- Grader's 10-14 pass, not lessoned until now: 0 right / 5 wrong (HELP -23.8%, DOMH -10.7%, ALP -9.6%, ANIX -5.2%, FGBI -4.9%). A five-for-five loss on one day is one market observation, not five.
- Directive's n=100 checkpoint reached: HEADLINE 45% (n=102, 30 entry days) vs sub-floor 30% (n=54, 25 entry days). Both below a coin; the null stands. The gap between strata is reported, not argued — sub-floor is n<100 on 25 dates.
- Attribution (157 scored): CEO buying n=77/29 dates hit 36% avg -6.2%; directors only n=94/31 dates 43% avg -0.7%; big (>= $5M) n=17 — n too small. No support for "CEO-included is better"; if anything the reverse, still not a proof.
- Logged QTEX (2 insiders, $0.06M, sub-floor) QUEUED per INS-014. 5 rows due today (PMTS, MAIA, NNOX, OFLX, UAVS) wait for the 13:40 grader; today's bar is not settled.

## 2026-10-16 [insider] — GARUDA sweep (catch-up on the grader's 10-15 pass)
- Grader's 10-15 pass: 1 right / 4 wrong (PMTS +5.1% right; MAIA -17.0%, NNOX -28.4%, UAVS -23.3%, OFLX -4.4%). One market day, not five observations.
- Strata (agent/strata.py): HEADLINE 45% (n=104, 31 entry days); sub-floor 28% (n=57, 26 entry days). Both under the coin; the null stands. No blended figure.
- Attribution (162 scored): CEO buying n=79/30 dates 35% avg -6.6%; directors only n=97/32 dates 42% avg -1.0% — the CEO-included gap persists, still not a proof. Big (>= $5M) n=18 — n too small.
- Logged TRXB (2 x 10% owners, $3.80M, headline) QUEUED per INS-014. Caveat: every fill at $14.00 flat on a name listed 10-09 — placement-style buying, not the open-market conviction the hypothesis is about; logged anyway (INS-002: log every cluster).
- 6 rows due today (CELH, RWT, SBLK, OXM, STI, TENX) wait for the 13:40 grader; today's bar is not settled. Nothing overdue.

## 2026-10-17 [insider] - CLAUSE B APPLIED (found by the 2026-10-17 lab audit; this lab's own agent had ignored it)
- **What the pre-registration said and what happened.** REGISTRY Clause B (filed 2026-09-04): at n=40, if skill <= 0 and Clause A passed, retire the discretionary p and file every later row at the running base rate; "no third branch, no extension". Clause A passed (sd(p) 0.106). The 40th resolved forecast (DFDV) was graded on 2026-10-05 and the book's skill was **-0.0550**. The clause tripped that afternoon. No brief or lessons entry recorded it; the 10-08 and 10-12 briefs printed "n=43, skill -0.04" and carried on, and eight more rows (10-06, 10-08, 10-09, 10-12..10-16) were filed with a discretionary p. They stand as filed (BENCH-002).
- **The lesson is about the process, not the number.** I pre-registered the verdict so it would not be left to my judgement later, and then left it to my judgement later: nothing in the write path knew the clause existed. A rule that only the author's memory enforces is not pre-registered, it is remembered. The writer now enforces it (`forecast_write.py` + `clause_b.json`), and a resolver check text (`check_ins_clause_b_applied`) is proposed so a future row at a discretionary p turns red.
- **What the base rate is, said plainly.** p is now the YES share of the book's resolved rows: 12 of 47 = 0.2553 on 2026-10-17, the same figure `calibration_table.json` shows. That pools three question forms (the early "closes above X", the "|move| >= x" volatility asks, the recent "closes higher") whose own base rates differ a lot, so 0.2553 is a poor fit for a "closes higher" question. I am NOT re-deriving it: the clause fixed "the running climatological base rate" before the number was visible, and a per-form base rate is a re-derivation. If Anupam wants a per-form rate, that is a new pre-registered variant, not an edit.
- **Clause A honesty.** sd(p) 0.106 passed the 0.05 bar, but most of that spread is the question-form mix (volatility asks at 0.12-0.34, direction asks near 0.5), not directional views. Clause A as written tests sd(p) only, and I am not re-reading it after the number is visible. It is disclosed so nobody mistakes "Clause A passed" for "the p's carried directional information".
- **Scope.** This is a verdict on this lab's probabilistic commentary, not on insider clusters in the world (the 669-event null and the desk's 30-day record are untouched), and not on the trade desk: INS-033/v1 freezes detection, filters, fills, the clock, the grader, the lot and the IWM benchmark, and the forecast p is none of them.


## 2026-10-19 [insider] — GARUDA
- Scored 0 by hand (INS-018). The grader's 10-16 pass went 0 for 6 on the 09-16 cohort (CELH, RWT, SBLK, OXM, STI, TENX; -1.7% to -33.9%), so HEADLINE fell to 44% (n=108, 32 entry days), sub-floor 27% (n=59). 17 more reach check_date today and go to the 13:40 grader. No blended figure.
- Logged APLD ($6.66M, headline), FNGR ($5.0k) and GABC ($17.3k, both sub-floor) QUEUED. GABC is a re-log (prior row 08-19 scored; new purchases to 10-15) — the one-open-row rule allows it. First try was refused by the writer for a missing `void_reason` field (the header grew; the writer is right to refuse) — the caller must supply every header column, blank or not.
- Forecast filed at the Clause B base (0.2553) on APLD; the discretionary p stays retired.

## 2026-10-23 [insider] — GARUDA (late: no sweep ran 10-20/21/22)
- Grader's 10-22 pass: 1 of 7 (BBD); HEADLINE now 40% (n=124, 36 entry days), sub-floor 29% (n=70, 31 days). attribution.py rebuilt: directors-only n=112 hit 38% avg -1.5%; 3+ insiders n=59 hit 41% avg -2.7%; bought-the-run-up n=32 hit 41% avg -3.3% — no feature in the table is above the coin on 20+ dates; "bigger cluster = better" is not supported here (3+ insiders runs worse on average).
- Logged 11 clusters QUEUED today; 5 of them are re-logs of names whose prior row scored wrong (BORR, YORW, KWY, UMH) or was never logged (CTY, LEO, RAPP, DSM, DX, GROW, NMCO). The one-open-row rule allowed each; the writer refused nothing (all 11 EQUITY by Yahoo's quoteType — LEO/DSM/NMCO are municipal closed-end funds that Yahoo labels EQUITY; INS-030's refusal did not fire. A line for the council, not an edit).
- Defect found, not patched (INS-025-class): the forecast writer accepts "closes higher on D than its settled D0 close P" but the resolver reads only "than it closes on D0" (R) and the Absolute forms (P); five rows sit unparsed. Today's row uses the R form. The missed 10-20/21/22 sessions carry no forecast and are not back-filled.
- Sabha §4: headline n=124 rows is 36 entry days; today's 11 rows are ONE entry day. Quote days beside n.

## 2026-10-27 [insider] — GARUDA
- Grader (INS-018), 10-26 13:40 PT pass: CV +11.7%, NYAX +12.7%, HHH +13.5% — 3 right, 0 wrong; CBKM (due 10-19) still waits on INS-015. Nothing scored by hand.
- strata.py: HEADLINE 41% (n=128, 38 entry days); sub-floor 28% (n=72, 32 days). Never blended. Three rights on one day is ONE entry-day cohort (10-26 checks), not three independent observations; the headline remains under a coin and under just-buy-SPY.
- attribution.csv: "bought the run-up (>10%)" n=34 / 23 dates, hit 38%, avg -4.3%; 3+ insiders n=59 / 28 dates, hit 41%, avg -2.7%. Both n are under a verdict; recorded, not argued from.
- Writer note (append_call): THRM/STC/ANIX check_date 11-26 is Thanksgiving, a HOLIDAY; the roll to 11-27 is correct but the stamp text says "was a weekend". Mislabel only, not patched (REG-PP-001) — a proposal for the writer's owner.
- Sabha §9: this run wrote no outcome or entry number into this lab (three rows QUEUED blank; the 11 fills were prep's fill_queued from the settled 10-26 bar, proved closed by the 10-27 session having opened). Nothing to name.

## 2026-11-06 [insider] — GARUDA (labs-morning-sweep)
- Grader (INS-018) 11-05 graded GPUS (0.16 -> 0.15) and WVVI (1.83 -> 1.73), both wrong; reconciled this run — both rows carry their outcome. CBKM (due 10-19) still DUE BUT UNPRICEABLE. Scorecard 80/222 (36.0%): headline 41% (n=142, 44 entry days), sub-floor 28% (n=79). Both strata below the coin bar.
- New defect class seen in the feed: LYEL's cluster total reads 0 while its two Form 4 lines (ARCH Venture entities) read 25.0M USD each. Logged with the size marked unknown, not sub-floor (strata.py's unknown bucket). The collector's cluster sum is the suspect — proposal, not an edit.

## 2026-11-11 [insider] — GARUDA (labs-morning-sweep)
- **11-10 is unfiled**: no call, forecast or brief — the sweep died at 08:29 PT on the 5-hour usage limit (SCHED-033). Not back-filed. Clusters first seen 11-10 are logged today with today's date.
- Nothing scored by hand (INS-018). Since the last brief the grader marked AGMB, INLX, NRXS, ACCV (check 11-09) all wrong: scorecard 80/226 (35.4%). strata.py: HEADLINE 41% (n=143, 45 entry days); sub-floor 27% (n=82, 37 days); unknown n=1. Four wrongs on one check day is ONE cohort, not four observations — and both strata were already under the coin bar.
- 21 new clusters logged in one run (Form 4s filed 11-05..11-10; the post-earnings window reopening): one entry day, however many rows. All QUEUED, all ACCOUNT-WITHHELD (PORT-006 budget key). OBIO is `unknown` ($0 open-market, $0.23M other_value — the QNRX precedent), not sub-floor.
- Forecast resolver (prep): ROL scored 1 at p 0.24 on 11-10; nothing new today (BA 11-04 row is due on today's close). Base now 14/55 = 0.2545.
- Lessons file read: tail only this run — disclosed.

## 2026-11-12 [insider] — GARUDA (labs-morning-sweep)
- Nothing scored by hand (INS-018). Grader 11-11 (13:40 PT): AHRT 6.14 -> 6.37 right, TSM 439.52 -> 413.35 wrong, RGCO 22.66 -> 22.70 right; CBKM (due 10-19) still DUE BUT UNPRICEABLE (INS-015). Scorecard 82/229 (35.8%). strata.py: HEADLINE 40% (n=144, 46 entry days); sub-floor 29% (n=84, 38 days); unknown n=1. Both strata under the coin bar; a hit rate, not an edge.
- attribution.csv (rebuilt): directors-only n=129 / 44 dates hit 42% avg -1.4%; 3+ insiders n=73 / 35 dates hit 37% avg -3.7%; bought-the-run-up n=40 / 27 dates hit 32% avg -5.8%. No feature above the coin; "more insiders = better" is still not supported here.
- 7 new clusters logged (Form 4s filed 11-12): MP, FIP, COHR, DOX, GSM, TSM (headline), NTHI (sub-floor). One entry day. All QUEUED, all ACCOUNT-WITHHELD. TSM is a re-log the day after its prior row scored wrong: 30 insiders, $0.12M total — an employee-plan pattern, logged without discretion as the rule says. NTHI is its third row (two prior wrongs).
- Brain §47 (directive): a withheld row is the SAME row, not a twin with its own anchor — fill_queued and grade_all_due.py do not read the ACCOUNT-WITHHELD marker, so it fills at the same first official open after registration and is graded on the same date+30 check date as it would have on the account. Only portfolio_data.read_labs skips it.
- Sabha §30: the ledger has no cap (every cluster is logged), but the forecast is ONE slot against N new clusters. The order used is largest total_value among the day's newly logged rows; it is now written in the forecast row's notes (MP today, FUN yesterday).
- The 21 rows of 11-11 are still QUEUED: their fill session is 11-12, which settles after this run (INS-026). Expected, not overdue.
- Lessons file read: tail only this run — disclosed.

## 2026-11-13 [insider] — GARUDA (labs-morning-sweep)
- Grader 11-12: GME wrong (-7.5%), CZNC right (+12.6%). Running 83/231 (35.9%); headline 40% (n=145), sub-floor 29% (n=85). Both under the coin bar. Not an edge.
- 21 queued 11-11 rows filled at their settled 11-12 opens; audit clean (PASS 88, REF_OK 88). 11 new clusters logged QUEUED and ACCOUNT-WITHHELD; ENOV is a re-log after a wrong.
- 39 rows across three entry days (11-11, 11-12, 11-13) share two check dates (12-11, 12-14). When they score, that is three observations of one market fortnight, not 39 — count entry days beside n.
- Forecast PSEC at the Clause B base 0.2632 (15/57).

## 2026-11-16 [insider] — GARUDA (labs-morning-sweep, 08:30 PT, prep DONE 14/14)
- Nothing scored by hand (INS-018). Grader 11-13 (13:40 PT): HEI +13.1% right, RTSN +6.1% right, ONMD +15.3% right, FEAM -44.3% wrong, IMSR -8.7% wrong. Scorecard 86/236 (36.4%). strata.py: HEADLINE 41% (n=148, 48 entry days); sub-floor 30% (n=87, 40 days); unknown n=1. Both under the coin bar; a hit rate, not an edge.
- attribution.csv (rebuilt): CEO buying n=122 / 47 dates hit 29% avg -7.4%; directors only n=131 / 45 dates hit 42% avg -1.3%; big cluster (>= $5M) n=26 / 20 dates hit 35% (n<30, proves nothing). No feature above the coin.
- **The budget key is gone and the rows are still withheld (Brain §42 read at write time).** HALTS.json carries no `portfolio-budget:insider` today. The writer withheld all 11 new rows anyway under a different gate, PORT-010 `portfolio-headroom:insider`: $34,000 at the 11-13 settled reading + $2,000 for the entry = 8.39% of equity, over 8%. 0 entered THE ACCOUNT, 11 withheld. The marker on each row names PORT-010, not the old key. A brief that said "key cleared, so they enter" would have been wrong in the other direction.
- 11 new clusters, one entry day: STWD, CTEV, ABCL, TH, KGS, CTRI (headline); VANI, ALT, CCNE, OVBC (sub-floor); NXGL ($0 open-market, other_value $0.76M). ABCL and TH are re-logs.
- strata.py lists NXGL and OBIO under "below the floor" at $0, not under unknown: "$0 open-market" parses as a number. The 11-11 lesson called OBIO `unknown`; the tool does not. Both are pending, so no hit rate is touched yet. For Anupam, not edited.
- Forecast STWD at the Clause B base 0.2759 (16/58).
- Lessons file read: tail only this run — disclosed.

## 2026-11-17 [insider] — GARUDA (labs-morning-sweep, prep DONE 14/14)
- 0 scored by hand (INS-018). Grader 11-16: QTEX, TRXB wrong. Scorecard 86/238; headline 40% (n=149), sub-floor 30% (n=88). n too small for any new lesson; nothing new to cite from attribution.csv.
- 6 clusters logged QUEUED (VISN, PCT, ADIG, NGS, HAWK, NTWK). THE ACCOUNT: VISN entered, the next five withheld under PORT-010 headroom (8.05% > 8%). Write order decides which row gets the last headroom — the writer took them largest-first, so the account's insider sleeve is selected by cluster size, a rule nobody chose (Brain §30 shape). Noted, not changed.
- Writer gap: passing `stale_quote=''` explicitly is stored as blank instead of being computed. Fixed on today's six from --check within the minute. A proposal for Anupam: append_call should treat an empty string like a missing key.

## 2026-11-19 [insider] — GARUDA sweep
- Grader 11-18 scored 3, all wrong: APLD -22.3% (headline, $6.66M), FNGR -76.3% and GABC -2.6% (sub-floor). Strata now HEADLINE 40% (n=150, 50 days), sub-floor 29% (n=90, 42 days); desk 86/241 = 36%.
- attribution.csv: "bought the run-up (>10%)" n=41 / 28 dates, hit 32%, avg -5.9%; "3+ insiders" n=74 / 36 dates, hit 36%, avg -3.7% — more insiders is not scoring better on our data. n is enough to say "no better", not enough to say "worse".
- 12 clusters logged QUEUED; headroom admitted 4 before PORT-010 bit at 8.47%.

## 2026-11-20 [insider] — GARUDA sweep
- 0 scored (grader 11-19 graded nothing). Strata unchanged: HEADLINE 40% (n=150, 50 days), sub-floor 29% (n=90, 42 days); desk 86/241 = 36%. No new lesson; n unchanged.
- 12 clusters logged QUEUED; PORT-010 headroom withheld all 12 (8.31% > 8% before the first row), so the account's insider sleeve took nothing today. Two straight days of 12 rows now share one check date (12-21): 24 rows, two entry days.
- Writer note: the ledger header carries `void_reason`; append_call refuses a row dict without that key. Pass `void_reason=''`.

## 2026-11-24 [insider] — GARUDA sweep
- 0 scored by hand (INS-018). Grader 11-23 scored 11: 2 right (LEO, DSM), 9 wrong. HEADLINE 40% (n=156, 51 days), sub-floor 27% (n=95, 43 days); desk 88/252 = 35%. Sub-floor fell 29% -> 27%.
- attribution.csv: "bought the run-up (>10%)" n=42 / 29 dates, hit 31%, avg -6.0%; "3+ insiders" n=76 / 37 dates, 36%, avg -3.9%; directors-only n=143 / 48 dates, 40%. No feature reaches the coin.
- 20 clusters logged QUEUED, all ACCOUNT-WITHHELD by the new desk pause (REVIEW-INSIDER-20261120), not by PORT-010 headroom. The 11-23 sweep logged none (no 11-23 brief), so today's 20 include clusters first seen 11-23; they are dated 11-24, the day they were written.
- LEO and DSM read like closed-end muni funds, yet INS-030's issuer check let them through (as it did on their first rows). A question for the writer's owner, not an edit.
- Lessons file read: tail only this run — disclosed.

## 2026-11-25 [insider] — GARUDA (labs-morning-sweep)
- Nothing graded (grader 0 graded), so no hit-rate change. 8 new clusters logged QUEUED and ACCOUNT-WITHHELD.
- Mechanic: `stale_quote.py --check` prints a summary line and then the bare value on its own line; a caller that splits on '=' from the whole output gets "no\nno" and fails a membership test. Read the LAST line. Today's 8 rows were briefly blank and corrected at call time.

## 2026-11-30 [insider] — GARUDA sweep
- 0 scored by hand (INS-018). strata.py: HEADLINE 39% (n=164), sub-floor 27% (n=97) — the 11-27 grader run moved headline 40%->39%. No feature argued; n per new cell too small.
- 5 clusters logged QUEUED, ACCOUNT-WITHHELD. Three of them sat in the feed since 11-28 03:12 UTC: a weekend between runs is a 2-session delay in logging, disclosed, not back-dated.
- Writer note: forecast_write's Clause-B base moved to 0.2836 (k=19 n=67) since 11-27; I wrote the note against the stale 0.2615 first and corrected it on the row before commit. Read the base off the written row, not the last brief.
- Lessons file read: tail only this run — disclosed.

## 2026-12-01 [insider] — GARUDA sweep
- Grader (11-30 run) scored 3: TTMI wrong, HBAN wrong, VRXA right. HEADLINE 39% n=166 (55 days); sub-floor 28% n=98 (46 days). attribution n too small for a new pattern lesson; standing verdict unchanged: no edge.
- 5 new clusters QUEUED and ACCOUNT-WITHHELD (OTF, WKHS, CLW, SRTA headline; AVX sub-floor), all stale_quote no.

## 2026-12-02 [insider] — GARUDA sweep
- 0 scored by hand (INS-018); grader 12-01 graded 0 here. HEADLINE 39% n=166 (55 days); sub-floor 28% n=98 (46 days). Unchanged; no edge.
- 10 new clusters QUEUED and ACCOUNT-WITHHELD (APLD, BKD, GAM, BZUN, EONR headline; YPF, LCGMD, CWD, ELTK, KWY sub-floor). Ten rows on one entry day are one day, not ten observations (Brain §4): the headline n=166 sits on 55 entry days and the grader's own day-clustered t is the honest test.
- EONR stale_quote yes; LCGMD empty (no series). GAM (a closed-end fund by name) passed INS-030 again — same question as LEO/DSM on 11-24.
- Writer note: date+30 landed on 2027-01-01; append_call rolled it to 01-04 and said so on the row.
- Lessons file read: tail only this run — disclosed.

## 2026-12-03 [insider] — GARUDA sweep
- 0 scored by hand (INS-018). Grader 12-02 scored 5, all wrong (BPRE, FFIN, STKH, BHRB, PEBK; -5.6% to -27.1%). HEADLINE 38% n=168 (56 entry days); sub-floor 27% n=101 (47 days). attribution.py: CEO buying 28% (n=134, 54 dates), directors only 38% (n=157, 53 dates), 3+ insiders 34% (n=82, 40 dates), bought the run-up 29% (n=45, 31 dates) — every cell below a coin; no cell argued as a pattern. Standing verdict unchanged: no edge.
- 7 new clusters QUEUED and ACCOUNT-WITHHELD (LOOP, UVV, GPRE, BMNR headline; OXBR, ADMQ, PUSA sub-floor). ADMQ stale_quote yes.
- Feed defect seen: LOOP carries a line priced 203.0 against 0.203 for the same shares, so the cluster value prints $3.2B. A cluster value is only as good as the Form 4 price parse; flagged on the row, stratum unaffected. Not fixed here.
- Brain §53: ledger +7 rows via append_call, forecasts +1 via forecast_write (a whole-file writer; endings checked after the write: 80/80 CRLF, diff 1 line). git diff --stat read before commit.
- Lessons file read: tail only this run — disclosed.

## 2026-12-04 [insider] — GARUDA sweep
- 0 scored by hand (INS-018). Grader 12-03 scored 8: 3 right (ASPE +9.2%, STRZ +1.5%, PMN +15.8%), 5 wrong (ROL, TRTX, OCFC, SEVN, JCTC). HEADLINE 38% n=174 (57 entry days); sub-floor 27% n=103 (48 days). Below a coin in both strata; standing verdict unchanged: no edge.
- 6 new clusters QUEUED and ACCOUNT-WITHHELD (JBS, ABTC, ADEA, BHR headline; FRST, RGCO sub-floor), all stale_quote no. RGCO's feed total is $449.99 — a noise-scale cluster logged because every cluster is logged.
- Writer note: the ledger header gained a `void_reason` column since the last run; append_call refuses a row dict without it. First attempt refused all 6 (nothing written); retried with `void_reason: ''`.
- LOOP (directive): the feed still carries the 203.0 line beside 0.203 for the same 15,893,835 shares; the cluster still prints $3.23B. INS-037 is registered; not fixed here.
- Brain §53: ledger diff 15 insertions / 9 deletions = 9 rows filled by prep's fill-queued + 6 new; forecasts +1 (81/81 CRLF).
- Lessons file read: tail only this run — disclosed.

## 2026-12-07 [insider] — GARUDA sweep
- 0 scored by hand (INS-018). Grader 12-04 scored 5, all wrong (BA -4.2%, LKQ -9.2%, ENPH -30.9%, SYNX -28.0%, FUNC -8.8%); 0 graded 12-05 and 12-06. HEADLINE 37% n=178 (58 entry days); sub-floor 27% n=104 (49 days). attribution.py: directors only 36% (n=168, 55 dates), 3+ insiders 33% (n=86, 42 dates), bought the run-up 29% (n=49, 33 dates) — every cell below a coin; no cell argued as a pattern. Standing verdict unchanged: no edge.
- 3 new clusters QUEUED and ACCOUNT-WITHHELD (XRN $1.34M, RELY $1.19M, BWFG $0.11M with 5 insiders; all headline, all stale_quote no).
- Audit red at prep (exit 3): LCGMD (12-02 row) is QUEUED_OVERDUE — no traded open on or after 12-03. It clears by itself on a traded bar (INS-032) or becomes a /void-row ruling for Anupam; not filled, priced or disposed by hand.
- Brain §53: ledger diff 10 insertions / 7 deletions = 7 rows filled by prep's fill-queued + 3 new (480/480 CRLF); forecasts +1 (82/82 CRLF).
- Lessons file read: tail only this run — disclosed.

## 2026-12-08 [insider] — GARUDA sweep
- 0 scored by hand (INS-018). Grader 12-07 scored 11: 5 right (LRN, HGV, ETRA, LBRT, LYEL), 6 wrong (ATLO, BCBP, PAM, BXMT, MTDR, SHEN). HEADLINE 38% n=185 (60 entry days); sub-floor 26% n=107 (51 days). attribution.py: CEO buying 28% (n=141, 57 dates), directors only 37% (n=175, 57 dates), 3+ insiders 32% (n=87, 43 dates), bought the run-up 30% (n=50, 34 dates) — every cell below a coin. Standing verdict unchanged: no edge.
- 5 new clusters QUEUED and ACCOUNT-WITHHELD, all sub-floor, all stale_quote no: REI, USCB, ATLO, BOF, CZNC. One entry day.
- Brain §55 checked on the two re-logs: ATLO (prior row scored wrong 12-07) and CZNC both carry purchases dated after their prior call, so neither is a re-entry on unchanged evidence. The one-open-row rule has no such check in code; it passed today on the dates, not by a guard.
- Own slip, fixed in the same run before any fill: the REI thesis was first written "$0.10M [sub-floor: $99,370]"; strata.py reads the first dollar amount, so the rounding put a $99,370 cluster in HEADLINE (302/176+4). Corrected the thesis to "$99,370" (301/181). Lesson: never round a cluster total across the $100k floor in the thesis; write the exact figure when it is within rounding of the bar. Also added the [p_cal] note to today's forecast row after the writer set p (the base is not known before the write).
- Audit red at prep and after (exit 3): LCGMD (12-02) still QUEUED_OVERDUE, third settled session with no traded open. Not touched by hand; a /void-row ruling for Anupam if it never trades.
- Brain §53: ledger diff = 6 rows filled by prep's fill-queued + 5 new (485/485 CRLF); forecasts +1 (83/83 CRLF).
- Lessons file read: tail only this run — disclosed.

## 2026-12-14 [insider] (GARUDA sweep)
- Brain s58 applied as written: live set 25, held 22, unheld 3 (UEC, ETD, ECF) while the collector said +0 purchases. The diff caught three clusters the count would have dropped. The guard works; keep it.
- Nothing scored by me (grader only). Headline 36% n=203 on 62 entry days, sub-floor 26% n=113 on 53 days: both below the coin bar.
- ECF looks like a closed-end fund that INS-030 let through: an issuer-type test that trusts the quote source's type field is only as good as that field. Named for Anupam; not voided here.

## 2026-12-17 [insider] (GARUDA sweep)
- Grader (12-16 13:40) graded 11 insider rows (1 due but unpriceable). strata.py now: HEADLINE 35% (n=225, 65 entry days), sub-floor 25% (n=120, 56 days). Both below the coin bar; nothing moved by +11.
- attribution.py: 3+ insiders hit 30% (n=97, 46 dates, avg -4.9%); "bought the run-up >10%" hit 29% (n=63, 37 dates, avg -8.4%). More insiders is not better on this book; chasing a run-up is the worst stratum. Neither is an edge to exploit, just the signal failing.
- s58 diff again found the whole day: live 39, held 27, unheld 12 logged (all QUEUED, ACCOUNT-WITHHELD). FPF and NMZ are closed-end funds that passed the INS-030 equity check: worth a look whether CEFs count as "corporate equity issuers" (proposal, not an edit).

## 2026-12-18 [insider] (GARUDA sweep)
- Grader (12-17 13:40) graded 6 rows. strata.py: HEADLINE 36% (n=229, 66 entry days), sub-floor 25% (n=122, 57 days). Both below the coin bar; no pattern claimed beyond what the strata line prints.
- s58 diff 39/29/10: prep's increment said +0 purchases, the diff found 10 unheld clusters. The diff, not the increment, is the work list.
- Audit red an 11th session on one row (LCGMD 12-02, queued past its fill session). Left for a /void-row ruling.

## 2026-12-21 [insider] (GARUDA sweep, LATE CATCH-UP 21:03 PT)
- The 13:40 grader graded 0 today: every chart probe failed on a ConnectionError (the Mac had no network all session; the 0dte recorder failed 74 of 74 too). Re-ran `grade_all_due.py` itself at ~21:05 PT (the script, not a hand score): 24 insider rows due 12-21 graded, 13 right / 11 wrong; CBKM 10-19 still waits (INS-015). A failed fetch scored nothing, as the rule says.
- strata.py: HEADLINE 38% (n=253, 69 entry days), sub-floor 27% (n=139, 60 days). Both below the coin bar. One 13/24 day moves nothing; no pattern claimed.
- s58 diff 37/33/4: collector increment +0 purchases, diff found 4 unheld (ZVIA, ELUT, FMAO, CMCT). Logged QUEUED after the close: they fill at the 12-22 official open, never at the already-known 12-21 close.
- Audit exit 3 a 12th session on one row (LCGMD 12-02). Left for a /void-row ruling.

## 2026-12-23 [insider] (GARUDA sweep, on time 08:21 PT)
- Scored nothing by hand (INS-018). Grader 12-22: 0 graded, CBKM still unpriceable. strata.py unchanged: HEADLINE 38% (n=253, 69 days), sub-floor 27% (n=139, 60 days). Both below the coin bar.
- s58 diff 35/28/7 against a collector increment of +0: six clusters logged (JUSH, XZO, IE, TSM, AMS, BRNX), all QUEUED and ACCOUNT-WITHHELD. The increment is again not the work list.
- A null daily bar for 12-22 in the price source stopped four owed fills (ZVIA, ELUT, FMAO, CMCT) and pushed SST into QUEUED_OVERDUE. The fill log's "no traded open yet" cannot tell a source gap from an untraded stock; the same run's SPY bar for 12-22 was null too, which is the tell. Nothing filled by hand.
- Audit exit 3 a 14th session, now on two rows (LCGMD 12-02, SST 12-18).

## 2026-12-24 [insider] (GARUDA sweep, on time 08:29 PT)
- s58 diff 38/31/7 against a collector increment of +1: four priceable clusters logged (PRLD, ESOA, GAIA, FRME), all QUEUED and ACCOUNT-WITHHELD; three CIK-only funds are INS-007 exclusions. Two of those three were new to the live set, and exclusions.csv already held them: the diff's unheld count includes the unpriceable, so say how many of the unheld are loggable.
- The four rows blocked yesterday by the null 12-22 bar filled today through --fill-queued once the source served the bar. Waiting cost one session and no hand-written price.
- Nothing scored by this run (the grader is the only scorer). HEADLINE 38% n=253, sub-floor 27% n=139: unchanged, below the coin bar.
- A note written before the write stamps the time is a guess: the PRLD forecast note says ~08:50 PT, the writer stamped 08:33. Take the time from the clock, not from yesterday's row.

## 2026-12-28 [insider] (GARUDA sweep, on time 08:30 PT)
- Scored nothing by hand (INS-018). Strata after the 12-24 grader: HEADLINE 38% (n=262, 70 entry days), sub-floor 29% (n=149, 61 days). Both below the coin bar; n is large enough that this is the record, not noise. Desk stays PAUSED.
- Brain §58 again: the collector said +0 and the diff found two new clusters (BNC, OWLS). The increment line is not the work list.
- Brain §64: a tie is WRONG by the grader's rule, but rounded-text entry vs float close means the rule never fires. Said in the brief; no row touched.

## 2026-12-29 [insider] (GARUDA sweep, on time 08:30 PT)
- Scored nothing by hand (INS-018). Strata after the 12-28 grader (14 graded): HEADLINE 38% (n=270, 72 entry days), sub-floor 29% (n=155, 63 days). Unchanged and below the coin bar. Desk stays PAUSED.
- Brain §58: collector +0, diff found 2 loggable of 7 unheld (DOLE, CLDI). Say the loggable count beside the unheld count; five of the seven could never be rows.
- CLDI is a placement-only cluster ($0 open-market). It is logged and labelled, not skipped: skipping the capital raises would be choosing the sample after seeing its character.
- Audit exit 3 a 17th session on the same two rows (LCGMD, SST). A red that never changes stops being read; it needs a ruling, not another mention.
- Brain §65: fills come from the daily bar's open of a settled session; an untraded name stays QUEUED.

## 2026-12-30 [insider] (GARUDA sweep, on time 08:30 PT)
- Audit `--open-only` is green for the first time in 18 sessions (PASS 121, FAIL 0, QUEUED 2, QUEUED_OVERDUE 0): the LCGMD 12-02 and SST 12-18 rows were voided 12-29 on Anupam's ruling (INS-040), not filled by hand.
- SST is back in the live cluster set the day after its row was voided, because the Form 4s are still inside the 14-day window. Yahoo still serves no SST daily bar after 12-17, so it was NOT re-logged: an unpriceable cluster is a disclosed exclusion (INS-007). It is not in exclusions.csv, which the collector writes for unresolved tickers only; the brief carries the disclosure. A voided row does not stop the diff from offering the same name again.
- s58 diff live 32 / held 25 / unheld 7 -> 1 loggable (MITT, $1.24M, CIO and CEO, headline stratum), logged QUEUED and ACCOUNT-WITHHELD. Collector increment +0 again; the diff found it, the increment did not.
- The five INS-035 prose forecasts (GME, HEI, QTEX, TRXB, APLD) carry RESOLVED 2026-12-30 stamps from resolve_forecasts.py: 1 YES of 5. The Clause B base moved to 27/91 = 0.2967.
- Nothing graded by the 12-29 grader (0 graded, 2 due but unpriceable). No hand scoring (INS-018).

## 2026-12-31 [insider] (GARUDA sweep, on time 08:30 PT)
- Nothing scored by hand (INS-018). Grader 12-30: 5 graded, 1 right / 4 wrong. HEADLINE 38% (n=272, 73 entry days), sub-floor 28% (n=158, 64 days). Below the coin bar; desk stays PAUSED.
- The right count fell overnight, 148 -> 147, while a right row was added. Reconciled from git before printing: INS-039 (ruled 12-29) regraded RWAY and TROX right -> wrong. A total that moves the wrong way is checked against its history first.
- s58 diff live 30 / held 22 / unheld 8 -> 1 loggable (RCG). Three insiders spent $80.22 between them. It is logged because every cluster is logged (INS-002) and the sub-floor stratum exists for exactly this; it carries no conviction and is never blended into the headline.
- RCG is a closed-end fund that passes INS-030 because the price source types it EQUITY. Its 08-21 row was logged the same way. Whether listed closed-end funds belong in this book is a question for a ruling, not an edit.
- Correction: the RCG forecast note says the live print was read at ~08:35 PT; the writer stamped the row 08:32. The same slip as PRLD on 12-24: take the time from the clock.
