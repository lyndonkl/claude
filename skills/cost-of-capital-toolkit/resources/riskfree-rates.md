# Currency and negative riskfree rates

Use this reference when the local government bond yield includes default risk, a
trustworthy local yield is unavailable, or the riskfree rate is negative.

## Remove sovereign default risk

Match the rate's currency to the cash flows. If the government is not default-free,
subtract its sovereign default spread from the local-currency government bond yield.
Estimate the spread from a same-maturity hard-currency bond comparison, sovereign CDS,
or a table keyed to the government's local-currency rating. Record the chosen method,
source, and date, and use it consistently throughout the valuation.

## When a local yield is unavailable

Convert a riskfree rate from a base currency using long-term expected inflation in
both currencies:

```text
target rate = (1 + base rate) × (1 + target inflation) / (1 + base inflation) − 1
```

The existing `convert-rate` subcommand in `costofcapital.py` implements this formula.
Pass the base rate as `rate`, with `inflation_target_currency` and
`inflation_base_currency`; all three inputs are decimals. Keep the cash-flow inflation
assumptions consistent with the rates used in the conversion. If using a government
yield as the base, remove its default spread first.

## Low or negative rates

The source methodology uses the current riskfree rate, including a negative rate,
instead of flooring it at zero or substituting a historical average. Keep inflation,
growth, and equity-risk-premium assumptions consistent with that rate. Raising only
the riskfree rate changes the discount rate without the corresponding cash-flow
changes. If modeling a normalized economy, state that scenario and adjust the related
assumptions together.

## Source provenance

Condensed from the repository's `currency-riskfree-rate` and
`riskfree-rate-normalization` concept notes, based on Aswath Damodaran's valuation
lecture notes, Spring 2021, pp. 31–37 and 39–44, and corporate finance lecture slides,
Spring 2020, pp. 104–107. This reference bundles the relevant guidance for skill-only
installations; reading the repository's knowledge archive is not required.
