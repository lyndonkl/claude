#!/usr/bin/env python3
"""
validate.py — the consistency gate for a valuation.

Most bad valuations are not wrong in any single number. They are internally inconsistent:
cash flows in one currency discounted at a rate built in another, growth that nobody pays
for, a terminal growth rate above the economy's, or a method the company's own type rules
out. Each piece looks defensible alone, so only a cross-artifact check catches it.

This script is that check. It reads the artifacts a valuation produces and reports
violations. Run it before accepting a valuation, fix what it flags, and run it again.

Exit code 0 when nothing is at ERROR severity, 1 otherwise, so it can gate a pipeline.

Pure standard library. No third-party packages, ever — this must run anywhere.

USAGE
  validate.py --classification C.json --capital K.json --forecast F.json \
              --dcf D.json [--mandate M.json] [--relative R.json] [--json]

Any subset of files may be given; checks whose flags or required fields are absent
are skipped and reported as such, so this is useful part-way through an analysis.
An explicitly supplied unreadable or invalid artifact fails the run.
"""

import argparse
import json
import math
import sys

ERROR, WARN, INFO = "ERROR", "WARN", "INFO"

# A terminal value much above this share of total value means the answer rests almost
# entirely on assumptions past the forecast horizon rather than on anything forecast.
TERMINAL_VALUE_SHARE_WARN = 0.90
# Betas outside this band are possible but rare enough to be worth a second look.
BETA_LOW, BETA_HIGH = 0.3, 3.0
# Tolerance for arithmetic that should tie out exactly but passes through JSON rounding.
ARITHMETIC_TOLERANCE = 1e-6
# Growth implied by reinvestment rarely matches the forecast to the decimal; flag only
# gaps wide enough to signal that growth is not being paid for.
GROWTH_RECONCILIATION_TOLERANCE = 0.02


class ArtifactInputError(ValueError):
    """An explicitly supplied artifact cannot be checked."""


def _reject_nonfinite(value):
    raise ValueError("non-finite JSON number: %s" % value)


def _finite_float(value):
    number = float(value)
    if not math.isfinite(number):
        _reject_nonfinite(value)
    return number


def load(path):
    if path is None:
        return None  # Omitted flags are intentional partial-analysis inputs.
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f, parse_constant=_reject_nonfinite,
                             parse_float=_finite_float)
    except (OSError, UnicodeError, ValueError) as error:
        raise ArtifactInputError(str(error)) from error
    if not isinstance(data, dict):
        raise ArtifactInputError("artifact must be a JSON object")
    return data


class Report:
    def __init__(self):
        self.findings = []
        self.skipped = []

    def add(self, severity, check, message, detail=None):
        self.findings.append({"severity": severity, "check": check,
                              "message": message, "detail": detail})

    def skip(self, check, why):
        self.skipped.append({"check": check, "reason": why})

    @property
    def errors(self):
        return [f for f in self.findings if f["severity"] == ERROR]


def _get(d, *path, default=None):
    """Fetch a nested key, tolerating missing intermediate levels."""
    node = d
    for key in path:
        if not isinstance(node, dict) or key not in node:
            return default
        node = node[key]
    return node


