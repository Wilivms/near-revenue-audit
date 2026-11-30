"""The two questions put to NEAR, what the committed data says about each, and NEAR's answer (2026-11-30).

1. What does NEAR earn on a confidential swap? NEAR publishes no rate. The weekly fit on total revenue
   gives 11 bps in levels and 5.5 in first differences; NEAR's Dune fee table shows 7.4. Here the same
   fit is run per wallet: the buyback multisig and the front-end fund separately, Aug-Oct 2026, with a
   bootstrap, leave-one-week-out and first differences.
2. Why does NEAR's revenue series run above what its three revenue wallets receive? revenue.near.org
   splits its capture into three mechanisms (front-end fees, B2B partners, quote improvement) over four
   windows (7 days, 30 days, year to date, all time). Revenue in USD for each is the capture share times
   gross fees (its own fee series); it is compared with what the wallets received over the same window.

NEAR answered on 2026-11-30, by email from the NEAR Intents team (after the hackathon): the 1 pip in intents.near's fee view is only the protocol-level fee;
confidential intents carry a separate fee layer, paid to dedicated recipient accounts (not to buybacks.multisignature.near),
at rates that vary by route (for example 20 bps for the admin recipient, 1 bp on multichain and stable pairs), and those
fees sit in the recipients' confidential balances until their operator moves them. This module checks the measured rates
against that range, reads what mix of the two quoted routes they imply, tests for the withdrawal lag that answer predicts,
and states how much reported revenue is held outside the three wallets.

Inputs: confidential_weekly.csv, revenue_rebuilt_daily.csv, bigquery_crosscheck.json, the latest data/raw/near_revenue snapshot.
Output: data/processed/open_questions.json
"""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

from ..ingest.sources import RAW
from .ledger import OUT

# NEAR's answer, quoted in REPORT section 10. Two example routes, not a full price list.
NEAR_ANSWER = {"date": "2026-11-30", "protocol_fee_pips": 1,
               "route_bps": {"multichain and stable pairs": 1.0, "admin recipient": 20.0}}
WALLETS = {"buyback multisig": "rebuilt_buybacks_usd", "front-end fund": "rebuilt_fefundsadmin_usd"}


def _fit(df: pd.DataFrame, y: str) -> np.ndarray:
    a = df[["confidential_usd", "public_usd"]].to_numpy()
    return np.linalg.lstsq(a, df[y].to_numpy(), rcond=None)[0] * 1e4


def confidential_fee() -> dict:
    c = pd.read_csv(OUT / "confidential_weekly.csv", index_col=0, parse_dates=True).dropna()
    rng = np.random.default_rng(7)
    out = {"weeks": int(len(c)), "from": str(c.index.min().date()), "to": str(c.index.max().date())}
    for name, col in WALLETS.items():
        lv, fd = _fit(c, col), _fit(c.diff().dropna(), col)
        loo = [_fit(c.drop(i), col)[0] for i in c.index]
        boot = [_fit(c.iloc[rng.integers(0, len(c), len(c))], col)[0] for _ in range(2000)]
        out[name] = {"confidential_bps": float(lv[0]), "public_bps": float(lv[1]), "first_diff_confidential_bps": float(fd[0]),
                     "first_diff_public_bps": float(fd[1]), "loo_min": float(min(loo)), "loo_max": float(max(loo)),
                     "boot_p5": float(np.percentile(boot, 5)), "boot_p95": float(np.percentile(boot, 95)),
                     "corr_with_confidential": float(c[col].corr(c["confidential_usd"])), "corr_with_public": float(c[col].corr(c["public_usd"]))}
    return out


