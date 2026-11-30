# NEAR Revenue Audit

[![tests](https://github.com/Wilivms/near-revenue-audit/actions/workflows/tests.yml/badge.svg)](https://github.com/Wilivms/near-revenue-audit/actions/workflows/tests.yml)

*Investment Thesis track (`thesis`), NEAR HACKATHON 2026. Data to {{data_to}}; market cap at the {{mcap_date}} price; wallet control read on {{ct_date}}.*

**[Live dashboard](https://near-revenue-audit.vercel.app)** · **[One-page thesis](THESIS.md)** · **[Full report](REPORT.md)** · **[Headline numbers, exactly](#the-headline-numbers-exactly)** · **[Where we were wrong](#where-we-were-wrong-and-what-changed)** · rebuild everything: `make setup && . .venv/bin/activate && make check-clean`

[![The live dashboard: NEAR's captured revenue against issuance](docs/img/hero.jpg)](https://near-revenue-audit.vercel.app)

> **In one screen.** **Verdict:** NEAR's fee capture does not support its price today, and is unlikely to within 12 months (a thesis on public data, not advice).
> - **{{near_captured_mult}}**: market cap over captured revenue; supply only stops growing below **{{breakeven_now}}**.
> - **{{f100_near}}** of every $100 swapped reaches NEAR's revenue wallets, against **{{f100_issued}}** of new NEAR issued over the same days.
> - **{{take_mayaug}} → {{take_oct}} bps** (May–August to October): the take more than doubled, and the jump is dated by the data to the airdrop snapshot's week; nothing bought is burned or locked.
>
> **Check it:** `make setup && . .venv/bin/activate && make check-clean` (no key, about 2 minutes: {{claims_n}}/{{claims_n}} findings, every output compared; [a full transcript](docs/check-clean.log), [last CI run](https://github.com/Wilivms/near-revenue-audit/actions/workflows/tests.yml)). **Anchored on NEAR mainnet every day** under [`near-revenue-audit.near`](https://nearblocks.io/address/near-revenue-audit.near). Every printed number is traced in [`NUMBERS.md`](NUMBERS.md).

**Is NEAR's protocol revenue real, durable, or bought?** Since 2026-02-23, NEAR Intents fees buy back NEAR. This project rebuilds that revenue from the chain and answers what the dashboards do not: why it moved, who pays it, what the growth cost, and what it means for the token.

**The verdict, for an investor** (a thesis on public data to {{data_to}}, not personal advice). **NEAR's fee capture does not support its price today, and is unlikely to within 12 months** ({{mc_base_p}} chance of a deflationary 2027 in our base case, {{mc_bull_p}} even if volume grows {{mc_bull_vol_mult}}; probably upper bounds, as the simulation was too optimistic when backtested on 2026). On this evidence, the case for holding NEAR rests on staking and on the option that NEAR Intents grows several-fold at a higher take, not on the buybacks.
- **Where it stands:** market cap ({{near_mcap}} on {{mcap_date}}, CoinGecko) is {{near_captured_mult}} captured revenue (last 30 days, annualised); supply stops growing below {{breakeven_now}}. Valued as a perpetuity, the buybacks justify {{dp_just_bear}} to {{dp_just_bull}} of the market cap ({{dp_just_base}} on the last 30 days). Justifying the price on revenue alone needs {{im_lo}}–{{im_hi}}x today's revenue (mid case {{im_mid}}x).
- **Horizon:** 12 months, to November 2027, checked against our [dated predictions](#predictions).
- **We turn constructive if two of these hold for a quarter:** the take stays at 5 bps or more after the airdrop ({{take_now}} bps over the last 30 days, {{take_last_week}} in the first week of November); revenue covers half of new issuance (it is {{f100_cover}}); a rule replaces the choice, with bought NEAR burned or locked on-chain (today none is, and {{ct_one_signer}} of it sits in a fund whose policy one Admin vote can change: [Rule or choice](#rule-or-choice-who-controls-the-revenue)).
- **It gets worse if:** the take falls back to its May–August level ({{take_mayaug}} bps), rivals start to beat 1Click's quotes, or the front-end fund sells or pays out its NEAR.

## For judges: the project in 3 minutes

**1. The answer**
- **Real.** Rebuilt from NEAR's three revenue wallets, it matches DefiLlama within {{rev_gap}} since the 2026-02-23 fee switch (about 1% on a single 30-day window), NEAR's own dashboard within {{wallets_gap}} and NEAR's BigQuery dataset to the last digit.
- **Too small for the token.** Buybacks offset {{offset_rebuilt}} of new NEAR ({{offset_window}}). Market cap is {{near_captured_mult}} captured revenue; supply stops growing only below {{breakeven_now}}.
- **Partly bought.** NEAR's take doubled from {{take_aug}} to {{take_oct}} bps in two months, {{jump_fd}} to {{jump_levels}} of it (depending on the method) from confidential swaps during an airdrop whose first drop cost {{drop1_over_uplift}} of the revenue it added. It is already easing: {{take_now}} bps over the last 30 days, {{take_last_week}} in the first week of November.
- **NEAR does not own the customer.** On 1Click, integrators keep {{oc_integrators_keep}} of the fee pool.
- **Anchored on NEAR mainnet, every day.** The frozen predictions, the manifest of every raw file and each day's dashboard bundle are written to SocialDB under [`near-revenue-audit.near`](https://nearblocks.io/address/near-revenue-audit.near) (and testnet); the dashboard's "Verify it in your browser" reads them back with a view call. The daily bot uses a key that can only call `set` on `social.near`.
- **A policy, not a rule.** Nothing bought is burned or locked; {{ct_one_signer}} of the NEAR held today sits in a fund whose policy one Admin vote can change ([Rule or choice](#rule-or-choice-who-controls-the-revenue)).
- **Priced level with its rivals.** In {{qr_rounds}} live quote rounds against Relay, Across and LI.FI, 1Click paid users the most in {{qr_best_share}} of swaps, with a median gap of {{qr_median}} to the best rival (positive: 1Click pays more): rivals are not undercutting NEAR Intents so far, on a small sample.

**Also tested, and easy to miss**
- **The track's own hypothesis (usage leads price): no.** {{ll_sig}} of {{ll_tests}} lead-lag tests significant after Holm, {{sg_sig}} of {{sg_tests}} on human-scale signers (F13).
- **The jump is dated by the data.** A break search puts it in the week ending {{dp_break}} (90%: {{dp_break_lo}} to {{dp_break_hi}}), the airdrop snapshot's week.
- **"Buyback" is not what the buyback wallet gets:** {{wf_bb_all_share}} of DefiLlama's figure ends there; {{wf_fe_share}} of those dollars went to the front-end fund ([decomposed to the dollar](REPORT.md#1-the-revenue-is-real)).
- **The buyback wallet, to a fraction of a NEAR:** {{rc_receipts}} receipts rebuild its balance to within {{rc_abs}} NEAR of what the chain reads (F19).
- **Still works when swaps go dark:** confidential swaps are invisible, but their fees reach NEAR's public wallets when the operators of the fee-recipient accounts withdraw them, and that is where revenue is measured (NEAR confirmed the route on {{na_date}}).
- **A pre-registered kill criterion triggered** and is reported as written; [`HYPOTHESES.md`](HYPOTHESES.md) is unchanged since [its first commit](https://github.com/Wilivms/near-revenue-audit/commit/8468ac7).

**2. Follow $100** ({{f100_from}} to {{f100_to}}, {{f100_vol}} of Intents volume)

| Of every $100 swapped through NEAR Intents | |
| --- | --- |
| Paid by users in fees (all parties) | {{f100_fees}} (DefiLlama's fee rate up to {{f100_fees_to}}: its later days were still being revised) |
| Reaches NEAR's three revenue wallets | **{{f100_near}}** (buyback multisig {{f100_bb}}, front-end fund {{f100_fe}}) |
| New NEAR issued over the same days | **{{f100_issued}}** |
| Revenue as a share of new issuance | **{{f100_cover}}** ({{offset_rebuilt}} over {{offset_window}}) |

*Which coverage is which: {{offset_rebuilt}} is February to October 2026 on the three wallets ({{offset_official}} on NEAR's own revenue series); {{f100_cover}} is the 30 days to {{f100_to}} at the latest price; the dashboard's live figure is the 30 days to yesterday. Snapshot figures: every number in this README is from the committed data, to {{data_to}}. The dashboard shows the same measures on the live 30 days (refreshed daily), so they can differ from these by a point; each carries its date.*

And on 1Click ({{oc_share_vol}} of Intents volume over the same days, where the retail apps and their fees are), each swap records what was sent and what was delivered, so the user's whole cost can be split. Per $100 on average: **{{sc_cost_100}}**, of which {{sc_int_100}} to integrators, **{{sc_near_100}} to NEAR** and {{sc_rest_100}} to solvers and networks ({{sc_near_share}} to NEAR, F18). By size:

{{sc_follow_table}}

Each row applies the measured cost of real swaps in the band from that size to three times it ($10–30, $100–300, …); the $1M row uses swaps of $300k–1M, as there were only a handful above $1M. The cost falls with size until about $3k (small swaps carry fixed network costs), is flat at {{sc_flat_lo}}–{{sc_flat_hi}} bps from $3k to $100k, then rises again above $100k as the solvers' spread widens, while NEAR's slice shrinks.

For supply to stop growing, the second bold line has to reach the third. On 1Click alone, a $100 swap pays {{f100_oc_pool}} in fees: {{f100_oc_int}} to integrators, {{f100_oc_near}} to NEAR.

**3. See it live: [near-revenue-audit.vercel.app](https://near-revenue-audit.vercel.app)**
- **Top of the page:** NEAR bought back per 100 issued, recomputed in your browser from live data.
- **"What would it take?"**: drag daily volume and NEAR's take rate until supply stops growing.
- **"Verify it in your browser"** (Checks section): one click reads the hashes anchored on NEAR mainnet and testnet, hashes the raw files, rebuilds the revenue from the raw receipts and compares it with this audit and NEAR's own dashboard. No key, no install.
- **"Every finding is a test"**: the {{claims_n}} findings, {{public_claims_n}} public claims about NEAR, six dated predictions and their on-chain anchors, all updated daily.

**4. Re-run it** (about 2 minutes, **no key, no account, no network after setup**: the private 1Click data enters only as committed daily aggregates, so `make oneclick-offline` rebuilds every 1Click table from them)

```
git clone https://github.com/Wilivms/near-revenue-audit && cd near-revenue-audit
make setup && . .venv/bin/activate
make check-clean     # → {{outputs_n}}/{{outputs_n}} outputs match the committed ones, {{claims_passed}} findings hold
make verify          # → prints every finding and the headline numbers above
```

**5. What only this project brings**
- **Revenue confirmed four independent ways, and it never revises**: DefiLlama, NEAR's dashboard, NEAR's BigQuery dataset and the withdrawals from `intents.near` agree within {{rev_gap}}; {{rv_rb_moved}} of {{rv_rb_pairs}} daily readings of the rebuilt revenue changed across {{rv_rb_snaps}} dated snapshots, while the aggregators revised their latest day of fees by up to {{rv_fee_factor}} (F16).
- **The questions the dashboards skip, answered with data**: the airdrop's role, who pays, and where the revenue now comes from: {{pool_share_late}} of what reaches the wallets since late September is paid out of the confidential pool (about $136M), worth {{pool_bps}} bps of confidential volume against {{pool_rest_bps}} on public ([REPORT section 10](REPORT.md#10-the-two-questions-put-to-near-what-the-data-said-and-nears-answer)). And the user's whole cost of a swap, $10 to $1M: NEAR keeps {{sc_near_share}} of it (F18).
- **What the price implies, run backwards**: at a 15% discount rate and 3% growth, NEAR's market cap needs {{im_mid}}x today's captured revenue, or {{im_g5}} a year of growth for five years (REPORT section 4).
- **Events tested against a placebo, not narrated**: the October exploit and six other NEAR events (halving, fee switch, airdrop, HSP-029…), each compared with the same before/after split at every ordinary date of the year (F17, REPORT section 11).
- **Every printed number traced**: [`NUMBERS.md`](NUMBERS.md) lists each of the {{numbers_n}} values in the documents and the dashboard with the line of code that computes it; tests re-render everything and include checks that must fail (a planted false finding, a tampered output).
- **Held to account**: every finding re-run in CI and stress-tested under {{rob_variants}} alternative choices (the one fragile finding says so); {{public_claims_n}} public claims tested at their own dates; six predictions timestamped on Bitcoin; [five corrections](#where-we-were-wrong-and-what-changed) dated in the research log.
- **Keeps itself current**: the dashboard refreshes every day, 1Click included, and each update is anchored on NEAR mainnet (`near-revenue-audit.near`) and testnet.

**Want more?** [`THESIS.md`](THESIS.md) is the one-page thesis (5 min). [`REPORT.md`](REPORT.md) is the full argument. [`FAQ.md`](FAQ.md) answers reviewers' objections. Everything below is the detail, with every number traceable to a command.

---

## The headline numbers, exactly

Each number with its window, its source and the command that rebuilds it. None of these commands needs a key or the network, and `make verify` prints all four.

| Number | What it is, exactly | Rebuild it |
| --- | --- | --- |
| **{{offset_rebuilt}}** of new NEAR offset | NEAR received by NEAR's three revenue wallets ÷ NEAR issued, {{offset_window}} (whole months since the 2026-02-23 fee switch). NEAR's own dashboard gives {{offset_official}} | `make supply official` |
| **{{near_captured_mult}}** market cap ÷ captured revenue | Market cap on {{mcap_date}} ({{near_mcap}}, CoinGecko) ÷ revenue the wallets received from {{r30_from}} to {{r30_to}}, annualised ×365/30 ({{r30_annual}} a year). Not the {{near_holders_mult}} on DefiLlama's holders revenue, which is used only to compare with peers on one definition | `make revenue comps` |
| **{{breakeven_now}}** break-even multiple | Supply stops growing when buybacks equal issuance ({{issuance}} of supply a year), so when market cap ÷ captured revenue falls to 1 ÷ {{issuance}}. At today's take that is about {{be_vol_now}} of daily volume | `make supply montecarlo` |
| **{{oc_integrators_keep}}** of the 1Click fee pool kept by integrators | 1Click swaps from {{oc_from}} to {{oc_to}} (partner API); fee pool = integrators' app fees + NEAR's protocol fee | `make oneclick-offline` recomputes it from the committed daily aggregates |

## Reading paths

| Time | Do | You see |
| --- | --- | --- |
| 2 min | Open the **[live dashboard](https://near-revenue-audit.vercel.app)** | the live reading (NEAR bought back per 100 issued, recomputed in your browser), then the simulator: move volume and take rate, see break-even |
| 5 min | Read **[`THESIS.md`](THESIS.md)** | the claim, evidence for and against, what would change our mind, what could not be computed, on one page |
| 2 min | Run `make setup && . .venv/bin/activate && make check-clean` | every output rebuilt from committed data and compared: `{{outputs_n}}/{{outputs_n}} outputs match`, `{{claims_passed}} findings hold` |
| 3 min | Open **[REPORT section 9](REPORT.md#9-public-claims-checked)** | {{public_claims_n}} public claims about NEAR tested at their own dates |
| as needed | **[`REPORT.md`](REPORT.md)** (the full argument), **[`FAQ.md`](FAQ.md)** (reviewer questions), **[`RESEARCH_LOG.md`](RESEARCH_LOG.md)** ({{log_n}} dated entries, dead ends and corrections), **[`HYPOTHESES.md`](HYPOTHESES.md)** (written before the tests), **[`predictions/`](predictions/)** | |

## Why this thesis is different

**Findings this thesis adds**
- **The doubling was partly bought.** NEAR's take went from {{take_aug}} to {{take_oct}} bps between August and October; confidential swaps under the NEAR@3.33 airdrop explain {{jump_fd}}–{{jump_levels}} of the rise, and the first drop cost {{drop1_over_uplift}} of the revenue it added.
- **NEAR does not own the customer.** On {{oc_swaps_30}} 1Click swaps from the partner API, integrators keep {{oc_integrators_keep}} of the fee pool; the 20 bps that NEAR's published fee schedule sets for integrator swaps is paid on a small part of their volume. November's drop came from one integrator's burst ending, while NEAR's own front-end revenue held.
- **NEAR's own revenue series runs {{series_over_wallets}} above what its three revenue wallets receive**, every month, while the wallet totals agree within {{wallets_gap}}.
- **It is already easing, and the model said so by failing.** The weekly fit missed its first unseen week ({{oos_actual}} against {{oos_pred_fd}}–{{oos_pred}} predicted). In early November the take fell to {{take_last_week}} bps on three sources while confidential TVL fell {{tvl_from_peak}} from its peak.
- **The two questions put to NEAR, now answered ({{na_date}}):** confidential swaps reach the buyback multisig at about {{oq_bb_conf}} bps, an effective blend of route rates NEAR puts between {{na_lo}} and {{na_hi}} bps, paid first to dedicated recipient accounts whose operators decide when it moves; the {{series_over_wallets}} gap between NEAR's revenue series and its wallets is still best explained by quote improvement (without it: {{oq_gap_ytd_ex}} this year), which NEAR's answer fits but does not confirm. [REPORT section 10](REPORT.md#10-the-two-questions-put-to-near-what-the-data-said-and-nears-answer).
- **Most of NEAR's revenue now comes out of the confidential pool.** On the public chain, the share of the NEAR reaching the buyback multisig and the front-end fund that passes through accounts funded by the confidential pool (about $136M, the size of NEAR's confidential TVL) rose from {{pool_share_jun}} in June to {{pool_share_oct}} in October ({{pool_share_late}} since late September). Per dollar of confidential volume it is worth {{pool_bps}} bps, against {{pool_rest_bps}} bps for the rest on public volume: the confidential premium, measured from the payouts. (`make bigquery`)
- **Transaction counts mislead.** Over two 12-day windows (20–31 October, 1–12 November), transactions to `intents.near` changed {{bq_is_tx}} while NEAR's captured revenue changed {{bq_is_rev}}. NEAR's BigQuery dataset shows why: {{bq_is_self_inc}} of the increase is `intents.near` signing its own transactions; transactions from everyone else changed {{bq_is_others}}. A dashboard that counts transactions reads November as a boom. (`make bigquery`)
- **Valuation:** valued like peers whose holders receive revenue, this revenue supports about {{price_at_peer}} a NEAR, against {{price_now}} (daily close, {{price_date}}).

**Every number checked against independent sources**
- Revenue rebuilt from the chain matches DefiLlama within {{rev_gap}} since the fee switch and NEAR's own dashboard within {{wallets_gap}}; NEAR's public BigQuery dataset matches the wallet histories **to the last digit** ({{bq_rev_near}} NEAR) and issuance within {{bq_supply_gap}}.

**Held to account in public**
- {{claims_passed}} findings with explicit pass conditions, re-checked in CI on every commit; documents rendered from the outputs, so no figure is typed by hand.
- {{public_claims_n}} claims by NEAR, Nansen, analysts and the press tested at their own dates: {{public_claims_survive}} survive, {{public_claims_close}} are close, {{public_claims_fail}} do not hold.
- Hypotheses and kill criteria written before the analysis; the weekly model missed its first unseen week and the report says so.
- Six dated predictions, frozen on 2026-11-11, timestamped in Bitcoin and anchored on NEAR mainnet and testnet; two resolve before judging (P1 so far: {{p1_so_far}}, threshold 5.0).

**Reproducible by anyone**
- Offline from committed snapshots, one command, no key: `make check-clean`. Works with any Python (`make setup` fetches 3.12 if needed) and on a ZIP download.
- The 1Click results, which come from a partner API, are recomputed from published daily aggregates without the key (`make oneclick-offline`, finding F15); see [1Click data](#1click-data-what-you-can-check-without-a-key).

## Where we were wrong, and what changed

Kept in the open because a thesis is only as good as its corrections. Each one is dated in [`RESEARCH_LOG.md`](RESEARCH_LOG.md).

| What we said | What the data then showed | What changed | Log |
| --- | --- | --- | --- |
| A weekly fit explains NEAR's revenue from public and confidential volume | It missed its first unseen week: {{oos_actual}} actual against {{oos_pred_fd}}–{{oos_pred}} predicted | The airdrop is now "the largest identified driver" of the jump, {{jump_fd}}–{{jump_levels}} of it, not "most of it" | 30, 32 |
| Confidential swaps pay NEAR about 11 bps | The 11 bps came from a trend in the front-end fund; fitted wallet by wallet, the buyback multisig gets {{oq_bb_conf}} bps | Matches NEAR's own Dune fee table (7.4 bps) | 42 |
| The airdrop's cost cancels the revenue it added | Drop 1 cost {{drop1_over_uplift}} of the uplift, not all of it | Reported as a net gain, small against supply | 32 |
| The front-end fund "paid four 50,000 USDC invoices from revenue" | Its full proposal history shows {{ct_fe_stable}} paid in stablecoins, the invoices among them | Every payment listed with its transaction, facts only, in REPORT's appendix | 66 |
| The Monte Carlo engine sizes 2027 | In a walk-forward test it was too optimistic for 2026 | The 2027 figures are flagged as more likely too high than too low | 21 |
| The 92% integrator share covered 2.6M swaps | 2.6M was every swap collected at the time ({{oc_swaps}} now); the 30-day window holds {{oc_swaps_30}} | Both counts published separately; the 92% itself was right | 36 |

## Rule or choice: who controls the revenue

A buyback can be a rule (code that buys and burns or locks, whatever happens) or a choice (people who decide each time). Multisigs and DAOs are a normal way to run a treasury; this section only measures what a NEAR holder can count on today. Read with public view calls on NEAR mainnet on {{ct_date}} at block {{ct_block}} (`make control-fetch`, no key; `make control` offline), together with each wallet's full history. Facts only; every payment, with its transaction, is listed in [REPORT appendix](REPORT.md#appendix-every-payment-from-the-two-revenue-daos).

| Link | Signatures needed (read on {{ct_date}}) | What the history shows |
| --- | --- | --- |
| `intents.near` (where swaps settle) | protocol fee {{ct_fee_pips}} pip (0.01 bps); no full-access key | NEAR's revenue comes from the fees 1Click and front-ends set, not from the contract's own fee |
| 1Click fund (`1csfundsadmin.sputnik-dao.near`) | DAO of {{ct_oc_members}} accounts; {{ct_oc_pay}} approvals to pay | forwarded {{ct_oc_to_bb}} NEAR to the buyback multisig; {{ct_oc_one}} proposals were approved by a single vote, at a time when one vote was enough. One of them sent {{ct_oc_implicit}} NEAR described as "fees accrued by mistake" to one account in April (a refund would fit that description; the proposal says no more) |
| Buyback multisig (`buybacks.multisignature.near`) | {{ct_ms_conf}} of {{ct_ms_keys}} keys; no full-access key | {{ct_ms_requests}} requests ever; holds {{ct_ms_bal}} NEAR (read on {{ct_date}}); has sent out {{ct_ms_out}} NEAR ({{ct_ms_out_share}} of what it received) |
| Front-end fund (`fefundsadmin.sputnik-dao.near`) | DAO of {{ct_fe_members}} accounts; {{ct_fe_pay}} approvals to pay; the policy itself can be changed with **{{ct_fe_policy}} Admin vote** (used once, on {{ct_fe_policy_change_day}}) | holds {{ct_fe_bal}} NEAR; has paid {{ct_fe_stable}} in stablecoins to three `aurora…` accounts, {{ct_fe_liq}} of it to `auroraliqsupport.near`, {{ct_fe_stable_since}} after the buyback programme began. A payment to an operating partner of the front-end would fit; part predates the buybacks; the proposals give no further detail |

**Nothing is burned and nothing is locked.** The {{ct_held}} NEAR bought back sits in two places that can move it with two approvals; {{ct_one_signer}} of it is in the fund whose policy one Admin vote can change. None of this says anyone will sell. It says the buyback is a policy, not a mechanism, and F3's offset counts on the policy holding. A burn or a time lock would make it a rule: that is the third condition in the verdict above.

## What NEAR could do, and how to use this

**Levers, measured on the same 30 days as Follow $100** (`make deeper`; no volume response assumed, and the fee test cannot rule one out):

{{dp_lever_table}}

No single lever reaches 100%; the best combination here reaches {{dp_lever_max}}. Today NEAR earns {{dp_int_bps}} bps on the volume 1Click integrators bring ({{sc_near}} bps on all 1Click volume, users without an integrator included) against the 20 bps it publishes; charging it would add about {{dp_gain20}} a month if no one left.

**Path to rules.** Each link in [Rule or choice](#rule-or-choice-who-controls-the-revenue) could become a rule with tools NEAR already has: the buyback multisig could send what it buys to a contract that locks it (a time lock, or a burn); the front-end fund's policy could require more than one Admin vote to change; a House of Stake proposal (the way HSP-029 cut issuance) could make the fee and its destination a protocol commitment.

- **What it means for holders:** staking keeps a holder's share of the network ({{dp_staker_real}} a year in real terms, before commission); not staking, {{dp_unstaked_real}} a year. Buybacks today justify {{dp_just_base}} of the market cap ({{dp_just_bear}} to {{dp_just_bull}} across cases).
- **For NEAR's teams:** the 21% gap in the published revenue series, the fee on confidential swaps and the front-end fund's policy are the three places where a published rule would remove doubt.
- **For builders and integrators:** the cost table above is what your users pay, band by band; NEAR keeps {{sc_near_share}} of it. Every number here is rebuilt by `make check-clean` with no key.

## Findings, each one a check

`make verify` rebuilds every document from the outputs and re-runs these checks; it fails if a finding no longer follows from the data or a document has drifted from it. Result on the committed data: **{{claims_passed}} hold**.

{{claims_table}}

## Try it (do X → see Y)

| What would it take? (simulator) | Every finding as a live check |
|---|---|
| [![Simulator](docs/img/simulator.jpg)](https://near-revenue-audit.vercel.app/#simulator) | [![Checks](docs/img/checks.jpg)](https://near-revenue-audit.vercel.app/#checks) |

Everything below runs offline on the committed snapshots in `data/raw/` (listed with their sha256 in `data/raw/MANIFEST.json`). Needs Python 3.12 or later (pandas 3, numpy 2.5; `make setup` gets it if yours is older) and `make`; no key, no account, no network. `make check-clean` takes about a minute; it also works on a ZIP download without git.

```bash
git clone https://github.com/Wilivms/near-revenue-audit && cd near-revenue-audit
make setup && . .venv/bin/activate   # Python 3.12+ and four pinned packages; fetches Python 3.12 with uv if yours is older
make check-clean      # rebuilds everything, runs the tests, then compares every output with the committed one
make verify           # renders README/REPORT/FAQ/THESIS from the outputs and re-checks the findings
```

| Command | You should see |
| --- | --- |
| `make check-clean` | the tests pass, then `{{outputs_n}}/{{outputs_n}} outputs match the committed ones` (text exactly, numbers to 1e-9) |
| `make verify` | `{{claims_passed}} findings hold` and no stale document |
| `make revenue` | revenue rebuilt from the 3 revenue wallets vs DefiLlama: {{rev_rebuilt_exact}} vs {{rev_llama_exact}} since the fee switch |
| `make official` | the same wallets against NEAR's own dashboard ({{wallets_gap}} apart), the take rate on both revenue definitions, capture by mechanism |
| `make confidential` | the weekly fit ({{fit_pub}} bps public, {{fit_conf}} confidential; {{fd_conf}} on week-to-week changes), the share of the jump explained, the airdrop counterfactual, the out-of-sample week, H4.1 |
| `make supply` | Feb–Oct 2026: {{issued_feb_oct}} NEAR issued, {{captured_feb_oct}} captured ({{offset_rebuilt}}) |
| `make montecarlo` | 11 scenarios to end-2027; base case {{mc_base}} of 2027 issuance offset; break-even at {{be_vol_now}}/day of volume at {{take_now}} bps |
| `make governance` | HSP-029 read from `vote.dao`: {{hsp_for}} of veNEAR cast in favour, timelock ends {{hsp_timelock_end}} |
| `make leadlag` | {{ll_tests}} lead-lag tests of usage against price, {{ll_sig}} significant after Holm |
| `make bigquery` | NEAR's BigQuery dataset against the pipeline's sources: revenue wallets {{bq_rev_near}} NEAR on both, issuance within {{bq_supply_gap}}, daily activity identical on {{bq_days}} days |
| `make anchor-check` | the hashes anchored on NEAR mainnet (`near-revenue-audit.near`) and testnet read back with view calls and matched to the files: predictions, raw-snapshot manifest, daily bundle (`anchors: OK`; needs network) |
| `make oneclick-offline` | the 1Click figures (integrator shares, the November take, the fee-schedule test) recomputed from `data/processed/oneclick_daily.csv`, the published daily aggregates, without the partner key: `all agree` (finding F15) |
| `make swaps` | without a partner key: a message that the per-swap 1Click data is private and not committed; its aggregates in `data/processed/` are what the documents read. With `INTENTS_JWT` in `.env`: `python3 -m src.ingest.intents_explorer`, then `make swaps` |
| `make predictions` | six frozen predictions, resolved as their dates pass |
| `make dashboard-serve` | the dashboard at http://localhost:8000 |

With network access, `make refresh` fetches fresh snapshots and re-runs everything. A daily GitHub Action does this and commits `dashboard/live.json`, which the hosted dashboard loads first; `dashboard/data.json` stays the reproducible one.

## 1Click data: what you can check without a key

The 1Click results come from the NEAR Intents Explorer API, which needs a partner key. Its terms do not allow archiving or redistributing the swaps, so they are not in the repository.

| | Without a key | With a free partner key |
| --- | --- | --- |
| Integrators' share of the fee pool ({{oc_integrators_keep}}), each integrator's share of app fees and of NEAR's revenue | ✅ `make oneclick-offline` recomputes them from `data/processed/oneclick_daily.csv` (daily sums by integrator, route type, NEAR fee tier, ZEC; no swap or address) | rebuilt from the swaps |
| November: NEAR's 1Click take with and without Trust Wallet, revenue without an integrator, ZEC | ✅ same | rebuilt from the swaps |
| NEAR's fee schedule against what integrators pay | ✅ same | rebuilt from the swaps |
| Sender concentration and round trips ({{q_rt_vol}} of volume), retention across sample weeks | committed results only (`oneclick_quality.json`, `retention.csv`) | ✅ rebuilt from the swaps |

**Getting a key:** sign in at [partners.near-intents.org](https://partners.near-intents.org/home) and copy the JWT from the Partner Dashboard (the 1Click docs: [authentication](https://docs.near-intents.org/integration/distribution-channels/1click-api/authentication)). Put it in `.env` as `INTENTS_JWT=...`, then `python3 -m src.ingest.intents_explorer --since 2026-10-11T00:00:00Z --until 2026-11-11T00:00:00Z` (about 45 minutes: the API allows one request every 5 seconds) and `make swaps`.

## Judging map

| Criterion | Where to check it |
| --- | --- |
| Runs as described | `make check-clean` (CI runs it on every push: badge above); `make verify`; `data/raw/MANIFEST.json` with a test that every snapshot matches its hash |
| Evidence, not conviction | {{claims_n}} findings with explicit pass conditions (above); hypotheses and kill criteria registered before the analysis ([`HYPOTHESES.md`](HYPOTHESES.md), unchanged since its first commit); results against expectations reported as written (H4.1 rejected, the fit's out-of-sample miss, a kill criterion triggered on 1Click) |
| Technical implementation | revenue rebuilt from wallet histories ([`revenue_wallets.py`](src/analysis/revenue_wallets.py)); supply from archival-RPC headers ([`supply.py`](src/analysis/supply.py)); {{oc_swaps}} swaps from the Intents Explorer API ([`intents_explorer.py`](src/ingest/intents_explorer.py), [`swaps.py`](src/analysis/swaps.py)); robustness of the channel fit ([`confidential.py`](src/analysis/confidential.py)); joint block bootstrap with a walk-forward backtest ([`montecarlo.py`](src/analysis/montecarlo.py), [`backtest_mc.py`](src/analysis/backtest_mc.py)); governance read on-chain ([`governance.py`](src/analysis/governance.py)) |
| Design | the dashboard: a what-if simulator on the break-even identity, live kill criteria, a scenario fan chart, a "show the numbers" table under each chart and the sources listed on the page; light theme, phone widths, reduced-motion support |
| Impact | findings that change how NEAR's revenue should be read: the September jump decomposed and costed, the integrator economics of 1Click, NEAR's published revenue series running {{series_over_wallets}} above what its wallets receive, a public threshold ($177M/day) shown to be far too low ({{be_vol_now}} at today's take) |
| Originality | swap-level data no other thesis uses; an incentive's cost set against the revenue it bought; a model whose own failure is published; NEAR's dashboard audited against the chain |
| Sustainability | `make refresh` and a daily Action; predictions that resolve from 2026-11-15 to 2027-04-02 with a resolver; MIT licence |

## Predictions

Six predictions were frozen on 2026-11-11 in [`predictions/PREDICTIONS.csv`](predictions/PREDICTIONS.csv): sha256 committed next to it (checked by a test) and timestamped in Bitcoin with OpenTimestamps, confirmed in block 975,397 (`ots verify predictions/PREDICTIONS.csv.ots`), and anchored on NEAR: the same sha256 is stored in SocialDB on NEAR mainnet under `near-revenue-audit.near/audit/predictions` (transaction {{anchor_main_pred_tx}}; the raw-snapshot manifest in {{anchor_main_snap_tx}}) and on testnet under `near-revenue-audit.testnet/audit/predictions` (transaction {{anchor_pred_tx}}). The raw-snapshot manifest ({{anchor_snap_tx}}) and the dashboard bundle ({{anchor_daily_tx}}) are anchored the same way at each release (`node anchor/anchor.mjs`); the daily refresh also anchors its bundle when the `NEAR_TESTNET_KEY` repository secret is set. `make anchor-check` reads them back with a view call, no key needed. Two resolve before judging starts (P1, P2 on 2026-11-15), one on its second day (P3), the rest by April 2027. `make predictions` resolves those whose date has passed; results go to [`predictions/RESULTS.md`](predictions/RESULTS.md).

Reading so far, on data to {{data_to}} (not a resolution): **P1** {{p1_so_far}} against a threshold of 5.0; **P2** {{p2_so_far}} against 140M; **P3** {{p3_so_far}}. The daily refresh updates these on the dashboard's Checks section.

**What was fixed before the data, and what after.** Being plain about the order is the point of pre-registering.

| Rule | Fixed on | Before or after seeing the data | Where it is checked |
| --- | --- | --- | --- |
| Hypotheses H1.1–H5.1 and what would prove each wrong | 2026-10-29 ([`HYPOTHESES.md`](HYPOTHESES.md), unchanged since) | before the analysis (after a one-day data probe, noted in the file) | REPORT, each against its hypothesis |
| Kill criteria (three tripwires) | 2026-10-29 | before | the dashboard, live; one triggered and is reported as written |
| Confidential TVL tripwire | about 2026-11-10 (log 29) | after: marked "added after the fact" | reported separately |
| Predictions P1–P6 | 2026-11-11 (Bitcoin timestamp; NEAR testnet anchor; mainnet anchor 2026-11-14) | before each outcome | `make predictions`; results written on testnet the day they resolve |
| The verdict's rule (two of three conditions for a quarter) and what would refute "partly bought" | 2026-11-14 | after the analysis; recomputed daily from then, so it cannot be tuned to future data | `make verdict`, dashboard banner |

**What would prove our main reading wrong.** If NEAR's take holds at 5 bps or more for 60 days (about nine weeks), the "partly bought" reading is wrong and the September jump was durable repricing. Tracked weekly: the current streak is {{vd_refute_streak}} week(s).

## What NEAR's own dashboard shows, and what this adds

NEAR published [revenue.near.org](https://revenue.near.org/) in November 2026, after this rebuild. It shows **how much**; this audit asks what it is worth.

| Question | revenue.near.org | This audit |
| --- | --- | --- |
| How much revenue, how many NEAR bought? | Yes | Rebuilt independently from the chain; wallets agree within {{wallets_gap}}; its revenue series runs {{series_over_wallets}} above them |
| Who pays it? | No | Per integrator and per asset on {{oc_swaps}} 1Click swaps, to {{oc_to}} |
| What did the growth cost? | No | Drop 1 of NEAR@3.33 cost {{drop1_over_uplift}} of the revenue uplift; net {{net_near}} NEAR removed |
| Will it last? | No | Pre-registered kill criteria, a fit that failed out of sample, dated predictions |
| What does it mean for the token? | Offset to date | The break-even identity ({{breakeven_now}}, {{breakeven_cut}} after HSP-029, vs {{near_captured_mult}} today), a 2027 Monte Carlo with a backtest, peers, holder risk and dilution |

## Method

| Pillar | Question | Main sources |
| --- | --- | --- |
| 1. Ledger | Does reported revenue reach NEAR's wallets, and does it stay there? | NearBlocks (3 revenue wallets), DefiLlama, revenue.near.org, DAO proposals read on-chain |
| 2. Supply | Do buybacks offset issuance? | Archival RPC total supply, revenue wallets, HSP-029 on `vote.dao` |
| 3. Quality of revenue | Who pays, through which channel, on which asset? | {{oc_swaps}} 1Click swaps (NEAR Intents Explorer API), NEAR's Dune dashboard |
| 4. Incentives | How much growth is bought (NEAR@3.33)? | NEAR's Dune dashboard and revenue.near.org (confidential volume and TVL) |
| 5. Valuation | Where does it go by end-2027? | Monte Carlo (joint block bootstrap), walk-forward backtest |
| 6. Context | Peers, competitors, usage vs price, the holder's view | DefiLlama, CoinGecko, NearBlocks charts, RPC validators |

**Why these tolerances.** Each finding's pass condition is in its row above; the bands are set by measured noise, not taste:
- **F1 (±2%)**: DefiLlama values revenue at its own prices and day boundaries, so a small gap is expected (measured: {{rev_gap}}); 2% leaves room for that while a missing flow would show. REPORT section 12 re-runs it with other prices and windows.
- **F2 (±1%)**: the same wallets read by two indexers should agree up to receipts indexed at different times (measured: {{wallets_gap}}).
- **F3 (20%)**: the hypothesis written on 2026-10-29 (H2.1), kept as written.
- **F19 (1 NEAR)**: the only expected difference is the gas of the wallet's own calls, which its receipt list does not itemise (measured: {{rc_gap}} NEAR).
- Every finding is also re-run under {{rob_variants}} alternative choices (REPORT section 12); the one that moves (F5) says so.

## NEAR integration

A data project: NEAR is the subject and the main source. It reads mainnet through RPC and archival RPC (total supply at chosen blocks, validators, protocol config, `intents.near` views for the fee and fee collector, the House of Stake proposal on `vote.dao`), NearBlocks (wallet histories, `intents.near` admin calls, daily chain activity), NEAR's public BigQuery dataset (a third-source check, `sql/`), the NEAR Intents Explorer API (per-swap 1Click data), and NEAR's own Dune and revenue dashboards. It also writes to NEAR. On mainnet, the account `near-revenue-audit.near` holds the sha256 of the frozen predictions and of the raw-snapshot manifest on SocialDB (`social.near`), signed by its owner from the dashboard's [`/anchor/`](https://near-revenue-audit.vercel.app/anchor/) page ([transaction](https://nearblocks.io/txns/8Wt4twDzdZHn2YsBrnMfrbXTDqQam5vFcPDAyNsNLyM6)). The daily refresh then anchors each day's bundle on mainnet with a function-call key that can only call `set` on `social.near` (gas allowance only; it cannot move NEAR), and release anchors (predictions, manifest, bundle) run from the `anchor-release` workflow. On testnet too: the sha256 of the frozen predictions, of each raw-snapshot manifest and of every day's dashboard bundle go to SocialDB under `near-revenue-audit.testnet` (`anchor/anchor.mjs`, near-api-js), so anyone can check with a view call that what is published is what was anchored, and when. The owner's full-access key never left his wallet; the mainnet function-call key is a GitHub secret; the testnet key and the read-only Explorer API key stay in a git-ignored `.env`.

## Data sources and how they were obtained

- **DefiLlama API** (fees, revenue, holders revenue, volume of NEAR Intents; NEAR and BTC prices; peers), **CoinGecko** (market caps), **NEAR RPC and archival RPC**, **NearBlocks API**.
- **NEAR Intents Explorer API**: per-swap 1Click data; needs a partner key in `INTENTS_JWT` (git-ignored `.env`, never committed; a key is free at partners.near-intents.org). Its terms do not allow archiving or redistributing the swaps, so they are not committed. What is committed: `data/processed/oneclick_daily.csv`, daily sums by integrator, route type, NEAR fee tier and ZEC flag (no swap, sender or address), from which `make oneclick-offline` recomputes every 1Click figure the documents quote (finding F15); the collector (`python3 -m src.ingest.intents_explorer`) rebuilds the rest with your own key. Collected up to {{oc_to}}. The daily refresh keeps the live dashboard's 1Click figures current with the same key (a repository secret): it holds a rolling 31-day window of swaps in this repository's private GitHub Actions cache, collects only the new days, and commits only the dashboard bundle; per-swap data is never committed or published (the key holder checked this use with the provider for a non-profit project).
- **NEAR's Dune dashboard** ([dune.com/near/near-intents](https://dune.com/near/near-intents)): Dune's API needs a paid plan, so the public result tables were read page by page in a browser and saved as text in `data/raw/dune/`, with each query id in the file header.
- **NEAR's revenue dashboard** ([revenue.near.org](https://revenue.near.org/)): its series are embedded in the page; `make refresh` saves them to `data/raw/near_revenue/`.
- **NEAR's public BigQuery dataset** (`bigquery-public-data.crypto_near_mainnet_us`): four queries in [`sql/`](sql/), run by hand in the free BigQuery sandbox on 2026-11-13, results in `data/raw/bigquery/`. `make bigquery` compares them with the pipeline's sources: the NEAR sent to the three revenue wallets is the same to the last digit as the NearBlocks histories ({{bq_rev_near}} NEAR to {{bq_rev_to}}), net issuance Feb–Oct is within {{bq_supply_gap}} of the archival-RPC series, and daily transactions and signers match NearBlocks' charts on all {{bq_days}} days (finding F14). The wallet query scans about 850 GB, most of the sandbox's free monthly terabyte.

## Hackathon disclosures

- **Timeline**: first commit 2026-10-29, after the 2026-10-19 announcement (Q-001); everything here was built in the hackathon window.
- **One project**: this is the author's only submission to NEAR HACKATHON.
- **Libraries and tools** (Q-005). Code written with the help of AI assistants (Claude).

  | Tool | Version | Licence | Used for |
  | --- | --- | --- | --- |
  | Python | 3.13 (3.12+ works) | PSF | every analysis step |
  | requests | 2.34.2 | Apache-2.0 | fetching public data |
  | pandas | 3.1.0 | BSD-3-Clause | tables and time series |
  | numpy | 2.5.4 | BSD-3-Clause | statistics, Monte Carlo |
  | pytest | 9.2.0 | MIT | tests |
  | uv | any | Apache-2.0 / MIT | `make setup` fetches Python if missing (optional) |
  | Node.js | 22 | MIT | writing anchors only |
  | near-api-js | 4.0.4 | MIT and Apache-2.0 | signing the testnet anchors |
  | NEAR Wallet Selector | 10.1.4 | Apache-2.0 / MIT | the mainnet anchor page (the owner signs in their wallet) |
  | opentimestamps-client | any | LGPL-3.0 | Bitcoin timestamp of the predictions (optional, to verify) |
  | Playwright | as installed | Apache-2.0 | screenshots of the dashboard (not needed to rebuild) |

  The dashboard is vanilla HTML, CSS and SVG with no library; it is hosted on Vercel. Exact Python versions are pinned in `requirements.txt`; CI rebuilds everything on a fresh checkout at every push ([tests](https://github.com/Wilivms/near-revenue-audit/actions/workflows/tests.yml)), and `scripts/fresh_clone_check.sh` does the same on your machine.
- **Not investment advice.** Independent research, not affiliated with NEAR Foundation, its teams or any integrator. The author holds about 1.7 NEAR, bought on 2026-11-14 only to pay for the mainnet anchor.
- **Code frozen at the deadline.** The tag [`hackathon-submission`](https://github.com/Wilivms/near-revenue-audit/tree/hackathon-submission) marks the last human commit before 2026-11-14 23:59 UTC. Every later commit is the daily refresh workflow (data snapshots, `live.json`, the anchors log), committed as `near-revenue-audit bot`; no code changes after the tag, except one commit on 2026-11-24, after the initial judging round (results announced 2026-11-18). It fixes two bugs triggered by the date and hardens the refresh, nothing else: (1) from 2026-11-17, when prediction P3 came due, `make check-clean` crashed on P3's empty `metric_args`; an empty `metric_args` now reads as no arguments (`src/predictions.py`, one line); (2) the refresh's `results` anchors leaked into `data.json` and broke the byte-for-byte rebuild; they are now left out like the `daily` ones (`src/analysis/dashboard_data.py`, one line); (3) the daily refresh now publishes nothing when NearBlocks is unreachable, instead of failing or publishing stale wallet data (`.github/workflows/refresh.yml`). No number, analysis, document, prediction or threshold changed; `git diff hackathon-submission main` shows the whole change. `make check-clean` passes at every simulated date from 2026-11-24 to 2026-12-24 (58/58 outputs match each day). The tag still points at the submitted code. After the shortlist was announced (2026-11-29), the project continues as research, outside the hackathon: each change is logged in the research log from entry 70, starting with NEAR's answer to the two open questions (2026-11-30).

## License

MIT for the code and the analysis. The snapshots in `data/raw/` are public API responses (DefiLlama, CoinGecko, NearBlocks, NEAR RPC, revenue.near.org, results of our own queries on NEAR's BigQuery dataset), kept unchanged and dated so that every number can be re-run and checked against its anchor; they remain under their providers' terms and are used here for non-commercial research, with attribution in [Data sources](#data-sources-and-how-they-were-obtained). A provider that wants its snapshots removed can open an issue; `make refresh` re-fetches them. Per-swap 1Click data is not in the repository (see above).