def check_consumed_shapes(rep, artifacts):
    """Check fields consumed below, not a full financial-artifact schema.

    Missing/nullable measurements stay available to per-check SKIP handling. Supplied
    values of the wrong type must not become skipped fields or crash arithmetic.
    """
    def bad(name, path, expected):
        rep.add(ERROR, "artifact_shape", "%s.%s must be %s." % (name, path, expected),
                {"artifact": name, "field": path})

    def number(name, obj, key, prefix="", nullable=True):
        if key not in obj or (obj[key] is None and nullable):
            return
        value = obj[key]
        try:
            valid = (not isinstance(value, bool) and isinstance(value, (int, float))
                     and math.isfinite(value))
        except OverflowError:
            valid = False
        if not valid:
            bad(name, prefix + key, "a finite JSON number (not a boolean)")

    def block(name, obj, key, prefix=""):
        value = obj.get(key)
        if value is not None and not isinstance(value, dict):
            bad(name, prefix + key, "an object")
            return {}
        return value or {}

    for name, obj in artifacts.items():
        if obj is None:
            continue
        currency = obj.get("currency")
        if currency is not None and (not isinstance(currency, str) or not currency.strip()):
            bad(name, "currency", "a nonempty string")
    capital = artifacts.get("capital") or {}
    for key in ("riskfree_rate", "levered_beta"):
        number("capital", capital, key)
    beta = block("capital", capital, "beta")
    number("capital", beta, "levered", "beta.")
    ke = capital.get("cost_of_equity")
    if isinstance(ke, dict):
        number("capital", ke, "riskfree_rate", "cost_of_equity.")
    else:
        number("capital", capital, "cost_of_equity")
    weights = block("capital", capital, "weights")
    for key in weights:
        number("capital", weights, key, "weights.", nullable=False)
    dcf = artifacts.get("dcf") or {}
    for key in ("value_per_share", "terminal_value_share_of_total"):
        number("dcf", dcf, key)
    terminal = block("dcf", dcf, "terminal")
    for key in ("growth_rate", "return_on_capital", "reinvestment_rate", "cost_of_capital"):
        number("dcf", terminal, key, "terminal.")
    bridge = block("dcf", dcf, "bridge")
    for key in ("value_of_operating_assets", "equity_value", "less_debt",
                "less_minority_interests", "plus_cash", "plus_non_operating_assets",
                "shares_outstanding", "equity_in_common_stock"):
        number("dcf", bridge, key, "bridge.", nullable=False)
    rows = dcf.get("forecast")
    if rows is not None and not isinstance(rows, list):
        bad("dcf", "forecast", "an array of objects")
    elif isinstance(rows, list):
        for index, row in enumerate(rows):
            prefix = "forecast[%d]." % index
            if not isinstance(row, dict):
                bad("dcf", "forecast[%d]" % index, "an object")
                continue
            for key in ("ebit_after_tax", "reinvestment", "invested_capital",
                        "revenue_growth", "tax_rate"):
                number("dcf", row, key, prefix)


# ------------------------------------------------------------------------------ checks

def check_currency(rep, mandate, capital, forecast, dcf):
    """Cash flows and the rate that discounts them must be in the same currency."""
    currencies = {}
    if mandate and mandate.get("currency"):
        currencies["mandate"] = mandate["currency"]
    if capital and capital.get("currency"):
        currencies["cost_of_capital"] = capital["currency"]
    if forecast and forecast.get("currency"):
        currencies["forecast"] = forecast["currency"]
    if dcf and dcf.get("currency"):
        currencies["dcf"] = dcf["currency"]

    if len(currencies) < 2:
        rep.skip("currency", "fewer than two artifacts declare a currency")
        return
    distinct = set(currencies.values())
    if len(distinct) > 1:
        rep.add(ERROR, "currency",
                "Artifacts disagree on currency, so cash flows are being discounted at a "
                "rate built for a different currency.", currencies)
    else:
        rep.add(INFO, "currency", "All artifacts agree on %s." % distinct.pop(), currencies)


def check_terminal_growth(rep, capital, dcf):
    """No company outgrows its economy forever, and the riskfree rate is that ceiling."""
    g = _get(dcf, "terminal", "growth_rate")
    if g is None:
        rep.skip("terminal_growth", "no terminal growth rate in the DCF result")
        return
    rf = _get(capital, "riskfree_rate")
    if rf is None:
        rf = _get(capital, "cost_of_equity", "riskfree_rate")
    if rf is None:
        rep.skip("terminal_growth", "no riskfree rate in the cost of capital artifact")
    elif g > rf + ARITHMETIC_TOLERANCE:
        rep.add(ERROR, "terminal_growth",
                "Terminal growth of %.2f%% exceeds the riskfree rate of %.2f%%. In a "
                "consistent valuation the riskfree rate is the ceiling on perpetual "
                "nominal growth, because it already embeds expected inflation and real "
                "growth for the economy." % (g * 100, rf * 100),
                {"terminal_growth": g, "riskfree_rate": rf})
    else:
        rep.add(INFO, "terminal_growth",
                "Terminal growth %.2f%% is within the riskfree ceiling %.2f%%."
                % (g * 100, rf * 100))

    wacc_t = _get(dcf, "terminal", "cost_of_capital")
    if wacc_t is not None and g is not None and wacc_t <= g:
        rep.add(ERROR, "terminal_discount_rate",
                "Terminal cost of capital (%.2f%%) is not above terminal growth (%.2f%%), "
                "so the terminal value is not a finite number."
                % (wacc_t * 100, g * 100))