def withdrawal_lag() -> dict:
    """If confidential fees wait in recipients' balances until an operator withdraws them, the buyback multisig's weekly
    inflow should also follow the previous week's confidential volume. Correlations at lags 0-2, and a fit with lags 0 and 1."""
    c = pd.read_csv(OUT / "confidential_weekly.csv", index_col=0, parse_dates=True).dropna()
    y, x = c["rebuilt_buybacks_usd"], c["confidential_usd"]
    d = pd.DataFrame({"c0": x, "c1": x.shift(1), "p": c["public_usd"], "y": y}).dropna()
    fit = lambda df: np.linalg.lstsq(df[["c0", "c1", "p"]].to_numpy(), df["y"].to_numpy(), rcond=None)[0] * 1e4
    b, rng = fit(d), np.random.default_rng(7)
    boot = np.array([fit(d.iloc[rng.integers(0, len(d), len(d))])[1] for _ in range(2000)])
    p5, p95 = np.percentile(boot, [5, 95])
    return {"weeks": int(len(d)), "corr_by_lag": {str(k): float(y.corr(x.shift(k))) for k in (0, 1, 2)},
            "lag0_bps": float(b[0]), "lag1_bps": float(b[1]), "public_bps": float(b[2]), "total_confidential_bps": float(b[0] + b[1]),
            "lag1_share": float(b[1] / (b[0] + b[1])) if b[0] + b[1] else None,
            # this week's and last week's volume move together, so the split between them is weakly identified
            "corr_c0_c1": float(d["c0"].corr(d["c1"])), "lag1_boot_p5": float(p5), "lag1_boot_p95": float(p95),
            "lag_established": bool(p5 > 0)}


def near_answer(cf: dict) -> dict:
    """The measured rates against the route rates NEAR quoted, and the mix of those two routes each rate implies."""
    lo, hi = min(NEAR_ANSWER["route_bps"].values()), max(NEAR_ANSWER["route_bps"].values())
    pool = json.loads((OUT / "bigquery_crosscheck.json").read_text())["pool_revenue"]["pool_bps_on_confidential"]
    rates = {"fit_buyback_multisig": cf["buyback multisig"]["confidential_bps"], "measured_pool_payout": pool}
    return {**NEAR_ANSWER, "rates_bps": rates, "all_within_quoted_routes": all(lo <= r <= hi for r in rates.values()),
            # if every confidential swap paid one of the two quoted rates, the share paying the higher one
            "implied_high_route_share": {k: (r - lo) / (hi - lo) for k, r in rates.items()}}


def revenue_gap() -> dict:
    snap = json.loads(sorted((RAW / "near_revenue").glob("*.json"))[-1].read_text())
    cb = snap["captureByMechanism"]
    fees = pd.DataFrame(snap["totalFeesSeries"]).assign(d=lambda x: pd.to_datetime(x["date_at"])).set_index("d")["fees_usd"]
    rev = pd.read_csv(OUT / "revenue_rebuilt_daily.csv", index_col=0, parse_dates=True)["rebuilt_total_usd"]
    end = min(fees.index.max(), rev.index.max() - pd.Timedelta(days=1))
    windows = {"d7": end - pd.Timedelta(days=6), "d30": end - pd.Timedelta(days=29), "ytd": pd.Timestamp(f"{end.year}-01-01"), "all_time": fees.index.min()}
    out = {"to": str(end.date())}
    for k, a in windows.items():
        f = float(fees.loc[a:end].sum())
        mech = {m: cb[f"pp_{m}_{k}"] * f for m in ("fe", "b2b", "qi")}
        total, wallets = sum(mech.values()), float(rev.loc[a:end].sum())
        out[k] = {"from": str(a.date()), "fees_usd": f, "front_end_usd": mech["fe"], "b2b_usd": mech["b2b"], "quote_improvement_usd": mech["qi"],
                  "reported_usd": total, "wallets_usd": wallets, "held_outside_wallets_usd": total - wallets,
                  # None, not a crash, when a window has no wallet inflow (a stale wallet snapshot during a live refresh)
                  "reported_over_wallets": total / wallets if wallets else None,
                  "without_quote_improvement_over_wallets": (total - mech["qi"]) / wallets if wallets else None,
                  "quote_improvement_share_of_reported": mech["qi"] / total if total else None}
    return out


def main() -> None:
    cf = confidential_fee()
    out = {"confidential_fee": cf, "withdrawal_lag": withdrawal_lag(), "near_answer": near_answer(cf), "revenue_gap": revenue_gap()}
    (OUT / "open_questions.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
