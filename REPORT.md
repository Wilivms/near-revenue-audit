<!-- Generated from docs/templates/REPORT.md by `make docs`; edit the template, not this file. -->
# NEAR Revenue Audit: the thesis

*Data to 2026-11-12 (first draft 2026-10-30). Every figure in this file is rendered from `data/processed/` by `make docs`. Live figures: [near-revenue-audit.vercel.app](https://near-revenue-audit.vercel.app). Working notes, dead ends and corrections: [`RESEARCH_LOG.md`](RESEARCH_LOG.md). Hypotheses, written before the tests: [`HYPOTHESES.md`](HYPOTHESES.md). Not investment advice.*

## The question

NEAR Intents now earns protocol revenue, and since 2026-02-23 that revenue buys NEAR. The public story is that this will make NEAR scarce. We asked three things:

1. Is the revenue **real**: does what is reported actually reach NEAR's wallets?
2. Is it **durable**: who pays it, how concentrated is it, and does it depend on incentives?
3. Does it **matter for the token**: does it offset the NEAR that is issued every day, now or by end-2027?

## The answer in five lines

- **Real.** Rebuilt from the chain, captured revenue matches DefiLlama within 0.8% ($8.09M since the fee switch), and NEAR's own revenue dashboard, published after this rebuild, agrees within 0.16% on the NEAR received by the three wallets. Almost nothing has left the wallets (57,037 NEAR, 1.3% of what they received, traced to corrections returned to the bridge operator).
- **Growing, but partly bought.** NEAR's cut of volume more than doubled between August and October (2.2 to 5.5 bps). The largest identified driver is **confidential swaps**, which went from 13% of Intents volume to 41% and pay NEAR more than public swaps: about 5.5–11 bps against 1–3, depending on the method. That surge coincides with an airdrop campaign (NEAR@3.33) that rewards confidential balances and swaps; the timing fits, but the data cannot prove the campaign caused it. Its first drop cost about $1.39M in NEAR, a third to a half of the revenue the channel brought. In the first full week of November, with confidential TVL 26% below its peak, the take fell back to 3.9 bps.
- **Not owned.** On 1Click, integrators keep about 92% of the fee pool. The largest one (SwapKit, 39% of volume, 75% of app fees) pays NEAR under 0.1% of its revenue. 39% of NEAR's 1Click revenue comes from users without an integrator.
- **Too small for the supply story.** Buybacks offset about **one sixth** of issuance: 15 NEAR bought back for every 100 issued since February on this audit's count, 16 on NEAR's own. Market cap is **205x** annual captured revenue; break-even needs **41x**, or **64x** once the issuance cut approved on 2 November is fully phased in.
- **Still true at end-2027 in the base case.** In 10,000 simulated paths, buybacks offset a median 18% of 2027 issuance (20% with the issuance cut); there is a 7% chance that 2027 is net deflationary (7% with the cut). Break-even needs about $639M of daily volume at today's take, against about $127M now.

## Evidence

### 1. The revenue is real

| Check | Result | Where |
| --- | --- | --- |
| Reported revenue reaches NEAR's wallets | $8,087,549 rebuilt from NearBlocks vs $8,149,355 on DefiLlama (ratio 0.992, 2026-02-23 to 2026-11-12); each complete month within -5% to +4% | log 2, `make revenue` |
| Scope | Three wallets, not one: buyback multisig (61%), front-end fund (32%), 1Click fund (7%) | log 2 |
| NEAR's own dashboard agrees | All-time NEAR received by the same three wallets: 4.346M rebuilt vs 4.339M on revenue.near.org (0.16% apart) | log 29, `make official` |
| Bought NEAR stays put | 57,037 NEAR (1.3% of all NEAR received) left; both outflows forwarded to `bridge-mng.near` the same day, one DAO proposal titled "Fees accrued by mistake" | log 3, 9 |
| Executed at market | Front-end fund conversions: +0.04% vs market, volume-weighted | log 4 |
| It does not move after the fact | The same rebuild run on each of 5 dated wallet snapshots (2026-10-29 to 2026-11-13): 0 of 1,143 complete-day readings changed. DefiLlama's gross fees for the latest day were revised up to ×185 (2026-11-10: $1,611 → $297,452) and NEAR's dashboard, fed the same way, up to ×185; both settle after 3 days, revenue after two (at most 5.8%) | log 56, `make revisions` (F16) |

Two caveats. First, NEAR's dashboard also publishes a monthly revenue series, and it runs about **21% above** the NEAR that reaches the three wallets it lists (ratio 1.14 to 1.33 each month since July; 21% more in dollars over March–October). The ratio is stable, so trends agree, but where the difference goes is not visible on-chain from these wallets; the question has been put to NEAR (log 32). This audit counts only what reaches the wallets.

Second, the reading of "buyback". The front-end fund holds about 2.0M NEAR (47% of all NEAR captured to date). It is a Sputnik DAO whose members' account names point to Aurora. It has not sold, but nothing on-chain commits it not to. It has paid $2.45M in stablecoins to three `aurora…` accounts ($2.05M to `auroraliqsupport.near`, four 50,000 USDC invoices to `aurora…` DAO accounts), $657k of it after the buyback programme began; payments to an operating partner would fit, and the proposals give no further detail (Rule or choice, below; every payment in the appendix). **Bought is not retired.**

**Why the buyback wallet gets only 67% of what is called "buyback".** DefiLlama reports $8.15M of holders revenue from the fee switch to 2026-11-12, which reads as NEAR bought back. Decomposed to the dollar:

| Step | Amount | Share of DefiLlama's figure |
| --- | --- | --- |
| DefiLlama holders revenue | $8.15M | 100% |
| − pricing and day boundaries (DefiLlama's prices against daily prices on the rebuilt flows) | $61.8k | 0.8% |
| = NEAR received by the three revenue wallets | $8.09M | |
| − front-end fund (a DAO treasury, not a buyback wallet) | $2.59M | 32% |
| − 1Click fund (counted where it first arrives) | $550.05k | 7% |
| = paid straight into the **buyback multisig** | **$4.95M** | **61%** |
| + the 1Click fund's NEAR, forwarded to the multisig later (Rule or choice, below) | $550.05k | 7% |
| = **ends in the buyback multisig** | **$5.50M** | **67%** |

The gap is not missing money: about a third sits in the front-end fund, which is not a buyback wallet, and under 1% is pricing. "Buyback" in the dashboards means "revenue"; only part of it reaches the wallet that holds bought NEAR.

**To a fraction of a NEAR** (F19, `make control`). The buyback multisig's 3,393 receipts since its creation (every NEAR in, minus every NEAR out) rebuild a balance of 2,274,593.09 NEAR; the archival RPC reads 2,274,592.78 at block 224,358,585, just after the last receipt. The −0.31 NEAR left is about what the wallet's own 13 multisig calls cost in gas, which the receipt list does not itemise.

### 2. The revenue grew, with confidential swaps as the largest identified driver, under an incentive

Source: NEAR's own Dune dashboard (@near, "NEAR Intents"), read from its public result tables (log 24).

| | Aug 2026 | Sep 2026 | Oct 2026 |
| --- | --- | --- | --- |
| Confidential share of Intents volume | 13% | 28% | 41% |
| Confidential volume | $0.43B | $1.35B | $1.63B |
| Captured revenue, bps of all volume | 2.2 | 3.6 | 5.5 |

- **The fit.** Weekly, Aug–Oct (13 complete weeks): captured revenue ≈ **1.0 bps × public volume + 11.0 bps × confidential volume** (R² 0.85; bootstrap 90% interval on the confidential coefficient 9.7–13.4 bps; 10.7–12.2 when any one week is left out; a daily fit gives 9.2). Confidential volume tracks inflows to the buyback wallet (correlation 0.97; public volume 0.19).
- **How far to trust it.** Thirteen points, and both series rise over the window, so a fit in levels can pick up a shared trend. The same fit on **week-to-week changes** gives 5.5 bps on confidential volume (90% interval 2.2–9.0) and 2.9 on public. Dune's own fee table puts all confidential fees at 7.4 bps of confidential volume, all time, inside that interval. So confidential swaps do pay NEAR more, but the premium is somewhere between about 3 and 10 bps (log 32).
- **How much of the jump it explains.** NEAR's take rose 3.3 bps between August and October while the confidential share rose 28 points. The move to confidential swaps accounts for about **84%** of the rise with the levels fit, **54%** with Dune's fee table and **22%** with the fit on changes. "Most of it" holds only on the first; the rest is repricing on public flows (see 1Click below).
- **What NEAR's own page shows.** NEAR captured 19% of gross fees all-time and 33% over the last 30 days. All three of its collection mechanisms rose: front-end fees from 12% to 19% of gross fees, partner revenue-sharing from 5% to 10%, quote improvement from 2% to 4% (revenue.near.org, 2026-11-11). The rise is broad, with NEAR's own front-end the largest part.
- **Why it grew**: NEAR@3.33 (NEAR Foundation, announced 2026-06-15) rewards users who keep a confidential balance on near.com and swap confidentially. Drop 1, 333,333 NEAR, was triggered when confidential TVL reached $70M (mid-September) and converts to NEAR once NEAR holds $3.33 for three days, which happened around 2026-09-21 (about **$1.39M** at that price). Later rounds require more activity, which is consistent with TVL still growing after the snapshot. This is timing, not proof: near.com also launched new products over the same months, and there is no control group.
- **Cost against revenue**: confidential volume from the launch to October ≈ $3.75B, i.e. **$2.8M–$4.1M** of revenue at 7.4–11.0 bps. Drop 1 alone cost **a third to a half** of it, paid in NEAR that enters circulation, against about 1M NEAR captured by the revenue wallets in September and October.
- **Did it pay for itself?** At the May–Aug take rate, Sep–Oct volume would have produced $2.09M; NEAR captured $3.96M. The $1.87M uplift is about 1.35x Drop 1's cost. In NEAR terms: the uplift bought about 479k NEAR while Drop 1 released 333k NEAR into circulation, a net 146k NEAR, or 0.01% of supply (log 25, 32). This credits the whole uplift to the incentive and counts only Drop 1 as its cost, so it is the favourable reading. Even so, the incentive moved revenue a lot and net supply hardly at all.
- **If the incentive ends** and the take rate falls back to its May–Aug level, the Monte Carlo puts the 2027 offset at a median 10% of issuance, half the base case; if it winds down over six months instead, 11% (log 26).
- **H4.1 is rejected**: confidential TVL did not leave after the snapshot. It was $71M on 2026-09-16, $155M thirty days later, peaked at $187M on 2026-09-27, and was $138M on 2026-11-12 (NEAR's revenue dashboard): still about twice the snapshot level, but 26% below the peak.

#### Since November: the first out-of-sample test fails

- **The fit overshoots.** For the week of 2026-11-02, the levels fit predicted $901k of revenue and the fit on changes $475k; NEAR captured **$355k** (log 30, 32). Part of the miss is the label change below; part is a real fall.
- **The fall is in three sources.** The take on all Intents volume was 3.9 bps in the week of 2 November (5.5 in October) while gross fees stayed at 16 bps: NEAR kept 25% of fees instead of 35%. DefiLlama's holders revenue gives 3.8 bps. NEAR's own monthly series stays about the same multiple of the wallets, so it implies about 4.5 bps against 6.3 in October: the same fall of about 30%.
- **The label changed.** From 2026-11-03, NEAR's Dune dataset labels almost all volume confidential (89%), while the Explorer API still shows at least $20M of public 1Click swaps in half a day. The confidential share of volume can no longer be tracked, so the weekly fit is reported for Aug–Oct only, and the post-hoc criterion now watches confidential TVL.
- **Reading.** The September premium is real in the data through October. Ten days of November are not a trend, but they are the first data after TVL started falling, and they point down.

#### On 1Click (public swaps)


- Captured revenue / volume, 14-day rolling: about 2.2 bps in mid-August, 3.0 in mid-September, 5.4 in mid-October. Gross fees stayed at 14–16 bps, so NEAR's share of fees rose from about 15–20% to 35%. (log 7, 10)
- On 1Click (2.42M swaps collected from the Explorer API), NEAR's take went from 2.23 to 4.64 bps between the four weeks before the NEAR@3.33 snapshot and the last two weeks. Shift-share of the +2.4 bps (log 12):
  - +1.2 bps from a **new flow**: Trust Wallet's ZEC swaps at 20 bps to NEAR, from October;
  - about +1.4 bps from **higher fees in existing segments**: swaps without integrator 3.0 → 7.0 bps, Rango 0.6 → 4.2;
  - about −0.7 bps from a source that disappeared.
- The modal fee did not change (1 bp). The slice paying NEAR 11–20 bps went from 1% to 15% of volume and now brings 64% of NEAR's 1Click revenue.

### 3. NEAR does not own the customer

1Click swaps, 2026-10-14 to 2026-11-12, the last 30 days collected (512k swaps; 2.7M collected in all; log 11, 18, 34, 36):

| Integrator | Volume | App fees | NEAR's revenue |
| --- | --- | --- | --- |
| SwapKit | 38.8% | 74.7% | 0.0% |
| No integrator (NEAR's front-end, direct users) | 16.5% | 4.8% | 39.2% |
| Trust Wallet | 2.5% | 1.1% | 13.4% |
| LI.FI | 12.1% | 1.3% | 8.1% |
| Arbie | 1.4% | 0.6% | 7.3% |
| Anonymous referral `e1a72603…` | 0.4% | 1.2% | 7.2% |

- Integrators keep about 92% of the 1Click fee pool; NEAR keeps the rest.
- **ZEC** is 18.6% of 1Click volume over 76 days but about half of NEAR's 1Click revenue in the last two weeks. (log 13)
- **Users do not stay.** 3–5% of the addresses active in a given week come back in the same week three months later; at most 9–19% are seen again at any time over 2.5 months. These are lower bounds (a returning user with a new address counts as new). (log 14)
- **The volume is broad, not wash-traded** (`oneclick_quality.json`, log 36). 235k sending addresses (86% of swaps carry one); 78% swapped once. The top 10 send 19% of volume and the top 100 34% (HHI 93). 140 addresses with 100 swaps or more, likely bots, market makers and integrator hot wallets, send 18% of volume and 14% of NEAR's revenue. Round trips, where an address swaps A into B and B back into A within 24 hours, are 2.9% of volume and 1.3% of NEAR's revenue, 79% of them through one integrator (LI.FI). Self-trading does not inflate the revenue. An independent entry (Toll Road) finds about 1% round trips outside market makers on a 1.2% sample of `intents.near`; the full 1Click record agrees.
- **The freeze and the exploit cost NEAR little revenue, but large integrators pulled back** (`make incident`, F17, log 59 and 61). On 29 September 1Click blocked a $50M swap linked to the Bitget hacker; on 1 October an exploit in the Omni deposit path drained about $3.8M (returned the next day). From the swaps: no swap from 08:33 to 12:16 UTC on 1 October, a 3.7-hour halt (the longest gap the week before was 9 minutes), about $7.10M of volume and $2,014 of NEAR revenue at the previous week's pace. The first full hour after the reopening ran at 59% of the usual volume for that hour, the first 24 hours at 75%. Then the median day of the two weeks after (3–16 Oct) against the two weeks before (15–28 Sep), ranked against the same split at each of 21 placebo dates whose windows avoid the incident:

  | Median day, after against before | Freeze and exploit | Placebo median | p (two-sided) |
  | --- | --- | --- | --- |
  | 1Click volume | −30% | −2% | 0.09 |
  | NEAR's 1Click revenue | −13% | −6% | 0.82 |
  | Sending addresses | −6% | −33% | 0.73 |
  | New sending addresses | −12% | −42% | 0.73 |
  | Of the 25 largest integrators, kept at least half their volume | 15 | 20 | 0.09 |
  | Volume of those 25 integrators | −39% | −7% | 0.09 |

  With 21 placebo dates the smallest possible p is 0.09: volume, the integrators who kept their volume and their combined volume all fell further than at any placebo date. Users did not leave (sending addresses, new ones included, within the usual range) and NEAR's revenue held, because its take was rising. The cost was paid by the large integrators: 10 of the 25 cut their volume by more than half, and 3 of them were back above half by 31 Oct–12 Nov (the 25 together still −35% against before). A new sending address is one first seen since 14 August, when the collection starts, so that count drifts down over time; it is read against the placebo dates, which share the drift. Integrators appear in the committed aggregates under a one-way pseudonym only. Medians, because the rival venues carried a few $250M–300M days on 25–30 September.
- **What a swap costs the user, and who gets it** (`make swap-cost`, F18, log 63). Every 1Click swap records the dollar value sent and delivered; the difference is the user's whole cost, split by the fees in the record (2026-10-14 to 2026-11-12, 507,526 swaps; records more than 5% above or 20% below what was sent, 0.001% of volume, left out):

| Swap size | Swaps | User pays | Integrators | NEAR | Solvers and networks |
| --- | --- | --- | --- | --- | --- |
| under $10 | 148,188 | 220 bps | 45 | 4.9 | 170 |
| $10-30 | 69,632 | 137 bps | 47 | 5.1 | 84 |
| $30-100 | 81,985 | 75 bps | 41 | 4.5 | 30 |
| $100-300 | 75,422 | 64 bps | 42 | 4.9 | 17 |
| $300-1k | 56,137 | 61 bps | 45 | 5.1 | 11 |
| $1k-3k | 35,498 | 61 bps | 48 | 4.8 | 8 |
| $3k-10k | 23,902 | 56 bps | 46 | 3.9 | 6 |
| $10k-30k | 10,183 | 55 bps | 43 | 4.2 | 8 |
| $30k-100k | 5,062 | 56 bps | 40 | 5.2 | 10 |
| $100k-300k | 1,226 | 63 bps | 44 | 2.8 | 16 |
| $300k-1M | 284 | 64 bps | 43 | 1.0 | 21 |
| over $1M (too few swaps to read) | 7 | 27 bps | 39 | 0.0 | -12 |
| **All** | 507,526 | **59 bps** | 43 | 3.8 | 12 |

  Users pay about 59 bps; integrators take about three quarters of it, NEAR 6.4%, and the rest (solver spread, gas, withdrawal costs and price moves, by difference) about a fifth. The cost curve has three parts. Under $3k it falls with size: fixed network costs (220 bps under $10, of which most is the rest). From $3k to $100k it is flat at 55–56 bps, where the integrators' fee is most of it and the rest is 6 bps. Above $100k it rises again (64 bps at $300k–1M) as the solvers' spread widens (21 bps), while NEAR's slice falls to 1.0 bps: the largest swaps pay NEAR least, consistent with direct deals and fee caps for large flows. NEAR's slice is small enough that it could double without users noticing much, and the integrators' slice is what a competing router would undercut.
- **Do volumes react to fees? Not at the sizes that matter here** (`make elasticity`, log 64). NEAR rarely changes its own fee, so the test uses the integrators, who set theirs. Across the 32 integrators with $1M or more in mid-August to mid-September, their fee then and how their volume grew by mid-October to mid-November (against all of 1Click) are unrelated (Spearman +0.08, p = 0.65). The 5 charging 60 bps or more ($579M of volume) grew +11% against all of 1Click; the 16 charging 10 bps or less, −12%. Within an integrator, 6 clean fee rises were followed by a median volume change of +25% against all of 1Click, and 4 cuts by +211%, mostly from small bases. Few cases, so this is the absence of a visible effect, not a measured elasticity. Read with F18 and the quote race: users pay about 59 bps and do not visibly shop on fees, NEAR keeps 3.8 of them, and 1Click is priced level with rival routers. What limits NEAR's take is the integrators, who choose the route, not the users.
- Reading: NEAR's 1Click revenue rests on unattributed users, a few direct deals and one asset. Distribution partners own the flow, and could route it elsewhere.

Coverage limit: 1Click is about 28% of Intents volume, and confidential swaps were not visible in the Explorer API over the period collected. These results describe 1Click, not all of Intents.

### 4. It does not offset issuance

- Net issuance measured from archival-RPC total supply: **2.43% a year**, 2.4–2.7M NEAR a month. (log 5)
- NEAR captured, Feb–Oct 2026: 3.53M NEAR vs 23.9M issued = **14.8%**. Monthly: 7% to 25%. NEAR's own dashboard gives 16.3% over the same months: it counts 1.5% more emissions and, as noted above, more revenue than reaches the wallets. Same order of magnitude. (log 5, 27, 29)
- **Issuance cut (HSP-029).** House of Stake's vote closed on 2026-11-02 with 99.97% of veNEAR cast in favour (36 voters, 62% turnout, read on-chain from `vote.dao`). It lowers maximum issuance from 2.5% to 1.6% a year over 24 months. Status on 2026-11-12: Timelock, ending 2026-11-16; then a 90-day grace period and a protocol upgrade validators must adopt, so the ramp cannot start before 2027-02-14. Fully phased in, it lifts break-even from 41x to 64x annual captured revenue. It narrows the gap by about a third. (log 31)
- Buybacks are reflexive: NEAR captured per month stayed in a 0.2–0.6M range with no upward trend while the price rose more than 4x from February to October. More dollars did not buy more NEAR.
- The invariant that matters, independent of volume: NEAR is net deflationary when **market cap / annual captured revenue < 1 / issuance rate ≈ 41x**. Today: 205x. (log 6)
- The often-quoted "about $177M of daily volume makes NEAR deflationary" assumes 100% of fees buy NEAR. With the share that is actually captured, the threshold is about $639M a day at today's price and take (4.9 bps). (log 6, 17)

**The treasury's NEAR was staked, not sold** (`make treasury`, log 65, `sql/treasury_walk.sql`). 10% of issuance goes to the protocol treasury, and F3 compares buybacks with all new NEAR as if all of it could reach the market. In April–May 2026 the treasury moved 30.17M NEAR out, 9 times the 3.29M NEAR the revenue wallets have received since the fee switch. Followed hop by hop through moves of 100,000 NEAR or more: 20.4M was staked with p2p-org and Figment on 31 July, unstaked on 2026-09-16, pooled with 25M from the NEAR Foundation endowment, and 47.5M was staked again in the cnear-1/2/3 pools by 2026-10-07. As far as the chain shows, none of it reached an exchange. The treasury's share of issuance is therefore not selling pressure today, but it is a stock 9 times larger than everything the revenue wallets have received since February, and its holders decide when it moves.

**Rule or choice: nothing is burned or locked, and one fund's policy can change with one Admin vote** (`make control`, log 66). Multisigs and DAOs are a normal way to run a treasury; this measures only what a holder can count on today. Public view calls on 2026-11-14 at block 224,505,096, and the wallets' full histories. The buyback multisig needs 2 of 4 keys (no full-access key), has executed 4 requests ever and holds 2.28M NEAR, having sent out 12,025. The 1Click fund (a DAO of 4) forwarded 510k NEAR to it; 4 of its proposals passed with one approval while the threshold was one, among them 45,010 NEAR described as "fees accrued by mistake", returned to one account in April (a refund would fit; the proposal says no more). The front-end fund (a DAO of 5) needs 2 approvals to pay; its policy can be changed with 1 Admin vote, which happened once (2025-11-07). It holds 2.02M NEAR and has paid $2.45M in stablecoins to `aurora…` accounts, $657k of it after 2026-02-23. Of the 4.30M NEAR held, none is burned or locked, and 47% is in the fund whose policy one Admin vote can change. F3 counts all of it as offsetting issuance, which is right while the policy holds. A burn or a time lock would make it a rule; it is one of the three conditions in the README's verdict.

**What the price implies** (`make implied`, log 63). Run backwards from the market cap: the captured revenue that would justify it, valued as if all of it reached holders (which favours the price: it buys NEAR back and is not paid out, and issuance still dilutes).

| Discount rate | Growth 0% | Growth 3% | Growth 5% | Or: growth a year for 5 years, then the peer multiple |
| --- | --- | --- | --- | --- |
| 10% | 21x | 14x | 10x | 75% |
| 15% | 31x | 24x | 20x | 83% |
| 20% | 41x | 34x | 29x | 91% |

At a 15% discount rate and 3% growth, the price needs 24x today's revenue, about $3.0B a day of Intents volume at today's 4.9 bps take. Or revenue growing 75% to 91% a year for five years, then valued at the median multiple of the peers that pay holders (20x). Intents volume over the last 30 days is +48% on a year earlier; the take would have to keep rising as well.

### 5. End-2027

Monte Carlo, 10,000 paths, volume and price drawn jointly in 30-day blocks from history (log 17, `make montecarlo`):

| Scenario | Share of 2027 issuance offset, median (p10–p90) | P(2027 net deflationary) |
| --- | --- | --- |
| Base: last 365 days, take at 4.9 bps (last 30 days), no price drift | 18% (5–75%) | 7% |
| Base + approved issuance cut (HSP-029, from 2027-02-14) | 20% (6–81%) | 7% |
| Take falls back to May–Aug (2.6 bps) | 10% (3–40%) | 2% |
| Incentive winds down over 6 months | 11% (3–43%) | 2% |
| Wind-down + issuance cut | 12% (4–46%) | 3% |
| Only the buyback wallet counts as retired | 11% (3–45%) | 3% |
| Take doubles again (9.8 bps) | 37% (11–151%) | 17% |
| Last 180 days (volume ~4x by Dec 2027) | 50% (13–206%) | 26% |

Break-even at today's price: about $639M/day at 4.9 bps, $392M/day at 8 bps, $209M/day at 15 bps. The dashboard recomputes these daily.

What the simulation assumes, and what that does to the result:

- **The take rate is fixed** at its last-30-day value in each scenario (or follows the stated ramp). It is a policy choice, not a random variable, which is why it is varied by scenario.
- **Volume and price are redrawn from the past**, together, in 30-day blocks. A regime that has not happened yet (a second product, a collapse) is outside the fan.
- **Issuance** is the measured rate applied to today's supply; the HSP-029 scenarios scale it by the approved schedule from the earliest start the chain allows (2027-02-14).
- **Track record.** In a walk-forward test the engine was too optimistic in 2026 (log 21), so the percentages above are more likely too high than too low.

### 6. Against peers and competitors

- **Peers.** Tokens whose holders receive protocol revenue trade at a median **20x** market cap / annualised holders revenue (12 peers with material holders revenue, interquartile 6–27x). NEAR trades at **208x**. At the peer median, NEAR Intents' revenue would support about $453M of market cap, against $4.6B (about $0.33 a NEAR, against $3.42): about 90% of NEAR's value rests on something other than this revenue (log 22). NEAR is a layer 1 and most peers are applications, so the gap is partly a category premium, not a mispricing.
- **Competitors.** Among cross-chain swap venues on DefiLlama, NEAR Intents went from 6% of volume (June 2025) to 58–79% each month from May to October 2026, while THORChain fell from 84% to 4–31%. November to date reverses it (NEAR 35%, THORChain 53%): DefiLlama shows THORChain volume above $180M a day from 4 November. That is eight days of data and may be a reporting artefact; it is flagged, not concluded. NEAR led its category on volume for six months; it has not yet turned that share into enough captured revenue.
- **Price.** Will competing routers compete NEAR's take away? A quote race (`src/ingest/quotes.py`, `make quotes`) asks 1Click, Relay, LI.FI and, on same-asset routes, Across for the same swap within the same minute, on five corridors at about $1k and $20k, and keeps every answer in `data/raw/quotes/`. Over 5 rounds (2026-11-14 01:00 to 2026-11-14 10:25 UTC, 48 swaps), 1Click paid the user the most in **52%** of swaps, a median **+0.1 bps** from the best alternative, all fees included:

  | Corridor | 1Click against the best alternative (median) |
  | --- | --- |
  | Native BTC to EVM | +8.5 bps |
  | Same asset, L2 to L2 (USDC) | −0.3 bps |
  | Cross asset, EVM (ETH to USDC) | +1.8 bps |
  | Same asset, Ethereum to L2 (ETH) | −1.2 bps |
  | Solana to EVM (SOL to USDC) | +4.5 bps |

  LI.FI's public quote includes its default 0.25% fee; without it, LI.FI would beat everyone (1Click −14.7 bps), so the result depends on which front-end a user comes through. Quotes are not fills and leave out the origin-chain gas each route needs. Read with the 1Click data: NEAR keeps a few basis points inside a price that is level with the market, so its take is not what loses 1Click a swap; where 1Click loses (Ethereum to L2, Solana), the gap is a few basis points, about the size of the take itself. More rounds are added at each refresh.
- **Protocol fee.** The `intents.near` fee itself is 1 pip (about 0.01 bps), unchanged since March 2025: NEAR's revenue comes from app fees, not from the protocol fee.

- **How peers' buybacks are bound: rule or choice?** (outside sources, not rebuilt here; log 68)

  | Protocol | What buys the token | What happens to it | Can it stop without a vote? |
  | --- | --- | --- | --- |
  | Hyperliquid | about 97% of fees, through the Assistance Fund, a standing buyer ([DL News, 2025-06-11](https://www.dlnews.com/articles/defi/hyperliquid-hype-token-buyback-1bn-but-is-it-sustainable)) | held; burning discussed | no purchase-by-purchase decision |
  | Aave | a programme voted by token holders: up to $1M a week from April 2025 ([Cointelegraph](https://cointelegraph.com/news/aave-buyback-proposal-passes-among-holders)), made permanent at $50M a year in November 2025 ([The Defiant](https://thedefiant.io/news/defi/aave-dao-makes-usd50-million-annual-token-buybacks-permanent)) | sent to the Ecosystem Reserve | needs a governance vote |
  | Jupiter | up to 50% of fees, bought and locked for up to three years; in January 2026 a co-founder asked whether to pause after $70M spent in 2025 ([Asianet Newsable](https://newsable.asianetnews.com/amp/markets/jupiter-ticks-higher-as-ceo-weighs-pausing-buybacks-after-70m-spent-in-2025-articleshow-srg5klt)) | locked for a time | a team decision, put to the community |
  | **NEAR** | fees reach three revenue wallets; NEAR arrives already bought | held in a 2-of-4 multisig and two DAOs; none burned or locked | yes: no rule commits the wallets (Rule or choice, below) |

  Of the four, NEAR's is the least bound: nothing it holds is locked, and no vote or rule stands behind the purchases. Aave's needs a vote to stop, Jupiter's locks what it buys, Hyperliquid's buys by mechanism.

### 7. The holder's view

- **Risk** (daily prices, Nov 2024 to Nov 2026): NEAR's volatility is about **103% a year** against 44% for BTC; its worst drawdown was **-88%** (Dec 2024 to Feb 2026), with 705 days under water; beta to BTC about 1.3–1.5. Revenue has not dampened the token's swings.
- **Dilution**: issuance adds 2.43% of supply a year; buybacks at the last 30 days' pace remove 0.4%. Supply still grows about **2.1% a year**. A holder who does not stake loses about 2% of their share of the network each year; stakers (45% of supply) earn about 5.4% gross, before validator commission. In real terms, as a share of the network, a staker gains about +3.3% a year before commission (+2.8% at a 10% commission) and an unstaked holder −2.0% (`make deeper`). Today, staking, not buybacks, is what protects a holder from dilution.
- **What NEAR earns on** (1Click, 2026-10-14 to 2026-11-12): swaps whose volatile leg is BTC bring 37% of NEAR's revenue, ETH 14%, ZEC 14%. Stablecoin-to-stablecoin swaps are 31% of volume but 11% of revenue, at 1.3 bps.
- **What changed in November** (1Click, 16–29 Oct against 1–10 Nov; log 34): NEAR's take fell from 4.6 to 2.9 bps while volume rose ($32M to $38M a day). Most of the gap is one flow: Trust Wallet routed $27M of swaps (99% ZEC) at 20 bps between 23 and 28 October, 26% of NEAR's 1Click revenue in the second half of October, then stopped. Without Trust Wallet the take went from 3.7 to 2.9 bps. ZEC fell from 28% to 11% of volume and from 48% to 10% of NEAR's revenue. What held: NEAR's revenue from swaps without an integrator, its own front-end and direct users ($5.2k then $5.4k a day), now 49% of NEAR's 1Click revenue. The fall in late-October pricing was one integrator's burst, not a broad repricing; the part NEAR controls did not fall.

### 8. The track's own hypothesis: does usage lead the price?

The track suggests testing whether cross-chain volume through NEAR Intents is a better signal of real usage than the token price. Weekly data, 98 complete weeks, NEAR's price taken net of BTC (beta 1.45) so that a market-wide move does not count as a NEAR signal (log 33, `make leadlag`):

- **Usage does not lead the price, and the price does not lead usage.** Intents volume, L1 transactions and L1 active accounts, lags of one to four weeks, both directions: 0 of 24 correlations are significant after Holm's correction. The strongest before correction is r = +0.15, p = 0.15 before correction (L1 transactions, 1-week lag). How strong a lead could this miss? With these weeks, a correlation needs to reach about 0.28 to be found 80% of the time in a single test, and 0.39 at the strictest step of Holm's correction; a weaker lead could exist and go undetected. The finding is that no lead strong enough to trade on shows up, not that none exists (`make robustness`).
- **Who signs NEAR's transactions** (`make signers`, log 65, query in `sql/signers_weekly.sql`). Every week since November 2024, signers are split by how many transactions they send: about 52 heavy signers (more than 5,000 a week: bots, relayers, contracts signing their own work) sent 76% of transactions then and 79% now; human-scale signers (at most 50 a week) send 13%. Human-scale signers fell from 2.7M a week to 124k (−69% on a year), with 5 burst weeks (account campaigns: February 2026's implicit accounts, late September 2026) left out. Telegram-game accounts (`.tg`, created by the HOT game) are 73% of human-scale signers in the last four weeks; without them, about 33k a week (−30% on a year), and nothing changes: still no link with Intents volume (r = −0.03). The bots' transactions fell −81% in April 2026 alone, which is most of the "collapse" in NEAR's transaction count. Extending the track's test to human-scale signers: 0 of 24 lead-lag correlations with the price are significant after Holm (best r = +0.15, p = 0.14), and within the week they do not move with Intents volume (r = −0.09). NEAR's revenue grows without more people signing NEAR transactions: the swaps are signed by `intents.near`, relayers and users on other chains.
- **The two kinds of usage have parted ways.** Over the last 30 days against the same window a year earlier, Intents volume is +48% while L1 transactions are -85% and L1 active accounts -76%. Counting transactions says NEAR is shrinking; counting settled volume says it is growing.
- **What tracks NEAR's revenue.** Weekly changes in captured revenue since March correlate 0.45 with Intents volume, 0.52 with L1 transactions, -0.03 with active accounts and 0.11 with the BTC-adjusted price (36 weeks).
- **Reading.** Week to week, NEAR's revenue moves with both Intents volume and L1 transactions (the two move together within a week), but over a year they part ways and only Intents volume grew with revenue. Neither says anything about next month's price. That fits the valuation finding: the market does not price NEAR on this revenue.

### 9. Public claims, checked

33 statements made in public about NEAR's revenue, buybacks, issuance and usage, by NEAR, analysts, treasury companies and the press, each tested on the committed snapshots at the claim's own date where it has one (rendered by `make docs` from the same outputs; `public_claims()` in `src/figures.py`). 18 survive, 6 are close (within about 10%, or within definitions), 9 do not hold as stated. The pattern: volume and usage figures quoted in public are accurate; claims about value reaching holders (deflation, NEAR staked or permanently removed, buyback totals on NEAR's own series, price reflexivity) are the ones that fail. NEAR's own fee schedule fails in the same place: the 20 bps that 1Click is meant to keep on integrator swaps is paid on a small part of that volume; custom deals are the norm.

| Claim | Source | What the data says | Verdict |
| --- | --- | --- | --- |
| "NEAR Intents has already directed revenue to over 1M in $NEAR buyback" | [Evolving NEAR Tokenomics, near.org, 2026-02-24](https://www.near.org/blog/evolving-near-tokenomics) | 1.05M NEAR ($1.73M) had reached the revenue wallets before 24 February | **Survives** |
| Acquired NEAR is "staked, locked, or otherwise removed from liquid circulation" | Evolving NEAR Tokenomics, near.org, 2026-02-24 | the three revenue wallets hold 4.29M NEAR, 0 of it staked or locked (NEAR RPC `view_account`, 2026-11-13); none is burned | **Not shown** |
| 1Click with an API key and no app fee: 20 bps, 1 bp on stablecoin and same-asset routes | [NEAR Intents docs, fees](https://docs.near-intents.org/resources/fees) | swaps without an integrator, last 30 days: 69% of cross-asset volume pays NEAR's wallets 20 bps or more, 79% of same-asset volume pays 1 bp | **Survives for most volume** |
| 1Click with app fees: a 50/50 split, at least 20 bps to 1Click (custom deals exist) | NEAR Intents docs, fees | swaps with an integrator, last 30 days: 13% of cross-asset volume pays NEAR 20 bps or more, 73% pays it nothing; average 3.5 bps | **The exception is the rule** |
| "About $177M of daily volume makes NEAR deflationary" | community DefiLlama Pro dashboard, widely quoted in 2026 (log 6) | assumes all gross fees buy NEAR; with the captured share, break-even is $639M/day at 4.9 bps | **Inflated** |
| "NEAR captures a growing share of fees" | revenue.near.org, read 2026-11-11 | 19% of gross fees all-time, 33% over the last 30 days (read high: the page's latest days of fees are still being revised, F16); take 2.2 → 5.5 bps Aug to Oct, 3.9 in the week of 2 Nov | **Survives, but turned down in November** |
| "...feeding buybacks that permanently remove NEAR from circulation" | revenue.near.org, read 2026-11-11 | 47% of the NEAR captured sits in a DAO treasury with no on-chain commitment not to sell; nothing is burned; supply grows 2.1% a year net | **Not shown** |
| Revenue as NEAR reports it | revenue.near.org monthly revenue series | 21% above the NEAR its own three revenue wallets receive (Mar–Oct), while the wallet totals agree within 0.16% | **Unverified (gap unexplained)** |
| Share of emissions offset, as NEAR reports it | revenue.near.org, read 2026-11-11 | 16.3% on NEAR's count, 14.8% rebuilt from the wallets and archival supply, Feb–Oct | **Survives (definitions differ)** |
| "Buybacks are still real": about $1.9M of Intents-funded purchases over 30 days | Sal Ternullo (SVRN) on Bankless, via [Stocktwits, 2026-10-06](https://stocktwits.com/news-articles/markets/cryptocurrency/near-treasury-firm-ceo-says-buybacks-are-still-real-but-issuance-runs-six-times-higher/cZDteDIRBl3) | $1.86M reached the three revenue wallets over the 30 days to 6 Oct | **Survives** |
| Issuance runs about $13M over the same 30 days, "more than six times" buybacks | Sal Ternullo (SVRN) on Bankless, via Stocktwits, 2026-10-06 | 2.65M NEAR issued, $10.05M at daily prices: 5.4× the revenue captured | **Overstated (direction right)** |
| Bought NEAR is not burned; it sits in a "permanent capital vehicle" | Sal Ternullo (SVRN) on Bankless, via Stocktwits, 2026-10-06 | nothing is burned; 47% of captured NEAR is in the front-end fund's DAO treasury, the rest in the buyback wallet; no lock on either | **Survives** |
| At 1.6% issuance NEAR still issues about $8M a month; buybacks cover under a quarter | Sal Ternullo (SVRN) on Bankless, via Stocktwits, 2026-10-06 | $5.98M a month at today's price on today's supply; the last 30 days of captured revenue ($1.79M) would cover 30% | **Close (price-dependent)** |
| Staking yield falls from about 5.4% to about 3.5% under HSP-029 | Sal Ternullo (SVRN) on Bankless, via Stocktwits, 2026-10-06 | staker reward 5.4% today; scaled by 1.6/2.5, 3.5% | **Survives** |
| "HSP-029 avoids 11.8M NEAR of issuance over two years" | HSP-029 text on vote.dao; Unchained, 2026-11-03 | a linear ramp from 2.5% to 1.6% on today's supply avoids 11.8M NEAR over two years; it cannot start before 2027-02-14 | **Survives** |
| HSP-029 passed the House of Stake vote (closed 2026-11-02) | vote.dao proposal 29; The Defiant | 99.97% of veNEAR cast in favour; in timelock until 2026-11-16 | **Survives** |
| Cumulative fees above $52M; more than $8M captured for buybacks | Nansen NEAR Q3 2026, via [Altcoin Buzz, 2026-10-28](https://www.altcoinbuzz.io/near-intents-fees-buybacks-52-million) | fees $57.38M to 28 Oct (DefiLlama); captured $7.21M by then on the wallets, crossing $8M on 2026-11-12 | **Fees survive; $8M not on the wallets** |
| $6.68M of NEAR bought back as of 19 October | DefiLlama holders revenue, via Altcoin Buzz (2026-10-28) | $6.74M on DefiLlama, $6.65M rebuilt from the wallets | **Survives** |
| Lifetime fee capture about 16.4% (as of 6 October) | Nansen NEAR Q3 2026, via Altcoin Buzz | 19.1% of fees since the fee switch, 10.7% of all fees since launch | **Close (definitions)** |
| Fee capture about 28.4% over the last 30 days (6 October) | Nansen NEAR Q3 2026, via Altcoin Buzz | 24.6% rebuilt, 25.4% on DefiLlama | **Close, a little high** |
| About $2.7M of NEAR bought back from Intents revenue so far in Q4 | [AMBCrypto, 2026-11-12](https://ambcrypto.com/near-intents-fuels-2-7m-in-q4-buybacks-as-revenue-surges/), from BSC News | $2.75M reached the three revenue wallets from 1 October to 11 November, but only $1.85M the buyback multisig itself (the rest sits in the front-end fund) | **Survives, on all three wallets** |
| $8.68M of fees since 1 October, of which NEAR Intents kept $2.82M | AMBCrypto, 2026-11-12, from BSC News | $8.78M of gross fees on DefiLlama to 11 November; $2.75M reached NEAR's wallets | **Survives** |
| $3.07M of buybacks in Q3, per DefiLlama | AMBCrypto, 2026-11-12, from BSC News | DefiLlama's holders revenue is $3.07M; the wallets received $2.96M, of which $2.07M into the buyback multisig | **Close (DefiLlama's definition)** |
| Q3 2026 Intents volume about $10.4B | Nansen NEAR Q3 2026, via [Altcoin Buzz, 2026-11-02](https://www.altcoinbuzz.io/near-protocol-q3-2026-on-chain-activity-intents) | $9.79B on DefiLlama | **Close** |
| Q3: about 68M transactions, 739k a day, 79.3k daily active accounts, a peak of 1.21M on 27 September | Nansen NEAR Q3 2026, via Altcoin Buzz, 2026-11-02 | NearBlocks: 68.0M, 739k a day, 79.3k active, peak 1.22M on 27 Sep | **Survives** |
| Confidential Intents TVL about $160M at end-September, up 463% on the quarter | Nansen NEAR Q3 2026, via Altcoin Buzz, 2026-11-02 | Dune: $160.9M on 30 Sep, $28.6M on 30 Jun (+463%) | **Survives** |
| Intents volume above $32B | Ternullo on Bankless, 2026-10-06 | $32.66B cumulative on DefiLlama to 6 Oct | **Survives** |
| Over $20B of cumulative volume (3 June); about $32M of fees, a 0.16% take | [Crypto Briefing via KuCoin, 2026-06-03](https://www.kucoin.com/news/flash/near-intents-surpasses-20b-in-all-time-transaction-volume) | $20.16B and $34.58M of gross fees on DefiLlama; NEAR itself kept 3.1 bps of volume in the month to 3 June | **Survives (gross fees, not NEAR's take)** |
| Over $18B of cumulative volume, about $5B of it since the end of February | [Bankless, 2026-05-15](https://www.bankless.com/read/nears-intents-and-ai-bets-fuel-revival), citing Dune | $18.71B to 15 May, $4.80B since 1 March (DefiLlama) | **Survives** |
| NEAR Intents is the largest cross-chain swap venue | near.org and Intents team framing | 58%–79% of cross-chain swap volume each month May–Oct (DefiLlama); 38% in November to date, behind THORChain | **Survives to October; not in November** |
| Staking ratio holds at about 46% | Bitwise Q3 2026 staking report, via Crypto Briefing | 45.0% of total supply staked (validators, NEAR RPC) | **Close** |
| Intents volume spikes coincide with NEAR rallies; the Intents flywheel reprices NEAR | Crypto Briefing (2026-06-03); Bankless, "NEAR's Intents and AI bets fuel revival" | 0 of 24 weekly lead-lag tests significant after Holm, NEAR net of BTC (REPORT section 8) | **Not shown** |
| Usage on NEAR is growing | recurring ecosystem framing | Intents volume +48% year on year over the last 30 days; L1 transactions -85% | **Intents yes, L1 no** |

### 10. The two questions put to NEAR, what the data said, and NEAR's answer

Both were asked on three channels (Discord support ticket, near.com support, the NearBuilders Telegram) without an answer from the team by the deadline. The data narrowed each to one testable hypothesis (`make open-questions`, `open_questions.json`, log 42).

**NEAR's answer (2026-11-30, by email from the NEAR Intents team, after the hackathon).** *"The 1 pip you see in the intents.near fee view is only the protocol-level fee. Confidential intents have a separate fee layer on top, and it goes to dedicated recipient accounts, not to buybacks.multisignature.near. That is why buyback inflows won't line up with a single bps number for confidential volume. Rates also vary by route: for example 20 bps for the admin recipient, and 1 bp on multichain and stable pairs."* NEAR added: *"It depends on the operator of the account, it would be in their confidential balances."* What it settles, hypothesis by hypothesis, is marked **After NEAR's answer** below (log 70).

**H-A. Confidential swaps pay NEAR about 7.6 bps, and it lands in the buyback multisig.** Run per wallet instead of on total revenue, the weekly fit splits cleanly (13 weeks, Aug–Oct):
- the **buyback multisig** follows confidential volume (correlation 0.97, against 0.19 with public volume): **7.6 bps** on confidential volume (bootstrap 90% interval 7.0–8.8, leaving out any one week 7.4–8.1, 5.3 on week-to-week changes) and 0.7 bps on public volume;
- the **front-end fund** adds 3.4 bps in levels but 0.3 on week-to-week changes: a shared trend, not a fee on confidential swaps.

*Measured directly, without a fit* (NEAR's BigQuery dataset, `make bigquery`, log 55): the NEAR that reaches the two wallets through accounts funded by the confidential pool went from 0% of their inflow in June to 46% in August and 70% in October. Valued at the week's NEAR price and divided by NEAR's own confidential volume, that payout is **8.8 bps** over the fit's weeks (10 August–1 November), against 2.0 bps for the rest of the revenue on public volume: the same premium, from the money rather than from a regression.

So the 11 bps of the total-revenue fit was 7.6 bps of confidential fee plus a front-end trend, and the confidential rate sits where NEAR's Dune fee table puts it (7.4 bps). *What would confirm it:* NEAR publishing the confidential rate, or a confidential swap's fee transfer to `buybacks.multisignature.near` read on chain. *What would refute it:* a published rate outside 5–9 bps.

**After NEAR's answer: the level holds, the mechanism is corrected.** There is no single confidential rate to publish: rates go by route, from 1 to 20 bps in NEAR's examples. Both measured rates sit inside that range: they are effective rates, a blend of routes, not a price. If every confidential swap paid one of the two quoted rates, 7.6 bps would mean about 35% of confidential volume on the 20 bps route (41% on the 8.8 bps measured payout). And the fee is not paid to the buyback multisig: it goes to dedicated recipient accounts and sits in their confidential balances, and NEAR says what happens next depends on each account's operator. The `native_withdraw` trail below shows money leaving the confidential pool for the public wallets through one-off accounts; it does not show who operates them, so "operators withdraw the fees to the multisig" is the reading that fits, not a fact NEAR stated. NEAR also says buyback inflows should not line up with a single rate. Over the fit's 13 weeks they did (correlation 0.97), but nothing holds them there: the total-revenue fit overshot its first unseen week ($355k captured against $901k predicted, section 2), partly because of a label change, partly in the way NEAR's answer predicts. A withdrawal step suggests a lag, so the fit was rerun with last week's confidential volume added (12 weeks): 6.4 bps the same week and 1.5 bps the week after, 7.9 in all. The week-after coefficient has a bootstrap 90% interval of −0.3 to 2.4 bps, an interval that includes zero, so the lag is not established; this week's and last week's volumes are correlated (0.61), so twelve weeks cannot separate them. For the thesis: the premium on confidential swaps is real, and what reaches NEAR from it depends on routes and on withdrawals that no rule fixes.

**H-B. Most of the gap between NEAR's revenue series and its wallets is quote-improvement revenue that does not reach the three wallets.** NEAR's dashboard splits what it captures into front-end fees, B2B partner fees and quote improvement (its half of execution better than quoted), for four windows. Its revenue series is that capture times gross fees (they agree to the dollar over all time). Against what the three wallets received over the same windows:

| Window | Reported over wallets | Without quote improvement |
| --- | --- | --- |
| last 7 days | +6% | −5.6% |
| last 30 days | +9% | −2.9% |
| year to date | +18% | +4.5% |
| all time | +20% | +8.2% |

Quote improvement is 11% of NEAR's reported revenue ($1.18M this year). Taking it out brings the series within a few percent of the wallets on every window longer than a week; what remains is timing (sweeps lag fees by days) and, all time, the 2025 USDC period. *Reading:* about a tenth of the revenue NEAR reports never reaches the wallets that buy NEAR; the offset that matters for supply is the wallet-based 14.8%, not 16.3%. *What would confirm it:* the account that receives the protocol's quote-improvement share, or NEAR stating that its revenue series counts it. *What would refute it:* quote-improvement fees arriving in one of the three wallets.

**After NEAR's answer: consistent, not confirmed.** NEAR's answer is about the confidential fee layer and does not mention quote improvement or name an account. What it does establish is that part of NEAR's fee income sits in recipients' confidential balances, at their operator's discretion, where the public chain cannot see it. That fits H-B (NEAR's half of quote improvement is not found on the public chain, below) without proving it. NEAR's revenue series counts $1.58M this year, $1.98M all time, that the three wallets have not received (reported revenue minus wallet inflow; part of it is only timing); where that money is held is not known. The supply arithmetic stays on the wallets (14.8%): revenue held elsewhere buys NEAR only if someone moves it. *What would still settle it:* the account that receives the protocol's quote-improvement share.

*Followed on-chain* (NEAR's BigQuery dataset, queries in [`sql/revenue_pipeline.sql`](sql/revenue_pipeline.sql), log 49). Every NEAR the buyback multisig and the front-end fund received from `intents.near` since August arrived through a `native_withdraw` intent: 1.10M and 0.49M NEAR, within 0.5% of the wallet histories this audit rebuilds. About half of the buyback inflow comes from two accounts inside `intents.near` that collect fees in some 170 tokens and convert them to NEAR (751 and 320 withdrawals); the rest, and almost all of the front-end fund's, comes from about 2,350 accounts that each withdrew once. On 13 November the three collecting accounts held about $14k of unconverted fees, under 1% of a month's revenue, so fees waiting to be converted do not explain the gap. Tracing the swaps further shows why NEAR's half of quote improvement cannot be found on the public chain. The account through which the 1Click swaps we traced on 13 November settle (`51e8f94d…`) held about $136M of tokens inside `intents.near` on 13 November, the size of NEAR's confidential TVL ($137.9M on 12 November): it is the confidential pool's account, the bridge to the private shard. The fee arithmetic of these swaps (the confidential fee, and very likely the protocol's half of quote improvement) happens inside the private shard; what the public chain shows is the payout. From 1 October to 12 November, 459,514 of the 623,868 NEAR withdrawn to the buyback multisig and the front-end fund (74%) came through one-off accounts that the pool had funded. Most of NEAR's revenue now leaves the confidential pool, and the swaps that earned it cannot be seen. The other recurring recipients were a market maker and the protocol fee collector (`7066024d…`, $0.4k). H-B remains the best explanation, not a proof; NEAR naming the account would settle it.

### 11. What moved NEAR: 7 events tested the same way

The incident method, applied to every major NEAR event of the last year (`make events`, log 61). For each event: the median day of two weeks after against two weeks before (two-day gaps), on NEAR Intents volume, the revenue rebuilt from the wallets, the take, Intents' share of cross-chain swap volume against THORChain, Chainflip and Maya, and NEAR's return against Bitcoin (abnormal log return, beta from the 120 days before). Each change is ranked against the same split at 184 dates of the last year at least three weeks from any event; **bold** = outside the placebo range at p ≤ 0.10.

| Event | Intents volume | NEAR revenue | Take | Share vs rivals | NEAR vs BTC, 3 days | NEAR vs BTC, 2 weeks |
| --- | --- | --- | --- | --- | --- | --- |
| Issuance halved, 2025-10-30 | **+132%** | – | – | **+24 pts** | +0% | +33% |
| Fee switch and Confidential Intents launch, 2026-02-24 | −2% | – | – | −4 pts | +13% | +22% |
| Confidential Intents for all developers, 2026-07-13 | −26% | +4% | +0.7 bps | −6 pts | +4% | −12% |
| Confidential execution in the 1Click API, 2026-07-27 | +13% | −12% | −0.3 bps | +4 pts | −9% | −16% |
| NEAR@3.33 Drop 1 snapshot, 2026-09-16 | +28% | **+150%** | +1.8 bps | +1 pts | **+26%** | **+56%** |
| Freeze and $3.8M exploit, 2026-10-01 | −28% | −3% | **+1.9 bps** | −13 pts | −6% | −2% |
| HSP-029 approved (issuance cap 1.6%), 2026-11-02 | +8% | −4% | −0.6 bps | **−24 pts** | **−16%** | – |

- **The market paid for the airdrop, not for the supply cuts.** The NEAR@3.33 snapshot is the only event that moved revenue (+150%) and the price (+26% against Bitcoin in three days, +56% in two weeks). The issuance halving left the price flat (+0% in three days), and the approval of HSP-029's further cut was followed by −16%. The fee switch drew +13% in three days, not outside the usual range.
- **The exploit did not move the price** (−6% in three days, within the usual range) and Intents-wide revenue held; the take rose, as it was rising anyway.
- **Coincidences named, not explained.** The volume and share jumps after the halving coincide with the Zcash boom of late 2025, and the share fall after HSP-029 with THORChain's November lead; neither is plausibly caused by the event.
- 9 of 41 tests come out at p ≤ 0.10, against about 4 expected by chance: some of these are noise, so read each one with its own story and not as proof.

### 12. How fragile is each finding?

Every finding rests on choices: a window, a source, a denominator, a price. `make robustness` (log 62) recomputes each one under the alternatives a careful reader would try first, from the committed outputs, and records whether it still holds. **37 of 38 alternatives hold; fragile: F5.** A *stress* test asks for more than the finding claims and shows where it would break.

| Finding | Alternatives that hold | Weakest alternative | Where it would break (a test it does not claim) |
| --- | --- | --- | --- |
| F1 | 5 of 5 | last 90 days: ratio 0.987 | – |
| F3 | 5 of 5 | Aug–Oct (since the take rose): 17.5% | best single month since February: 24.5% |
| F4 | 5 of 5 | best 30 days since the fee switch, annualised: 158x | NEAR price at which today's revenue would reach the post-cut break-even: $1.07 |
| F5 | 3 of 4 | **flips**: DefiLlama volume, last two weeks of Aug vs of Oct: 1.83x | – |
| F8 | 4 of 4 | take before the campaign = May–Aug (DefiLlama volume): cost 84% of uplift | Drop 1 valued at 1.50x the conversion price: cost 112% of uplift |
| F10 | 4 of 4 | lowest TVL since the snapshot vs at it: 1.11x | – |
| F11 | 8 of 8 | scenario: base + issuance cut (HSP-029, earliest start): 20% | scenario: take now, full history since Mar-2025 (hyper-growth): 276% |
| F12 | 2 of 2 | annualised over 30 days ×365/30 (baseline): 208x | – |
| F13 | 1 of 1 | largest correlation found (absolute): r = 0.17 | smallest correlation detectable with 80% power over a single test at 5%: 0.28 and the strictest Holm step (24 tests): 0.39 |

- **F5 is the fragile one.** On whole months the take rose 2.2x to 2.5x from August to October, but on the last two weeks of each month it rose 1.8x: the rise is real (the take more than doubled from its May–August level by any window), "more than double" depends on the window, so F5 now says "doubled" and gives the range.
- **F4 would break only at a NEAR price near $1.07**, 69% below today's: at today's revenue, that is where the market cap would meet the post-HSP-029 break-even multiple.
- **F8 holds for any pre-campaign baseline**, but if Drop 1's tokens are valued at 1.5x the conversion price, the airdrop cost more than it brought.
- Stress results are not hidden by the tests: they mark the edge of each claim.


### 13. Deeper checks: breaks found by the data, intervals, why coverage moved

All from committed outputs, `make deeper` (log 67).

**When did the take change? The data says: the week of the airdrop snapshot.** Instead of choosing the dates, a least-squares search over NEAR's weekly take since the fee switch (37 complete weeks) finds where the level shifts. One break: the regime changes in the week ending **20 Sep 2026** (90% bootstrap interval 30 Aug 2026 to 27 Sep 2026), from 2.3 to 4.8 bps. The NEAR@3.33 Drop 1 snapshot was on 16 September; confidential intents opened to all developers on 13 July, outside the interval. With two breaks: 17 May 2026 and 27 Sep 2026, levels 1.9 → 2.5 → 5.0 bps. The September jump is where the incentive is, not a slow trend.

**How sure is each month's take?** 90% intervals from resampling days within the month:

| Month | Take (bps) | 90% interval |
| --- | --- | --- |
| 2026-03 | 2.73 | 1.33–5.12 |
| 2026-04 | 1.36 | 1.15–1.60 |
| 2026-05 | 3.03 | 2.59–3.51 |
| 2026-06 | 2.74 | 2.05–3.52 |
| 2026-07 | 2.23 | 2.01–2.51 |
| 2026-08 | 2.56 | 2.31–2.83 |
| 2026-09 | 3.65 | 3.30–3.99 |
| 2026-10 | 5.53 | 4.89–6.32 |

March is noisy (the first weeks after the fee switch); from April on the intervals are tight, and October's (the peak) overlaps no earlier month but March's wide one.

**Why coverage moved.** Each month's NEAR bought per NEAR issued, its change split exactly into revenue in dollars, the price paid per NEAR bought, and issuance (log changes add up):

| Month | Coverage | Change (log) | from revenue in $ | from the price paid per NEAR | from issuance |
| --- | --- | --- | --- | --- | --- |
| 2026-03 | 16.9% | -0.37 | -0.14 | -0.12 | -0.11 |
| 2026-04 | 7.3% | -0.84 | -0.79 | -0.06 | +0.01 |
| 2026-05 | 12.0% | +0.49 | +0.85 | -0.34 | -0.02 |
| 2026-06 | 11.1% | -0.08 | +0.06 | -0.16 | +0.02 |
| 2026-07 | 9.6% | -0.15 | -0.27 | +0.15 | -0.03 |
| 2026-08 | 14.8% | +0.44 | +0.37 | +0.07 | -0.01 |
| 2026-09 | 21.2% | +0.36 | +0.90 | -0.57 | +0.03 |
| 2026-10 | 16.6% | -0.24 | +0.23 | -0.45 | -0.02 |

In September revenue in dollars rose +146% but each NEAR bought cost +77% more; in October revenue rose +26% and the price paid +57%, so coverage fell from 21.2% to 16.6%. Buybacks are reflexive: when NEAR rises, the same dollars buy less of it.

**What the buybacks justify.** Valued as a perpetuity (15% discount rate, 3% growth), captured revenue is worth **2.0%** of today's market cap if the take falls back to its May–August level, **4.1%** on the last 30 days, and **16.2%** with four times the volume at today's take.

**Integrators leaving.** 1Click is 22% of captured revenue, and 39% of NEAR's 1Click revenue comes from users without an integrator. The integrator that pays NEAR the most (trustwallet) is 2.9% of captured revenue, the top three 6.2%. The largest by volume (swapkit, 39% of 1Click volume) brings NEAR 0.0% of its 1Click revenue. NEAR's revenue does not hang on any integrator; its volume does, and after the 1 October halt only 3 of the 10 large integrators that cut back had returned by November (F17).

**What the fee test could see.** With 32 integrators, the cross-section could only detect a rank correlation of about ±0.48 (5% test, 80% power). "No effect found" means no large effect; a moderate response to fees cannot be ruled out.

## Bull case and bear case

**Bull.** Confidential swaps are a product NEAR monetises better than public swaps (about 5.5–11 bps against 1–3), and they reached 41% of volume. If a part of that use outlives the airdrop, the take rate stays well above its old level. The take rate is a lever NEAR can still pull: it doubled in two months and the sensitivity table shows that 8–15 bps with 2–4x today's volume reaches break-even. A single deal with the largest integrator, which now pays NEAR almost nothing, would add more revenue than any volume growth. The revenue is clean, reconciles to the chain and is not being sold.

**Bear.** The rise came mostly from confidential swaps whose growth coincides with an airdrop (Drop 1 cost about three quarters of the revenue uplift over its two best months), with each parked dollar swapped every 2–3 days. On 1Click, it came from pricing on flows NEAR controls (users without integrator, ZEC), the flows most exposed to competition. Integrators own the users, users do not stay, and half the 1Click revenue rides on one asset. If the take falls back to its May–Aug level, buybacks offset a tenth of issuance. Nearly half of what is called "buyback" sits in a treasury with no commitment not to sell.

## What would change our mind

Kill criteria were registered before the analysis and are monitored live on the dashboard. They are tripwires on the quality of the revenue: each one, if it holds for 30 consecutive days, would make the picture worse than this report describes. What would change the conclusion in NEAR's favour is listed under the catalysts below.

| Criterion | Status, data to 2026-11-12 |
| --- | --- |
| 30-day revenue below 50% of its trailing 180-day average | Not triggered: 159% of the average |
| Buyback inflows stop for more than 14 days while fees continue | Not triggered: inflow yesterday |
| Top integrator above 60% of fees | **Triggered on 1Click** (SwapKit, 65–75% of app fees, all year), though SwapKit brings NEAR under 0.1% of its 1Click revenue. The criterion did not say whose fees; we report it as written. All-Intents measure pending. |
| *Added after the fact, reported separately:* confidential TVL back below its level on the NEAR@3.33 snapshot day ($71M) | Not triggered: $138M, but 26% below the peak |

The third result is a lesson as much as a finding: a kill criterion should measure the quantity the thesis depends on, NEAR's captured revenue, not a proxy.

## Dated predictions

Six predictions were frozen on 2026-11-11 in [`predictions/PREDICTIONS.csv`](predictions/PREDICTIONS.csv) (sha256 committed and checked by a test; Bitcoin timestamp in `PREDICTIONS.csv.ots`). P1 and P2 resolve on 2026-11-15, before judging starts; P3 on 2026-11-17; the rest by April 2027. `make predictions` resolves them from the data; results in [`predictions/RESULTS.md`](predictions/RESULTS.md).

## Catalysts to watch

- Whether the take rate holds above 5 bps through Q4: the first full week of November (3.9 bps) says it may not (prediction P1 resolves on 2026-11-15).
- HSP-029 leaving its timelock on 2026-11-16 (prediction P3), then the validator upgrade that starts the ramp.
- A revenue-sharing deal with SwapKit or other large integrators.
- An on-chain commitment (or a sale) by the front-end fund.
- ZEC flows: their share of NEAR's revenue, and whether Trust Wallet's deal lasts.
- Confidential TVL and NEAR's take once NEAR@3.33 rounds stop (further drops are "tba", per NEAR's moderators): the test of whether the take-rate jump is durable.

## Conviction and limits

- **High** on "real" and on "too small to offset issuance today": both follow from on-chain data and an identity.
- **Medium-low** on durability: the September jump is partly explained (confidential swaps account for a fifth to five sixths of it depending on the method, log 24, 32), and that channel grew under an incentive whose causal role is plausible but unproven. The fee NEAR earns on confidential swaps is estimated (about 5–11 bps), not published, and early November fell below every version of the fit.
- **Low** on end-2027 paths: the bootstrap can only replay the past, and the take rate is a policy choice.
- A walk-forward check of the simulation engine (log 21) shows it **overestimated** buyback capacity in 2026: realised outcomes fell below the 10th percentile in a third of 90-day forecasts. If anything, the 18% base case is too generous, which makes "net inflationary through 2027" a conservative conclusion.

Questions sent to the NEAR team (Discord ticket 2026-11-04, near.com support, then the NearBuilders Telegram on 2026-11-13; the support assistants pointed to the fee schedule, which publishes no confidential rate, and had no rule for the revenue series; no answer from the team by the submission deadline): the fee on confidential intents and who receives it, further NEAR@3.33 drops (answer: "tba"), and whether the front-end fund's NEAR is ever sold. One more is open since 2026-11-11: why NEAR's revenue series is about 21% above what the three wallets receive. Confidential TVL now has a public source (revenue.near.org).

## Appendix: every payment from the two revenue DAOs

Read from each DAO's proposals (view call `get_proposals`, 2026-11-14, block 224,505,096) and matched to the transaction that executed it in the DAO's committed history (`make control`). Proposal bonds (0.1 NEAR, returned to proposers) are left out. Recipients that are implicit accounts are not named. Facts only: the proposals give no more detail than the text shown.

| Fund | Proposal | Executed | Paid | To | Approvals | Proposal text (start) | Transaction |
| --- | --- | --- | --- | --- | --- | --- | --- |
| front-end fund | 2 | 2025-11-07 | 410,000 USDC | `auroraliqsupport.near` | 2 | tr | [4dPysMoA…](https://nearblocks.io/txns/4dPysMoApxVYqrLvqzpDwWVCD4fNxuiXix7bYS8cvhXJ) |
| front-end fund | 3 | 2025-11-13 | 160,000 USDC | `auroraliqsupport.near` | 2 | transfer | [82UDWBkd…](https://nearblocks.io/txns/82UDWBkdTmXZT29ZRjcGA4yHSApEiSQLEbMQKUXMW82i) |
| front-end fund | 4 | 2025-11-21 | 200,000 USDC | `auroraliqsupport.near` | 2 | transfer | [4t617Jk7…](https://nearblocks.io/txns/4t617Jk7SWB9oeZNVzL8Za8dZAH9wDU4YdNScWhowYZk) |
| front-end fund | 5 | 2025-12-01 | 175,000 USDC | `auroraliqsupport.near` | 2 | transfer | [74hg1kGn…](https://nearblocks.io/txns/74hg1kGnDKdDuLvbBT1HGpji7ha1qr8EvMBrmX32XZKB) |
| front-end fund | 6 | 2025-12-16 | 50,000 USDC | `aurorafinance.sputnik-dao.near` | 2 | invoice | [5mZESoDJ…](https://nearblocks.io/txns/5mZESoDJonRsV9mydQ64Ws1UG32yAn6bM3xbqL6EJziz) |
| front-end fund | 7 | 2026-01-08 | 50,000 USDC | `aurorafinance.sputnik-dao.near` | 2 | dec | [8C2YCY2x…](https://nearblocks.io/txns/8C2YCY2xswtC8Zqxtqeg7fegdT81bS8aAf63gk4biX4A) |
| front-end fund | 8 | 2026-01-15 | 355,000 USDC | `auroraliqsupport.near` | 2 | transfer | [5nqrzSXj…](https://nearblocks.io/txns/5nqrzSXjiPjE5V25TBuHbLheWnix7RNq3x3wtU4gdvcN) |
| front-end fund | 9 | 2026-02-02 | 50,000 USDC | `aurorafinance.sputnik-dao.near` | 2 | transfer invoice | [7VPuSzJY…](https://nearblocks.io/txns/7VPuSzJY7YdFVSK18CdMvQXppcKNvmtqtkd79ksnh41c) |
| front-end fund | 10 | 2026-02-02 | 280,000 USDC | `auroraliqsupport.near` | 2 | transfer | [2asKX4Ai…](https://nearblocks.io/txns/2asKX4Ai8J9fEHa1uawfpwk3vQda6FPeGstgpnZxZFMq) |
| front-end fund | 11 | 2026-02-06 | 64,000 USDC | `auroraliqsupport.near` | 2 | transfer | [H6s4eBwU…](https://nearblocks.io/txns/H6s4eBwUm5KmbXLsF6bpmBe91oqX2amgYVvxe1Ezbzsb) |
| front-end fund | 12 | 2026-02-26 | 130,000 USDC | `auroraliqsupport.near` | 2 | transfer | [GdifhCzr…](https://nearblocks.io/txns/GdifhCzrpMxCVq4kjduWmC8jux2hhmfECD8Nhc45ec9p) |
| front-end fund | 13 | 2026-03-09 | 50,000 USDC | `aurorafinance.sputnik-dao.near` | 2 | Payment Request | [D9FNVpND…](https://nearblocks.io/txns/D9FNVpNDj8GgtJCLh4yVZWxEwzmiKm4PPjFmQTPPyD5u) |
| front-end fund | 14 | 2026-03-12 | 36,900 USDC | `auroraliqsupport.near` | 2 | transfer | [BXpr2gVi…](https://nearblocks.io/txns/BXpr2gVipDcVe3pJVrsAErj3TJ3yYUEj4PiiuNmYvR5Y) |
| front-end fund | 15 | 2026-03-26 | 200,000 USDC.e | `aurorasupport.near` | 2 | transfer | [HbXvj1zN…](https://nearblocks.io/txns/HbXvj1zNPSCA6ryGhxVgYVtRUc8UCxw9LYJhLK7XYNTz) |
| front-end fund | 16 | 2026-03-27 | 240,000 USDC | `auroraliqsupport.near` | 2 | transfer | [2grCmY6T…](https://nearblocks.io/txns/2grCmY6TdikHaA1J7iXWd5WZJxBaYYNdP41SzBmatyvd) |
| 1Click fund | 0 | 2026-04-22 | 10 NEAR | `an implicit account` | 1 | Test | [8Pf196B9…](https://nearblocks.io/txns/8Pf196B9eF9qQeCuR2396Buajx8f9WTFh3E5RQejebGk) |
| 1Click fund | 1 | 2026-04-22 | 45,000 NEAR | `an implicit account` | 1 | Fees accrued by mistake | [8Bit5x7b…](https://nearblocks.io/txns/8Bit5x7bvChY4Tm4wQfvevAM4bDAHTKHvPYFF8tebKbk) |
| 1Click fund | 4 | 2026-07-14 | 7,274 NEAR | `buybacks.multisignature.near` | 1 | (none) | [2txpgiJ4…](https://nearblocks.io/txns/2txpgiJ4wvBRHPkfpNYsjT7PTFqpjMXdHDBNGFKhrbyP) |
| 1Click fund | 5 | 2026-08-28 | 1 NEAR | `buybacks.multisignature.near` | 2 | (none) | [EZbV4xn4…](https://nearblocks.io/txns/EZbV4xn4b3NjJLYWjgEf1Zc1tF8FQeVGjxXQdwxKYV7S) |
| 1Click fund | 9 | 2026-09-09 | 502,793 NEAR | `buybacks.multisignature.near` | 2 | (none) | [CMfn15uT…](https://nearblocks.io/txns/CMfn15uTJF5DX9wFzV5G2JdHpy3qmHa5NJNUH9uj5Jp6) |

## Reproduce

```bash
pip install -r requirements.txt
make check-clean   # every offline step on the committed snapshots, the tests, and a comparison of every output with the committed one
make verify        # renders README/REPORT/FAQ from the outputs and re-checks the 19 findings
make refresh       # optional, with network: fresh snapshots, then everything again
```

Swap-level data (pillar 3) needs a NEAR Intents partner key (`INTENTS_JWT`); its aggregated outputs are committed in `data/processed/`.