def check_terminal_reinvestment(rep, dcf):
    """Growth has to be bought: the reinvestment rate must equal growth over return."""
    g = _get(dcf, "terminal", "growth_rate")
    roc = _get(dcf, "terminal", "return_on_capital")
    rate = _get(dcf, "terminal", "reinvestment_rate")
    if g is None or roc is None or rate is None:
        rep.skip("terminal_reinvestment", "terminal growth, return, or reinvestment missing")
        return
    if g > 0 and roc <= 0:
        rep.add(ERROR, "terminal_reinvestment",
                "Positive terminal growth requires a positive return on capital.",
                {"terminal_growth": g, "terminal_roc": roc})
        return
    # Match dcf.py: nonpositive terminal growth uses a no-disinvestment floor.
    expected = g / roc if g > 0 else 0.0
    if abs(rate - expected) > ARITHMETIC_TOLERANCE:
        rep.add(ERROR, "terminal_reinvestment",
                "Terminal reinvestment rate is %.4f but growth of %.2f%% at a %.2f%% "
                "return on capital requires %.4f under the engine's terminal convention." % (rate, g * 100, roc * 100, expected),
                {"stated": rate, "required": expected})
    elif rate > 1:
        rep.add(ERROR, "terminal_reinvestment",
                "Terminal reinvestment rate above 100%% means the firm must raise capital "
                "forever to stand still.")
    else:
        rep.add(INFO, "terminal_reinvestment",
                "Terminal reinvestment of %.1f%% of income is consistent with %.2f%% "
                "growth at a %.2f%% return." % (rate * 100, g * 100, roc * 100))


def check_excess_returns(rep, dcf):
    """A return above the cost of capital in perpetuity is a claim about competition."""
    roc = _get(dcf, "terminal", "return_on_capital")
    wacc = _get(dcf, "terminal", "cost_of_capital")
    if roc is None or wacc is None:
        rep.skip("terminal_excess_return", "terminal return or cost of capital missing")
        return
    spread = roc - wacc
    if spread > 0.02:
        rep.add(WARN, "terminal_excess_return",
                "The terminal period assumes a return on capital %.2f percentage points "
                "above the cost of capital, forever. That is a claim that competitors "
                "never arrive; it needs a named barrier to entry to be credible."
                % (spread * 100), {"terminal_roc": roc, "terminal_wacc": wacc})
    elif spread < -0.02:
        rep.add(WARN, "terminal_excess_return",
                "The terminal period destroys value (%.2f points below the cost of "
                "capital). If that is intended, growth should be zero or negative."
                % (-spread * 100))
    else:
        rep.add(INFO, "terminal_excess_return",
                "Terminal return sits near the cost of capital, the competitive default.")


def check_terminal_share(rep, dcf):
    share = _get(dcf, "terminal_value_share_of_total")
    if share is None:
        rep.skip("terminal_value_share", "terminal value share not reported")
        return
    if share > TERMINAL_VALUE_SHARE_WARN:
        rep.add(WARN, "terminal_value_share",
                "%.0f%% of the value sits in the terminal value, so the answer is driven "
                "almost entirely by assumptions beyond the forecast horizon. Consider a "
                "longer explicit forecast." % (share * 100), {"share": share})
    else:
        rep.add(INFO, "terminal_value_share",
                "Terminal value is %.0f%% of total value." % (share * 100))


