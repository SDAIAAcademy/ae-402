# Changes

## 2027.3.0 (2026-12-14)

- Replaced: day 3, session 4 "Who pays for which tokens" (cost attribution and showback, now taught in AE-312) with "Resilience across sites and zones": failure domains, availability in series and in parallel tested against a designed year of outages, recovery point and recovery time objectives per data store (NIST SP 800-34 Rev. 1), and the cheapest topology that meets an availability scenario among those the placement rule allows. Slides `failure-domains` to `check-resilience`; Lab 3.4 `D3_4_resilience.ipynb` replaces `D3_4_showback.ipynb`.
- Re-aimed: day 2, session 2 "Total cost over three years" is now "Three-year cost of ownership": seven cost lines with people and the cost to leave, sensitivity to staffing, and the gap between the usage-only break-even (AE-312's comparison, 250,000 requests a month at double the token price) and the full-cost crossover (810,000). Lab 2.2 and its reference are rebuilt; options totals are now SAR 6.79, 7.91 and 12.28 million, carried into Lab 2.4 and the decision-record slides.
- Prerequisites: AE-312 AI Cost Engineering and Model Routing added.
- Outcome LO4: resilience across sites replaces cost attribution; its evidence names the topology that meets an availability scenario inside the placement rule. The capstone's platform slice holds the resilience decision in place of the showback.
- Questions: `d3-reconcile` and `d3-alloc-key` removed; twenty items added across all sixteen sessions; `d2-sensitivity` updated to the new figures.
- Data and scripts: `labs/prepare_data.py` writes `data/resilience/` and `data/reference/resilience.json`, and `exit_sar` in `data/options/prices.json`.
- Sources: NIST SP 800-34 Rev. 1, Contingency Planning Guide for Federal Information Systems. The FinOps chargeback page and the OpenCost documentation, which served the removed showback session, are removed, and the tools slot "Cost modelling and allocation" becomes "Cost modelling".
- Review fixes: the day 2 closing slide announces the resilience session; the cost scenario Q3 of Lab 1.2 reads "the monthly cost report"; `prepare_data.py` no longer writes `data/reference/showback.json`; a distractor in the review of day 3 names a monthly cost report. `failure-domains` (day 3) is retitled to show the architect's scale and cites AE-403 for failure domains inside a cluster. Added `nines-as-minutes` (day 3, session 4): availability targets as minutes, and a path in series.
- Questions: `d3-rpo-meaning` and `d3-parallel-assumption` added (direct); the stem of `d1-hop-budget` states what the check call takes and costs.
- Case names: the case organisation is described as a national ministry of municipal services ("the ministry", in lower case), and its shared AI platform, the building-permits assistant and the inspection-report assistant are described in plain words instead of invented names. Real place names in the synthetic citizen reports are coded labels (District D-07, Road R-02). Files and names in the labs follow: `labs/labkit.py`, `labs/gateway.py`, `labs/tenancy.py`, `data/case/permits_assistant_flows.csv`, `data/case/permits_assistant_model.json`, `data/infra/platform_declared.json` and `data/infra/platform_deployed.json`, the ids `permits_assistant` and `inspections_assistant`, and environment variables that start with `LAB_`. The shorter place labels change the recorded token counts of the generative run in Lab 2.1 by a few tokens (SAR 156.32 a month instead of 156.36), and the sponsor page of the Lab 4.4 solution has 207 words instead of 205; no other figure changed. Each deck, lab and README now introduces the case organisation by its full description at first mention.

## 2027.2.0 (2026-11-24)

- Added: `strangler-facade` and `facade-week5` (day 2, session 3): moving from a legacy system to a new one capability by capability behind a routing facade, with rollback by route and retirement in steps, read from a week of graded samples.
- Added: `declared-deployed` and `revert-or-codify` (day 4, session 2): declaring the platform in reviewed code, reading drift between declared and deployed settings, and deciding whether to revert or codify a hand change.
- Merged: the yearly export test from `test-the-exit` into `requirements` (day 2); the slide `test-the-exit` is removed.
- Questions: `d2-facade-hold` and `d4-drift-codify` added to the practice bank.
- Data and scripts: `labs/_tools/enquiry_facade.py` writes `labs/data/migration/`; `labs/_tools/gateway_drift.py` writes `labs/data/infra/`.
- Sources: Strangler Fig (Martin Fowler); OpenTofu, Command: plan.
