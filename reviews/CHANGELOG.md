# Changes

## 2027.6.2 (2026-12-24)

No outcome, slide id, lab, data or question changed.

- The follow-up task is due within four weeks (it said "within a month"). The notes no longer ask you to confirm it.

## 2027.6.1 (2026-12-24)

No slide, lab, data, outcome or question changed.

- The audience line now opens with "Practitioners", the word the Academy uses for people who do, or are training to do, the hands-on work of a field. It said "Specialists". Who the course is for has not changed.

## 2027.6.0 (2026-12-22)

One change: how long a provider keeps the inspection photos. No tag, verdict, price or slide changed.

- The Kingdom-hosted vision model keeps no photos, as the list of model candidates says; the 30 days belong to the external backup model. The design in `inspections.json` now gives both periods, and observation R12 of Lab 4.3 names both. Both are within the platform's limit of 30 days, so R12 stays a non-risk.

## 2027.5.0 (2026-12-20)

The course promises only what it has. No slide id, checkpoint key, outcome, lab result or data file changed.

- The supervised entry and exit checks are no longer promised, because the course has no paper for them. Their 20% goes to the other two parts in proportion: the capstone rubric is now 75% of the result and the panel defence 25%. The points inside the rubric stay.
- Passing is 70% overall and at least 60% on the capstone rubric.
- AI stays off for the first sort of Lab 1.1 and the first scenario draft of Lab 1.2. The text of Lab 1.1 and the notes of its slide no longer mention the check.
- The pre-work stays. Its time is now given as less than an hour, which fits what it asks for; it said about two hours.

## 2027.4.1 (2026-12-20)

Corrections after a check of every figure and claim against the labs and the official documents. No answer key, outcome, lab result or data file changed.

- Cost of one request: SAR 0.025 is at the pilot's token prices (SAR 6 and 18 per million), not at the prices Day 2 uses (SAR 8 and 24). `budget-result` (day 1), `review-day1` (day 2) and Lab 1.4 now say so; the notes give the figure at Day 2's prices, SAR 0.034. Q3 passes either way.
- O3 costs the least to build, run and staff taken together; O1 is the cheapest to build and the cheapest over three years. Corrected in the text of Labs 2.2 and 2.3, `check-tco` (day 2) and question `d2-unanswered-cost`.
- `said-once` (day 1) lists only the two designs the officer's remark on applicant files rules out; the external dashboard falls to the remark on logs (S13). The notes of `three-violations` follow.
- Lab 1.3, checkpoint answer 3: F14 would become allowed too. Lab 2.1: the generative router costs less than SAR 200 a month. Lab 3.4: the formulas promised T3 ten seconds of downtime, not half a minute.
- Day 3: the review date in `catalogue-entry` is the one Lab 3.2 writes, 2027-05-17. The lab's gateway is about 130 lines.
- Day 4: `verifiable-conditions` gives the provider's terms as Lab 4.4 does, photos kept 30 days at most. `findings-become-checks` shows R01 in place of R08, which Lab 4.3 leaves to a person. The notes of `golden-path` no longer say that the CNCF paper speaks of a paved road.
- Questions: `d2-record-revision` says that the 810,000 crossover is at double the token price. One weak option each in `d1-scenario-driver` and `d1-sort-budget-cap` is reworded so that only the key can be defended.
- `check-budget` (day 1): a shorter explanation, so that the answered checkpoint fits its slide.

## 2027.4.0 (2026-12-20)

- Pace: each teaching day is between 1,900 and 2,600 words on its slides (2,547, 2,517, 2,597 and 2,600). Days 3 and 4 were 3,038 and 2,949; wording was tightened and explanations moved to the notes. No slide, checkpoint answer, lab or question was removed and no figure was changed; a few figures moved from the slides to the notes.
- Terms: `course.json` lists 61 terms, each defined once on a slide before its first use.
- Added: `course-map` and `course-assumes` (day 1), the plan of the course and the ideas it assumes, in one line each. Later assumed ideas have a recap line where they are used.
- Steps: content slides reveal their points in up to five steps, and the notes say what each step shows. Headings that gave an answer away are now questions or neutral statements.
- Correction: the notes of `standby-temperature` (day 3) said the regulations index could be rebuilt on failover; its recovery time objective is 30 minutes and a rebuild takes 6 hours, so it needs the nightly copy at the second site, as `rto-rpo` says.
- Correction: a sum of p95s was called an upper bound. It is an estimate that usually overstates, and it can be too low. Changed in `sum-is-bound` (day 1), the text of Lab 1.4 (no code) and the explanation of question `d1-budget-bound` (same answer).
- Correction: `nines-as-minutes` (day 3) now says that the gateway at 99.95% spends all of R1's minutes by itself, so the gateway needs a second copy as well as the model.
- `standby-temperature` (day 3) says that the standby Lab 3.4 calls warm is hot in the NIST names of the table. Its notes say which parts of the table are NIST's names and which are typical figures.
- Scenario R1 (availability when a site or region fails) is now stated on `failure-domains` (day 3) before it is used.
- Closing slide: AE-403 is a prerequisite, so it is no longer listed as a next course. Pre-work no longer points to a day of another course.

## 2027.3.1 (2026-12-15)