def check_weights(rep, capital):
    w = _get(capital, "weights")
    if not isinstance(w, dict):
        rep.skip("capital_weights", "no weights block in the cost of capital artifact")
        return
    if any(not 0 <= value <= 1 for value in w.values()):
        rep.add(ERROR, "capital_weights", "Every capital weight must be in [0, 1].", w)
        return
    total = sum(w.values())
    if abs(total - 1.0) > 1e-4:
        rep.add(ERROR, "capital_weights",
                "Capital weights sum to %.4f rather than 1." % total, w)
    else:
        rep.add(INFO, "capital_weights", "Capital weights sum to 1.")


def check_beta(rep, capital):
    beta = _get(capital, "levered_beta")
    if beta is None:
        beta = _get(capital, "beta", "levered")
    if beta is None:
        rep.skip("beta_range", "no levered beta in the cost of capital artifact")
        return
    if beta <= 0:
        rep.add(ERROR, "beta_range",
                "A levered beta of %.2f is not usable; equity risk cannot be zero or "
                "negative for an operating company." % beta)
    elif not BETA_LOW <= beta <= BETA_HIGH:
        rep.add(WARN, "beta_range",
                "Levered beta of %.2f sits outside the usual %.1f-%.1f band. That can be "
                "right for a very safe or very leveraged firm, but check the comparables "
                "and the debt-to-equity ratio used to relever."
                % (beta, BETA_LOW, BETA_HIGH))
    else:
        rep.add(INFO, "beta_range", "Levered beta of %.2f is in the usual range." % beta)


def check_growth_reconciliation(rep, dcf):
    """Forecast growth should roughly equal reinvestment rate times return on capital."""
    rows = _get(dcf, "forecast")
    if not isinstance(rows, list) or not rows:
        rep.skip("growth_reconciliation", "no forecast rows in the DCF result")
        return
    worst = None
    for r in rows:
        after_tax = r.get("ebit_after_tax")
        reinvestment = r.get("reinvestment")
        capital = r.get("invested_capital")
        growth = r.get("revenue_growth")
        if not all(isinstance(x, (int, float)) for x in (after_tax, reinvestment, capital, growth)):
            continue
        if after_tax <= 0 or not capital:
            continue
        implied = (reinvestment / after_tax) * (after_tax / capital)
        gap = abs(implied - growth)
        if worst is None or gap > worst[1]:
            worst = (r.get("year"), gap, implied, growth)
    if worst is None:
        rep.skip("growth_reconciliation", "no profitable forecast years to reconcile")
        return
    year, gap, implied, growth = worst
    if gap > GROWTH_RECONCILIATION_TOLERANCE:
        rep.add(WARN, "growth_reconciliation",
                "In year %s the forecast grows revenue %.1f%% while the reinvestment and "
                "return assumed there support about %.1f%%. A persistent gap means growth "
                "is arriving without capital behind it, or capital is being spent without "
                "growth to show for it." % (year, growth * 100, implied * 100),
                {"year": year, "forecast_growth": growth, "implied_growth": implied})
    else:
        rep.add(INFO, "growth_reconciliation",
                "Forecast growth and reinvestment reconcile within %.0f basis points."
                % (gap * 10000))


def check_bridge(rep, dcf):
    """The walk from operating assets to equity must add up."""
    b = _get(dcf, "bridge")
    if not isinstance(b, dict):
        rep.skip("equity_bridge", "no bridge block in the DCF result")
        return
    ops = b.get("value_of_operating_assets")
    equity = b.get("equity_value")
    if ops is None or equity is None:
        rep.skip("equity_bridge", "bridge is missing operating asset or equity value")
        return
    # `less_*` fields are stored as positive magnitudes, so subtract them.
    expected = (ops - abs(b.get("less_debt", 0)) - abs(b.get("less_minority_interests", 0))
                + b.get("plus_cash", 0) + b.get("plus_non_operating_assets", 0))
    if abs(expected - equity) > ARITHMETIC_TOLERANCE * max(1.0, abs(equity)):
        rep.add(ERROR, "equity_bridge",
                "The equity bridge does not add up: %.2f expected from the line items "
                "against %.2f reported." % (expected, equity), b)
    else:
        rep.add(INFO, "equity_bridge", "The equity bridge adds up.")



