---
name: cash-flow-forecaster
description: Projects 30-90 days of daily cash flow per cash account by combining current balance, scheduled recurring inflows and outflows from recurring.json, and a 6-month rolling average of discretionary spend, then flags days where projected balance falls below a configurable safety floor. Use for forward planning, detecting upcoming overdrafts, sizing pre-funding for sinking funds, or when user mentions cash flow projection, runway, balance forecast, or upcoming bills coverage.
---

# Cash Flow Forecaster

## Table of Contents
- [Overview](#overview)
- [Input contract](#input-contract)
- [Workflow](#workflow)
- [Discretionary modeling](#discretionary-modeling)
- [Output contract](#output-contract)
- [Guardrails](#guardrails)

## Overview

A monthly average tells you nothing about whether your rent will clear on the third when your paycheck lands on the fifth. This skill projects daily ending balance for each cash account over the forecast horizon by combining:

- Today's actual balance.
- Every scheduled recurring inflow and outflow with a `next_expected_date` in the window.
- An estimated discretionary tail derived from the last 6 months of non-recurring spend.

It surfaces the days where projected balance dips below a configurable safety floor, and the trough day for each account.

## Input contract

The caller provides:

- `accounts` — array of cash accounts: `{id, type, current_balance_cents, balance_as_of, safety_floor_cents}`.
- `recurring` — `recurring.json` filtered to `status: active`.
- `transactions` — categorized transactions plus explicit account coverage for the historical window (up to 180 days); recurring entries must identify the contributing transaction IDs.
- `today` — ISO date of the common closed-day forecast anchor. Each opening balance must be reconciled through that day; a stale/intraday balance without covered roll-forward is not a current closed-day balance.
- `horizon_days` — default 60.
- `category_overrides` (optional) — `{id, date, account_id, amount_cents, reason, replaces_occurrence?}` with an exact date, cash account and signed integer cents. Positive means inflow; negative means outflow. A month-only calendar estimate is not a scheduled transaction.

## Workflow

```
Forecast Progress:
- [ ] Step 1: Initialize daily ledger per account with current balance
- [ ] Step 2: Project recurring flows in the horizon window
- [ ] Step 3: Compute discretionary tail (rolling 6-month average)
- [ ] Step 4: Spread discretionary across days
- [ ] Step 5: Apply category_overrides
- [ ] Step 6: Compute daily ending balance
- [ ] Step 7: Flag below-floor days; identify trough
- [ ] Step 8: Report supported uncertainty scenarios or an explicit unavailable range
```

### Step 1 — Initialize

Require a positive integer horizon. Record the reconciled closing balance at `today` as the anchor, without applying today's already-booked flows again. Project exactly `horizon_days` future days from `today + 1` through `today + horizon_days`, inclusive. If `balance_as_of` is earlier, roll it forward only with complete observed transaction coverage; otherwise return that account unassessed with the missing dates. Never relabel an old snapshot as today's balance.

### Step 2 — Project recurring

For active recurring entries belonging to the cash account, walk their stored calendar recurrence from `next_expected_date` through the horizon, keeping only dates after the anchor. Add signed `amount_cents_typical` once per occurrence: negative bills lower cash, positive paychecks raise it. Give each occurrence a stable `(recurring_id, date)` identity. Credit-card purchases do not directly reduce checking; project the supported checking payment instead, without counting both.

Apply weekend/holiday shifts only from a supplied employer/bank or bill rule. Earlier versus later processing is not universal; if unknown, retain the stated date with a timing uncertainty or return alternate scenarios. Do not assert a next-weekday rule by default.

### Step 3 — Compute discretionary tail

For each account, compute:

```
discretionary_total_180d = Σ amount_cents over last 180 days
                            where category NOT IN
                            { financial.transfers_internal, savings_investment.*,
                              income.* }
                            and tx_id not in any recurring cluster
```

Use the number of **fully covered calendar days**, up to 180, as the denominator; include covered zero-spend days. Do not divide a partial import by 180. For expense categories, purchases are negative and refunds positive; report the net signed amount and any net-refund anomaly rather than forcing a negative sign. Missing recurring transaction linkage or coverage makes this component unassessed, not zero.

### Step 4 — Spread discretionary

Add the signed daily average as a discretionary flow on each future day. For example, −180000 cents across 180 covered days gives −1000 cents/day; starting at 10000 cents yields 9000 after one otherwise empty day. Subtracting that negative value would incorrectly increase cash. Store integer cents: distribute rounding residuals deterministically so daily discretionary allocations sum to the rounded horizon total.

A better approach when day-of-week patterns matter: compute per-DOW averages (Mondays differ from Fridays) and apply by day-of-week. Default to the simple approach unless `transactions` has at least 90 days of data and the per-DOW variance is materially different.

### Step 5 — Apply overrides

Validate each override's ID, date, account and signed amount before adding it. Reject/return unassessed entries missing an exact date/account. Skip duplicate IDs. A calendar item referencing an already projected recurring occurrence is informational, not a second flow; an explicit `replaces_occurrence` substitutes for that occurrence exactly once. A genuinely incremental payment uses a distinct ID. Name any baseline discretionary spend being replaced so it is not counted twice.

### Step 6 — Roll forward

```
balance[t] = balance[t-1] + Σ flows on day t
```

Track running balance per account.

### Step 7 — Flag below-floor

For each account, find days where `balance[t] < safety_floor_cents`. Identify:
- `trough_balance_cents` — minimum balance over horizon.
- `trough_date` — when it occurs.
- `first_breach_date` — first day below floor.
- `breach_days` — count of days below floor.

### Step 8 — Uncertainty range

If supported daily residual data and an explicit independence model are available, `balance ± 1.5 × daily_residual_stddev × √elapsed_days` may be reported as a **heuristic sensitivity band**, without a confidence/coverage claim. Monthly spend variability cannot be substituted for daily residual standard deviation. Serial dependence or timing uncertainty needs its own stated model/scenarios. If no supported range is available, return `trough_band_cents: null` and the limitation; do not manufacture endpoints or label the heuristic calibrated.

## Discretionary modeling

Default: simple daily average over 180 days, all spend not in recurring or transfers/investments/income.

Refinements (apply only when supported by data):

- **Day-of-week.** Saturdays and Sundays are typically heavier — apply per-DOW factors.
- **Month start vs end.** Discretionary tends to spike around paydays. If recurring inflows land on the 1st and 15th, consider a small post-payday boost.
- **Seasonal.** Holiday spending in November–December is real. If forecast horizon crosses these months, apply only a data-supported adjustment or an explicitly user-selected sensitivity scenario; do not invent a default uplift.

Document any refinement in the output's `methodology` field so the user can see exactly what was assumed.

## Output contract

A complete synthetic two-day forecast (the usual horizon may be longer):

```json
{
  "horizon": {
    "start": "2026-04-26",
    "end": "2026-04-27",
    "days": 2
  },
  "accounts": [
    {
      "account_id": "acc_chk_001",
      "starting_balance_cents": 10000,
      "ending_balance_cents": 6401,
      "trough_balance_cents": 6401,
      "trough_date": "2026-04-27",
      "trough_band_cents": null,
      "first_breach_date": "2026-04-27",
      "breach_days": 1,
      "safety_floor_cents": 8000
    }
  ],
  "daily": [
    {
      "date": "2026-04-26",
      "balances": {
        "acc_chk_001": 9000
      },
      "flows": [
        {
          "account_id": "acc_chk_001",
          "amount_cents": -1000,
          "label": "Discretionary estimate",
          "type": "discretionary"
        }
      ]
    },
    {
      "date": "2026-04-27",
      "balances": {
        "acc_chk_001": 6401
      },
      "flows": [
        {
          "account_id": "acc_chk_001",
          "amount_cents": -1000,
          "label": "Discretionary estimate",
          "type": "discretionary"
        },
        {
          "account_id": "acc_chk_001",
          "amount_cents": -1599,
          "label": "Recurring bill",
          "type": "recurring"
        }
      ]
    }
  ],
  "alerts": [
    {
      "type": "projected_below_floor",
      "account_id": "acc_chk_001",
      "first_breach_date": "2026-04-27",
      "trough_balance_cents": 6401
    }
  ],
  "methodology": "Synthetic two-day example with a reconciled April 25 closing balance; -180000 cents over 180 covered days gives -1000 cents/day. No supported uncertainty model; range unavailable."
}
```

When a breach is detected:

```json
{
  "alerts": [
    {
      "severity": "high",
      "type": "projected_below_floor",
      "account_id": "acc_chk_001",
      "first_breach_date": "2026-05-15",
      "trough_balance_cents": -42000,
      "trough_date": "2026-05-30",
      "drivers": [
        { "date": "2026-05-15", "amount_cents": -350000, "label": "Property tax (annual)" }
      ],
      "suggested_actions": [
        "Compute the transfer needed to reach the configured safety floor from the signed trough; check the source account can fund it",
        "Evaluate a dated, quantified discretionary reduction and rerun the forecast"
      ]
    }
  ]
}
```

## Guardrails

- **Never forecast for non-cash accounts.** Brokerage/401k/HSA balances are not cash flows; they're holdings. Skip them.
- **Mortgage prepayments are explicit, not implicit.** A user's standard mortgage payment is recurring; an extra principal payment is a `category_override`. Do not project extra principal.
- **Discretionary average is a tail, not a forecast.** The band exists to remind the user this is an estimate; use a supported adverse scenario for planning; a heuristic or missing range is not a guaranteed lower bound.
- **Don't double-count.** Recurring entries are excluded from the discretionary calculation by definition (a transaction tied to a recurring cluster is not in the discretionary set).
- **Refresh frequently.** A 60-day forecast becomes stale in days as new transactions land. The agent layer should re-run after every drop.