- Recall instead of re-teaching. Day 3, session 4: `nines-as-minutes` no longer teaches availability as minutes (the table of nines is removed). It recalls AE-403 (objectives and error budgets) in one line and keeps this course's decision: R1 leaves about 263 minutes a year, a single model copy at 99.9% spends twice that, parts in series spend it together, and only copies in other failure domains close the gap, so R1 removes topologies before price compares them. No figure, checkpoint, lab or question changed.

## 2027.3.0 (2026-12-14)

- Replaced: day 3, session 4 "Who pays for which tokens" (cost attribution and showback, now taught in AE-312) with "Resilience across sites and zones": failure domains, availability in series and in parallel tested against a designed year of outages, recovery point and recovery time objectives per data store (NIST SP 800-34 Rev. 1), and the cheapest topology that meets an availability scenario among those the placement rule allows. Slides `failure-domains` to `check-resilience`; Lab 3.4 `D3_4_resilience.ipynb` replaces `D3_4_showback.ipynb`.
- Re-aimed: day 2, session 2 "Total cost over three years" is now "Three-year cost of ownership": seven cost lines with people and the cost to leave, sensitivity to staffing, and the gap between the usage-only break-even (AE-312's comparison, 250,000 requests a month at double the token price) and the full-cost crossover (810,000). Lab 2.2 and its reference are rebuilt; options totals are now SAR 6.79, 7.91 and 12.28 million, carried into Lab 2.4 and the decision-record slides.
- Prerequisites: AE-312 AI Cost Engineering and Model Routing added.
- Outcome LO4: resilience across sites replaces cost attribution; its evidence names the topology that meets an availability scenario inside the placement rule. The capstone's platform slice holds the resilience decision in place of the showback.
- Questions: `d3-reconcile` and `d3-alloc-key` removed; twenty items added across all sixteen sessions; `d2-sensitivity` updated to the new figures.
- Data and scripts: `labs/prepare_data.py` writes `data/resilience/` and `data/reference/resilience.json`, and `exit_sar` in `data/options/prices.json`.
- Sources: NIST SP 800-34 Rev. 1, Contingency Planning Guide for Federal Information Systems. The FinOps chargeback page and the OpenCost documentation, which served the removed showback session, are removed, and the tools slot "Cost modelling and allocation" becomes "Cost modelling".
- Review fixes: the day 2 closing slide announces the resilience session; the cost scenario Q3 of Lab 1.2 reads "the monthly cost report"; `prepare_data.py` no longer writes `data/reference/showback.json`; a distractor in the review of day 3 names a monthly cost report. `failure-domains` (day 3) is retitled to show the architect's scale and cites AE-403 for failure domains inside a cluster. Added `nines-as-minutes` (day 3, session 4): availability targets as minutes, and a path in series. `strangler-facade` (day 2) is marked as a recall of AE-204's facade, and the notes of `control-map` (day 3) cite AE-312 for budgets and limits. `four-levels` (day 1) is marked as a recall of FN-106's classification levels.
- Pace: days 3 and 4 gain 23 slides so that each session has nine content slides. Day 3: the thinnest viable platform and interaction modes, survey against logs, a shared capability's contract, measures of the platform, a catalogue entry, decision and enforcement points, layers of isolation, the cap worked, the key lifecycle, when a team needs a dedicated deployment, standby temperature, a witness for two sites. Day 4: template, library or gateway, template releases, measures of the golden path, kinds of fitness function, ATAM's nine steps, reading the utility tree, writing a finding, findings that become checks, the residual risk's range, verifiable conditions, the deviation register.
- Questions: `d3-rpo-meaning` and `d3-parallel-assumption` added (direct); the stem of `d1-hop-budget` states what the check call takes and costs.
- Case names: the case organisation is described as a national ministry of municipal services ("the ministry", in lower case), and its shared AI platform, the building-permits assistant and the inspection-report assistant are described in plain words instead of invented names. Real place names in the synthetic citizen reports are coded labels (District D-07, Road R-02). Files and names in the labs follow: `labs/labkit.py`, `labs/gateway.py`, `labs/tenancy.py`, `data/case/permits_assistant_flows.csv`, `data/case/permits_assistant_model.json`, `data/infra/platform_declared.json` and `data/infra/platform_deployed.json`, the ids `permits_assistant` and `inspections_assistant`, and environment variables that start with `LAB_`. The shorter place labels change the recorded token counts of the generative run in Lab 2.1 by a few tokens (SAR 156.32 a month instead of 156.36), and the sponsor page of the Lab 4.4 solution has 207 words instead of 205; no other figure changed. Each deck, lab and README now introduces the case organisation by its full description at first mention.

## 2027.2.0 (2026-11-24)

- Added: `strangler-facade` and `facade-week5` (day 2, session 3): moving from a legacy system to a new one capability by capability behind a routing facade, with rollback by route and retirement in steps, read from a week of graded samples.
- Added: `declared-deployed` and `revert-or-codify` (day 4, session 2): declaring the platform in reviewed code, reading drift between declared and deployed settings, and deciding whether to revert or codify a hand change.
- Merged: the yearly export test from `test-the-exit` into `requirements` (day 2); the slide `test-the-exit` is removed.
- Questions: `d2-facade-hold` and `d4-drift-codify` added to the practice bank.
- Data and scripts: `labs/_tools/enquiry_facade.py` writes `labs/data/migration/`; `labs/_tools/gateway_drift.py` writes `labs/data/infra/`.
- Sources: Strangler Fig (Martin Fowler); OpenTofu, Command: plan.