def check_value_per_share(rep, dcf):
    """Share-count sanity is independent of whether the operating bridge is complete."""
    b = _get(dcf, "bridge")
    if not isinstance(b, dict):
        rep.skip("value_per_share", "no bridge block with share count and common equity")
        return
    shares = b.get("shares_outstanding")
    vps = _get(dcf, "value_per_share")
    common = b.get("equity_in_common_stock", b.get("equity_value"))
    if shares is not None and shares <= 0:
        rep.add(ERROR, "value_per_share", "Shares outstanding must be positive.")
        return
    if shares is None or vps is None or common is None:
        rep.skip("value_per_share", "share count, common equity or value per share missing")
        return
    if abs(common / shares - vps) > ARITHMETIC_TOLERANCE * max(1.0, abs(vps)):
        rep.add(ERROR, "value_per_share",
                "Value per share does not equal equity in common stock divided by "
                "shares outstanding.")
    else:
        rep.add(INFO, "value_per_share", "Value per share ties to the share count.")


def check_constraints(rep, classification, dcf, relative):
    """Check only rules whose downstream artifacts are available at this stage."""
    if classification is None:
        rep.skip("constraints", "no classification artifact")
        return
    constraints = classification.get("constraints")
    if not isinstance(constraints, list):
        rep.add(ERROR, "constraints", "Classification constraints must be a list.")
        return
    names = set()
    for item in constraints:
        rule = item.get("rule") if isinstance(item, dict) else item
        if not isinstance(rule, str) or not rule.strip():
            rep.add(ERROR, "constraints", "Each constraint needs a nonempty rule name.")
            return
        names.add(rule)
    if not names:
        rep.add(INFO, "constraints", "No hard constraints were recorded.")
        return

    supported = {"no-fcff-valuation", "require-failure-probability",
                 "no-earnings-multiple"}
    checked, pending = [], []
    for rule in sorted(names & supported):
        artifact = relative if rule == "no-earnings-multiple" else dcf
        artifact_name = "relative valuation" if rule == "no-earnings-multiple" else "DCF"
        if artifact is None:
            pending.append(rule)
            rep.skip("constraints:" + rule,
                     "no %s artifact; check this rule when that stage is produced" % artifact_name)
            continue
        if rule == "no-fcff-valuation":
            method = _get(dcf, "method") or _get(dcf, "model")
            if not isinstance(method, str) or not method.strip():
                pending.append(rule)
                rep.skip("constraints:" + rule, "DCF method/model is missing")
                continue
            if "fcff" in method.lower():
                rep.add(ERROR, "constraints",
                        "Classification forbids an FCFF valuation for this company, but "
                        "the DCF used one. Value equity directly with dividends or an "
                        "excess return model for a financial service firm.")
        elif rule == "require-failure-probability":
            probability = _get(dcf, "failure", "probability")
            if (isinstance(probability, bool)
                    or not isinstance(probability, (int, float))
                    or not 0 < probability <= 1):
                rep.add(ERROR, "constraints",
                        "Classification requires an explicit failure probability in "
                        "(0, 1], but the supplied DCF has no valid probability. A "
                        "going-concern DCF alone prices only the survival branch.")
        else:
            multiples = relative.get("multiples")
            if not isinstance(multiples, list) or any(
                    not isinstance(item, dict)
                    or not isinstance(item.get("multiple"), str)
                    or not item["multiple"].strip() for item in multiples):
                pending.append(rule)
                rep.skip("constraints:" + rule,
                         "relative valuation needs a multiples list with named multiples")
                continue
            banned = [item["multiple"] for item in multiples if any(
                tag in item["multiple"].upper() for tag in ("PE", "P/E", "EV/EBIT"))]
            if banned:
                rep.add(ERROR, "constraints",
                        "Earnings multiples (%s) were used although classification "
                        "forbids them." % ", ".join(banned))
        checked.append(rule)

    manual = sorted(names - supported)
    for rule in manual:
        rep.skip("constraints:" + rule, "not implemented; requires critic review")
    rep.add(INFO, "constraints",
            "Recorded %d constraint(s): evaluated %d, pending inputs %d, manual review %d."
            % (len(names), len(checked), len(pending), len(manual)),
            {"evaluated": checked, "pending": pending, "manual": manual})


