# Enterprise Service Portfolio Planner

Independent, AI-assisted technical product management portfolio prototype by Jay Patel. It turns fictional service inventory and backlog inputs into an offline adoption dashboard, annual cost model, and governance-aware prioritization report.

**All populations, prices, survey results, approvals, and benefits are synthetic.** Platform names describe scenarios, not integrations or vendor endorsements. No university or healthcare organization supplied data. No live tenant connection, actual procurement decision, completed stakeholder interview, or production outcome is claimed.

## Run and inspect

Requires Python 3.10+; standard library only. No keys, cloud accounts, or package installation.

```sh
python planner.py
python -m unittest discover -s tests -v
```

Open `output/index.html` in a browser, or inspect `output/report.json`. A generated sample is committed for review. Change `data/services.csv` and `data/backlog.json`, then regenerate. Optional: `python planner.py --data-dir data --out-dir output`.

## What is implemented

- Six illustrative service scenarios: Microsoft 365 collaboration, Google Workspace, AI productivity, Voice/CCaaS, web platforms, and database services.
- Adoption, license utilization, annual modeled license/support costs, inactive license exposure, and survey sample sizes.
- RICE ranking with explicit security, privacy, procurement, and service-owner gates. Unresolved gates remain blocked regardless of score.
- Input validation, zero-denominator handling, deterministic tie ordering, escaped HTML, JSON export, and an offline report.
- Product requirements, service definitions, a two-year illustrative roadmap, business case, stakeholder plan, adoption plan, and lifecycle criteria in `docs/`.

## Decision limits

Active users mean distinct eligible users active in a fictional 30-day window; they are not comparable across platforms without a common event definition. Annual inactive exposure is a review signal, **not savings**: minimum commitments, bundled rights, retention needs, shared accounts, and renewal terms can prevent reclaiming any amount. Costs use illustrative USD inputs, not current vendor pricing. Support costs are assumed annual incremental costs. Survey averages require the response counts shown; no statistical significance is claimed.

RICE reach is affected users per illustrative quarter; impact is 0..3, confidence 0..1, effort is person-months. Scores compare assumptions, not guaranteed value. The report does not resolve dependencies or schedule delivery automatically. Approval values are fictional review statuses, not an implemented approval workflow or authorization system.

## Review path

1. Read [product brief](docs/PRODUCT.md) and [business case](docs/BUSINESS_CASE.md).
2. Inspect sample data, run the report, and explain why the high-scoring AI pilot requires review.
3. Review [roadmap and backlog acceptance criteria](docs/ROADMAP.md).
4. Walk through [governance and adoption](docs/GOVERNANCE_ADOPTION.md).
5. Change a license assumption and explain the difference between modeled exposure and recoverable value.

## Future work

Read-only tenant imports, persistent approval history, identity integration, historical trend storage, and accessibility audits are not implemented. This is a local decision-support prototype, not a production service or proof of professional platform administration.

License: MIT. See `LICENSE`.