def check_tax_rates(rep, dcf):
    rows = _get(dcf, "forecast") or []
    if not rows:
        rep.skip("tax_rate", "no forecast rows to check")
        return
    missing = [r.get("year", index + 1) for index, r in enumerate(rows)
               if r.get("tax_rate") is None]
    bad = [r.get("year", index + 1) for index, r in enumerate(rows)
           if r.get("tax_rate") is not None and not 0 <= r["tax_rate"] <= 1]
    if missing:
        rep.skip("tax_rate", "tax rate missing in forecast row(s) %s" % missing)
    if bad:
        rep.add(ERROR, "tax_rate", "Tax rate outside 0-100%% in year(s) %s." % bad)
    elif not missing:
        rep.add(INFO, "tax_rate", "All forecast tax rates are between 0 and 100%.")


def run(paths):
    rep = Report()
    artifacts = {}
    for name in ("mandate", "classification", "capital", "forecast", "dcf", "relative"):
        path = paths.get(name)
        try:
            artifacts[name] = load(path)
        except ArtifactInputError as error:
            rep.add(ERROR, "artifact_input",
                    "Cannot validate %s artifact: %s" % (name, error),
                    {"artifact": name, "path": str(path)})
    # A broken supplied input must never be silently reinterpreted as an omitted
    # artifact. Keep JSON diagnostics usable, without running checks on a partial set.
    if rep.errors:
        return rep
    mandate, classification, capital, forecast, dcf, relative = (
        artifacts[name] for name in
        ("mandate", "classification", "capital", "forecast", "dcf", "relative"))

    check_consumed_shapes(rep, artifacts)
    if rep.errors:
        return rep

    check_currency(rep, mandate, capital, forecast, dcf)
    check_terminal_growth(rep, capital, dcf)
    check_terminal_reinvestment(rep, dcf)
    check_excess_returns(rep, dcf)
    check_terminal_share(rep, dcf)
    check_weights(rep, capital)
    check_beta(rep, capital)
    check_growth_reconciliation(rep, dcf)
    check_bridge(rep, dcf)
    check_value_per_share(rep, dcf)
    check_tax_rates(rep, dcf)
    check_constraints(rep, classification, dcf, relative)
    return rep


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    for name in ("mandate", "classification", "capital", "forecast", "dcf", "relative"):
        ap.add_argument("--" + name, help="path to the %s artifact" % name)
    ap.add_argument("--json", action="store_true", help="emit JSON instead of text")
    ap.add_argument("--quiet", action="store_true", help="show only warnings and errors")
    args = ap.parse_args()

    paths = {n: getattr(args, n) for n in
             ("mandate", "classification", "capital", "forecast", "dcf", "relative")}
    if all(path is None for path in paths.values()):
        raise SystemExit("Nothing to validate. Pass at least one artifact path; "
                         "run with --help to see the options.")
    rep = run(paths)

    if args.json:
        print(json.dumps({"findings": rep.findings, "skipped": rep.skipped,
                          "error_count": len(rep.errors),
                          "passed": not rep.errors}, indent=2))
    else:
        order = {ERROR: 0, WARN: 1, INFO: 2}
        for f in sorted(rep.findings, key=lambda x: order[x["severity"]]):
            if args.quiet and f["severity"] == INFO:
                continue
            print("[%-5s] %-24s %s" % (f["severity"], f["check"], f["message"]))
        for s in rep.skipped:
            if not args.quiet:
                print("[SKIP ] %-24s %s" % (s["check"], s["reason"]))
        print("\n%d error(s), %d warning(s)."
              % (len(rep.errors),
                 len([f for f in rep.findings if f["severity"] == WARN])))
    return 1 if rep.errors else 0


if __name__ == "__main__":
    sys.exit(main())
