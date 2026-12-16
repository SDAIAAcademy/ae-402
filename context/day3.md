---
course: "AI Solution Architecture and Platform Design"
code: "AE-402"
version: "2027.3.1"
deck: "day3"
day: 3
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ae-402/slides/day3.html"
---

# AI Solution Architecture and Platform Design

## Day 3: The shared platform

The platform as a product: demand, admission, a gateway that refuses, tenancy and resilience

#### [day3#title] The shared platform

*SDAIA Academy · AI Solution Architecture and Platform Design*

Day 3: The platform as a product: demand, admission, a gateway that refuses, tenancy and resilience

AI Engineering Track · 4 teaching days + capstone day · 4 sessions · 4 labs · AE-402

#### [day3#agenda] The shared platform

*Today*

- **Session 1 · The platform is a product**: The shared platform treated as a product with nine teams as users, phased by their measured demand
- **Session 2 · Catalogue, admission and the gateway**: Admission to the model catalogue on evidence, and a gateway that enforces placement by classification
- **Session 3 · Tenancy and shared capacity**: Tenancy as a set of controls that keep one team's incident inside that team
- **Session 4 · Resilience across sites and zones**: Availability of a request path across sites and zones, recovery targets per data store, and a topology the placement rule allows

#### [day3#review-day2] What does record one's review trigger watch?

*Review of Day 2*

**Question:** Decision record 1 hosts the permits assistant's model in a cloud region of the Kingdom. Lab 2.2 found that volume moves the three-year cost by half and token price by 3%. What should its trigger watch first?

- A. The provider's token price
- B. Monthly requests, against a threshold below the crossover
- C. The build cost of O1
- D. A single wrong answer reported in the press

### Session 1: The platform is a product

#### [day3#s1] The platform is a product

*Session 1*

- Build a demand matrix from usage logs and a team survey
- Phase platform capabilities by shared demand
- Spot in the logs what the platform should already prevent

Course map: Day 3 of 4, session 1 of 4

#### [day3#platform-product] A platform's users are teams, and they can choose not to use it

*The platform as a product*

- **Users.** Nine product teams with different data levels and needs.
- **A roadmap from demand.** What most teams use and ask for, phased.
- **Measured by use.** Adoption and the teams' satisfaction, not features shipped.

> **What goes wrong.** A platform built as a project: a list of features, delivered, and avoided by the teams it was for.

#### [day3#thinnest-platform] Build the thinnest platform that speeds the teams up, and change how you work with a team as a capability matures

*How much platform*

- **Collaboration.** The platform and one team discover a new capability together, for a few weeks.
- **As a service.** The settled capability is offered to every team, documented, with a contract.
- **Facilitating.** The platform helps a team adopt it, then steps back.

#### [day3#platform-today] The platform served nine teams on six models in six months

*Six months of logs*

- **3,312** daily usage rows, May to October 2026
- **8 of 9** teams use or ask for chat
- **1** key with no owner, still calling a model

#### [day3#demand-matrix] Two capabilities serve most teams; four serve one team each

*Measured in Lab 3.1*

| Item | Value |
| --- | --- |
| Chat | 8 teams |
| Embeddings | 5 |
| Batch | 3 |
| Classification, vision, speech, agent tools | 1 each |

Teams that use a capability or ask for it in the survey, out of nine.

#### [day3#asked-and-used] Where the survey and the logs disagree, ask before you build

*Reading the matrix*

|  | Used in the logs | Not used |
| --- | --- | --- |
| Asked for | build or keep | ask why: the waste team asks for chat and uses only batch |
| Not asked for | keep, and learn what it does for them | leave out |

Logs show what teams do with today's platform; a survey shows what they think they need. Neither alone is demand.

#### [day3#phasing] Build shared what most teams need; pave a road for the rest

*Phasing*

| Phase | Capabilities | Rule |
| --- | --- | --- |
| Phase 1 | chat, embeddings | five or more teams |
| Phase 2 | batch | two to four teams |
| Team-owned | classification, vision, speech, agent tools | one team: a template, not a service |

#### [day3#capability-contract] A shared capability comes with an owner, an objective, a version and a way out

*What "shared" commits the platform to*

| Field | Chat, phase 1 |
| --- | --- |
| Owner | the platform team |
| Objective | 99.95% of minutes; the gateway adds under 50 ms at p95 |
| Interface | one API, versioned; an old version kept six months |
| Support | a channel, and an on-call rota in working hours |
| Retirement | announced six months ahead, with a migration path |

#### [day3#logs-breach] For two months, a Restricted team called the external model

*What the logs show*

**47,556** requests from the reports team (Restricted) to the external model, May and June

- Citizen reports carry phone numbers and locations.
- The gateway kept no prompt text, by design: what was sent cannot be read back.
- The prompt template of those months can be, and the team can say what it held.

#### [day3#platform-measures] Measure the platform by what teams do with it, not by what it ships

*Is the platform working?*

| Measure | From | Says |
| --- | --- | --- |
| Teams calling models only through the gateway | gateway logs against cloud bills | whether teams route around it |
| Days from a team's request to its first production call | tickets and logs | whether it speeds teams up |
| Keys with no owner | the key register | whether it is governed |
| Teams' satisfaction, twice a year | a short survey | whether they would choose it |

#### [day3#check-phase] Should the platform build a shared vision service now?

*Checkpoint*

**Question:** Only the inspections team uses vision, and its candidate model has no Arabic evaluation. The team asks the platform to offer vision to everyone. What does the platform do first?

- A. Build a shared vision service for all nine teams
- B. Refuse, since vision is not in phase 1
- C. Add the vision model to the catalogue now
- D. Give the team a paved road to its own vision service, and ask for Arabic evidence

#### [day3#lab-3-1] A demand matrix from six months of usage

Lab 3.1 · 25 min

Build a teams-by-capabilities matrix from six months of synthetic gateway logs and a survey, phase the platform's capabilities and find the placement breach in the logs.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-402/blob/main/labs/D3_1_demand_matrix.ipynb)

- [ ] Read six months of usage (4 min)
- [ ] The demand matrix: used and asked for (8 min)
- [ ] Phase the platform's capabilities (6 min)
- [ ] What the logs show that the platform should have stopped (7 min)
- [ ] ✱ Stretch: Growth by capability

### Session 2: Catalogue, admission and the gateway

#### [day3#s2] Catalogue, admission and the gateway

*Session 2*

- Admit models on licence, evaluation and data-term evidence
- Write catalogue entries with the highest level each model may receive
- Make a gateway refuse Restricted data to an external model

Course map: Day 3 of 4, session 2 of 4

#### [day3#admission] A model enters the catalogue on evidence, not on a leaderboard

*Model admission*

1. **Licence** government production use allowed
2. **Evaluation** the ministry's Arabic and English sets
3. **Data terms** retention, no training on prompts
4. **Owner** and a review date

#### [day3#admitted] Four of six candidates are admitted; the best scorer is not

*Measured in Lab 3.2*

| Candidate | Arabic / English | Hosting | Verdict |
| --- | --- | --- | --- |
| ext-frontier-l | 0.91 / 0.93 | external | admitted, Public data only |
| ksa-general-m | 0.86 / 0.88 | cloud in the Kingdom | admitted, up to Restricted |
| own-open-s, own-embed-m | 0.79 / 0.82, 0.88 / 0.90 | Ministry | admitted, up to Secret |
| ext-mini-r | 0.84 / 0.89 | external | rejected: research-only licence |
| ksa-vision-x | none / 0.81 | cloud in the Kingdom | rejected: no Arabic evidence |

#### [day3#catalogue-entry] Teams call an alias; the entry pins the version behind it and the highest level it may receive

*A catalogue entry*

```yaml
# file: a catalogue entry (shortened)
alias: ksa-general-m
version: 2026-09
hosting: ksa_cloud
max_level: Restricted
licence: government production use
evaluation: {arabic: 0.86, english: 0.88, date: 2026-09-20}
data_terms: {retention_days: 0, trains_on_prompts: false}
owner: platform team
review: 2027-03-31
```

A new version behind the alias is a new admission, evaluated on the same sets before it takes traffic.

#### [day3#gateway-duties] One door for every model call, with five duties

*The gateway*

- **Credentials.** A key per team; provider keys never leave the gateway.
- **Quotas and budgets.** Per key: requests a minute, spend.
- **Fallback.** Another admitted model when one fails, under the same policies.
- **Tool mediation.** Only the tools a team is allowed reach the model.
- **Audit.** Who, which model, which level, which decision.
- **And now: policy.** Classification decides where a request may go.

#### [day3#policy-code] The level of a request is the highest it shows, declares or defaults to

*Lab 3.2, step 4*

```python
# file: Lab 3.2
def classification_policy(ctx):
    levels = [G.detect_level(ctx["text"])]
    levels.append(ctx["request"].get("classification")
                  or ctx["key_info"]["max_level"])   # fail closed
    level = A.highest(levels)
    ctx["level"] = level
    hosting = ctx["entry"]["hosting"]
    if not A.allowed(level, hosting):
        return 403, f"{level} data may not go to a model hosted at '{hosting}'"
```

#### [day3#decide-and-enforce] Keep one place that decides and several that enforce, all reading one table

*Where the policy lives*

1. **Enforcement points** the gateway, the template, the cluster's admission
2. **Decision** level and hosting in, allowed or not out
3. **Policy as data** P-01's table, versioned and reviewed

> **Three copies of P-01 drift apart.** One table, read by every enforcement point, changes once.

#### [day3#nine-tests] The supplied gateway passed four forbidden requests; the policy stops all four

*Measured in Lab 3.2*

| Test | Request | Supplied | With the policy |
| --- | --- | --- | --- |
| G2 | Restricted, declared, to the external model | 200 | 403 |
| G3 | Restricted team, nothing declared, external model | 200 | 403 |
| G4 | declared Public, holds an identity number | 200 | 403 |
| G6 | Secret tender text to the cloud model | 200 | 403 |
| G1, G5, G7, G8 | allowed placements | 200 | 200 |

#### [day3#audit-hash] Log the decision and a hash of the prompt, never the prompt

*The audit log*

- seq 4: team T05 · alias ext-frontier-l · level Restricted · 403
- reason: Restricted data may not go to a model hosted at 'external'
- prompt: sha256 cf48bdcd010a953f

A log full of prompts is a second copy of Restricted data, with its own retention rule. A hash proves whether a given text was sent.

#### [day3#fallback-placement] A fallback must pass the same policy as the first choice

*Fallback*

- request: contracts team, Secret, alias own-open-s
- own-open-s: busy (stand-in failure)
- fallback: ksa-general-m refused: Secret may not go to ksa_cloud
- answer: 503, no model available

#### [day3#check-gateway] What should the gateway do with this request?

*Checkpoint*

**Question:** The planning team (Public) labels a request Public and sends it to the external model. The text reads: "Owner 1048837265 asks whether plot 17 can be rezoned."

- A. Pass it: the team and the label are both Public
- B. Pass it, and mask the number in the audit log
- C. Refuse it: the content shows an identity number, so the request is Restricted
- D. Pass it with a warning to the team

#### [day3#lab-3-2] Model admission and a gateway that refuses

Lab 3.2 · 25 min

Admit four of six candidate models on evidence, write their catalogue entries and add the classification policy that makes the supplied gateway refuse Restricted data to an external model.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-402/blob/main/labs/D3_2_admission_gateway.ipynb)

- [ ] Admission criteria as code (5 min)
- [ ] Admit four of the six candidates (6 min)
- [ ] Catalogue entries with the level each may receive (4 min)
- [ ] The classification policy, and nine test requests (10 min)
- [ ] ✱ Stretch: A fallback that respects placement

### Session 3: Tenancy and shared capacity

#### [day3#s3] Tenancy and shared capacity

*Session 3*

- Compare a shared and a per-team tenancy model under incidents
- Cap a team's share of shared capacity
- Contain leaked keys and runaway spend with keys and budgets per team

Course map: Day 3 of 4, session 3 of 4

#### [day3#isolation-levels] Tenancy is a choice of what teams share and what each gets alone

*Tenancy*

| Model | Teams share | Each team gets | Fits |
| --- | --- | --- | --- |
| Pooled | key, budget, capacity | nothing | a pilot |
| Per-team controls | capacity, under caps | a key, a budget, a capped share | Public and Restricted teams |
| Dedicated | the gateway only | its own model deployment | Secret teams with steady load |

#### [day3#isolation-layers] Name what teams must not share: identity, data, capacity, spend and failure

*Isolation has layers*

| Layer | Per-team control on the platform |
| --- | --- |
| Identity | a key per team, scoped to the models of its level |
| Data | the gateway's level check; an index per team |
| Capacity | a capped share of each hosted model |
| Spend | a budget per key |
| Failure | a dedicated deployment, only where a team's level or load needs it |

#### [day3#three-incidents] Three incidents test three different controls

*One hour, three incidents*

- **Leaked key.** The planning team's key calls the external model 400 times a minute for 15 minutes.
- **Noisy neighbour.** The contact team's batch floods the ministry-hosted model with 300 extra requests a minute.
- **Runaway agent.** An inspections agent loops for 40 minutes at six times the tokens per call.

#### [day3#incident-results] Under per-team controls, no bystander loses a request

*Measured in Lab 3.3*

| Incident | Tenancy | Worst bystander, own model | Worst bystander, paid models |
| --- | --- | --- | --- |
| Noisy neighbour | pooled | 83.1% | 100% |
| Leaked key | pooled | 100% | 61.7% |
| Runaway agent | pooled | 100% | 43.3% |
| All three | per team | 100% | 100% |

Share of requests served, for the worst-off team that caused nothing.

#### [day3#control-map] Each incident needs its own control; the tenancy model is the set

*Which control for which incident*

| Control | Contains | Does nothing for |
| --- | --- | --- |
| A cap on each team's share of capacity | noisy neighbour | spend |
| A budget per key | runaway agent | capacity |
| A key per team, revoked on a spike | leaked key | a slow, legitimate overload |

#### [day3#cap-worked] A cap protects the others, and leaves capacity idle when only one team is busy

*The cap, worked*

| Asked a minute; capacity 120, cap 0.5 | Contact team gets | Two others get | Idle |
| --- | --- | --- | --- |
| contact 300; others 30 and 10 | 60 | 30 and 10 | 20 |
| contact 300; others 70 and 40 | 40 | 40 and 40 | 0 |
| contact 300; others idle | 60 | 0 | 60 |

Smallest demands are filled first, then the rest is shared evenly, never above the cap.

#### [day3#blast-radius] One team's incident should stay that team's incident

*The principle*

**5 minutes** without paid models for the planning team, until its new key

- Revocation costs the team whose key leaked; nobody else.
- Keys are scoped to the models of the team's level: a leaked Public key reaches no Restricted model.
- Rotation is routine, so revoking is not a crisis.

#### [day3#key-lifecycle] Issue, scope, rotate, revoke: a key's life is a platform process

*Keys as a routine*

1. **Issue** to a team, with an owner
2. **Scope** the models of the team's level, a budget
3. **Rotate** every 90 days, old and new valid for a week
4. **Revoke** on a spike above five times normal, or when the owner leaves

The legacy key with no owner in the logs is this process missing its first step.

#### [day3#dedicated-when] A dedicated deployment is for data that may not share a model, or a load that fills one

*The third model*

- **Take it when.** The team's level forbids sharing, or its steady load fills most of a replica, or its objective is stricter than the shared one.
- **Its price.** Replicas the team pays for when idle, its own upgrades, and a second copy for availability.

#### [day3#check-tenancy] Which control stops this from harming other teams?

*Checkpoint*

**Question:** The contact team's nightly batch moves to working hours and asks the ministry-hosted model for more than twice its capacity. Budgets are untouched; the other teams' answers slow down. Which control fixes it?

- A. A lower budget on the contact team's key
- B. Revoke the contact team's key
- C. A cap on any team's share of the ministry-hosted model
- D. Fall back to a cloud model when the queue is long

#### [day3#lab-3-3] Three incidents, two tenancy models

Lab 3.3 · 25 min

Replay an hour with a leaked key, a noisy neighbour and a runaway agent under the pilot's shared model and under a per-team model you design, and measure the harm to bystanders.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-402/blob/main/labs/D3_3_tenancy.ipynb)

- [ ] Replay the three incidents on the shared model (5 min)
- [ ] A capped share of the ministry-hosted model (7 min)
- [ ] Your tenancy model: keys, budgets, revocation (6 min)
- [ ] The incident table: who was harmed (7 min)
- [ ] ✱ Stretch: The cap that costs the culprit least

### Session 4: Resilience across sites and zones

#### [day3#s4] Resilience across sites and zones

*Session 4*

- Compute the availability of a request path in series and in parallel, and test it against a year of outages
- Set recovery point and recovery time objectives per data store and check a replication plan against them
- Choose the cheapest topology that meets an availability scenario among those the placement rule allows

Course map: Day 3 of 4, session 4 of 4

#### [day3#failure-domains] Zones, a region and each site fail as units; the architect places copies across them

*Resilience as a quality attribute*

| Domain | Fails together | Hosting under P-01 |
| --- | --- | --- |
| A zone of the cloud region | hosts, power and network of one zone | in the Kingdom |
| The cloud region | every zone, through its control plane or identity service | in the Kingdom |
| A ministry site | everything in one data centre | Ministry |
| A provider region abroad | its own zones | outside the Kingdom |

> **The permits assistant crosses two domains today:** its stack at the ministry's main site, its answer model in one zone.

#### [day3#series-and-parallel] The formulas promise six nines for a standby site and three zones

*Measured in Lab 3.4, step 1*

```text
# file: availability
series   = a1 × a2 × ...
parallel = 1 − (1 − a1) × (1 − a2) × ...

stack  = parallel(dc1 99.929%, dc2 99.954%)
model  = parallel(zone a, b, c, about 99.91% each)
T3     = series(stack, model) = 99.99997%
```

- Parts that must all work are in **series**.
- Copies of which one is enough are in **parallel**.
- Parallel assumes the copies fail **independently** and switch **at once**.

#### [day3#nines-as-minutes] R1 leaves about 263 minutes a year, and every part in series on the path spends them

*Recall · AE-403, objectives and error budgets: a target is a budget of minutes*

```text
# file: R1 against the request path
R1      0.05% of 525,600 min  ≈ 263 min a year
gateway 99.95%
model   99.9%   alone ≈ 526 min a year
path    0.9995 × 0.999 = 99.85%  ≈ 788 min a year
```

- One model copy at 99.9% already spends twice what R1 allows.
- Unless one copy beats 99.95% by itself, only copies in other failure domains close the gap.
- So R1 removes topologies before price compares them.

> **The architect's question:** which copies, in which zones, sites or regions, bring the path under 263 minutes?

#### [day3#year-of-outages] The year gives T3 99.935%: the region failed as one, and each failover took 20 minutes

*The same year replayed against five topologies*

| Topology | Minutes down | Availability | Longest, min | SAR a month |
| --- | --- | --- | --- | --- |
| T1 one site, one zone | 855 | 99.837% | 240 | 70,000 |
| T2 model in three zones | 655 | 99.875% | 240 | 82,000 |
| T3 plus a standby site | 340 | 99.935% | 170 | 118,000 |
| T4 plus a fallback model abroad | 64 | 99.988% | 20 | 124,000 |
| T5 plus a fallback model at the standby site | 64 | 99.988% | 20 | 141,000 |

#### [day3#rto-rpo] RTO is how long a store may be down; RPO is how much data a failover may lose

*Recovery targets, set per data store*

| Store | RPO | RTO | Plan | Result |
| --- | --- | --- | --- | --- |
| Conversation store | 5 min | 30 min | async, 2 min lag | meets both |
| Gateway decision log | 0 | 60 min | async, 1 min lag | loses up to 1 min |
| Regulations index | 1 day | 30 min | rebuild from documents | takes 6 hours |

> **Fixes:** write the decision log to both sites before answering; keep a nightly copy of the index at the second site.

#### [day3#standby-temperature] How warm the standby is sets the failover time and the bill

*What the second site holds*

| Second site | Holds | Failover, typically | Cost |
| --- | --- | --- | --- |
| Cold | space, power and network | days: install, restore, test | lowest |
| Warm | systems installed; data restored on failover | hours | middle |
| Hot | systems running; data copied continuously | minutes: T3's 20 | high |
| Mirrored | both sites serve all the time | none on the request path | highest, and the hardest data design |

#### [day3#two-sites-cannot-vote] Two sites cannot tell a dead partner from a cut link; a witness in a third place can

*Who decides that a site is down*

- **Two sites, link cut.** Each sees the other gone. If both take over, both accept writes: two decision logs that disagree.
- **With a witness.** The site that still reaches the witness has two votes of three and serves; the other stops.

> **The witness holds no data**, so it may sit in a cloud zone in the Kingdom under P-01.

#### [day3#placement-rules-the-standby] The cheapest topology that meets R1 sends Restricted prompts out of the Kingdom

*Lab 3.4, step 4*

- **T4 · SAR 124,000 a month.** Meets R1. Its fallback model sits in a provider region abroad: P-01 removes it before price is compared.
- **T5 · SAR 141,000 a month.** Meets R1. Its fallback is a smaller model at the ministry's second site: fewer questions answered well while it runs.

> **In-Kingdom hosting is a quality attribute of the design.** It decides where the copies may go, and so what resilience costs.

#### [day3#drill-or-it-is-paper] A failover nobody has rehearsed is a plan on paper

*The decision, its trigger and its drill*

- **Decision.** T5, with the two store changes, because it is the cheapest permitted topology that meets R1.
- **Trigger.** Reopen if a failover takes over 30 minutes, or the region is down over 300 minutes in a year.
- **Drill.** Twice a year, fail over to the second site and the fallback; record minutes and data lost.

#### [day3#check-resilience] Three zones, and still down for hours

*Checkpoint*

**Question:** A model runs in three zones of one cloud region, each zone up 99.9% of the year. The formulas promise far better than 99.99%. The year's log shows 280 minutes without the model. What explains the gap?

- A. The parallel formula was applied with the wrong zone figures
- B. The region failed as one domain, taking all three zones down together
- C. Three zones are too few; a fourth zone would close the gap
- D. Each zone was too busy to take the others' traffic

#### [day3#lab-3-4] Resilience inside the placement rule

Lab 3.4 · 25 min

Compute what the formulas promise for five topologies, replay a designed year of outages against them, check three data stores against their recovery targets, remove the topology the placement rule forbids and record the choice with a drill.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-402/blob/main/labs/D3_4_resilience.ipynb)

- [ ] What the formulas promise (5 min)
- [ ] Replay a year of outages (7 min)
- [ ] Recovery targets for each data store (5 min)
- [ ] Remove what the placement rule forbids, then choose (5 min)
- [ ] The decision, its trigger and its drill (3 min)
- [ ] ✱ Stretch: What does a minute of avoided downtime cost?

#### [day3#wrap-up] Three things to keep

*Day 3*

- **Build from demand.** Shared services for most teams, paved roads for the rest.
- **Policy at the door.** The gateway refuses by classification, content included, and logs no text.
- **Contain and survive.** Per-team controls keep incidents local; copies in other failure domains, inside the rule, keep the service up.

#### [day3#next] Tomorrow: a golden path, fitness checks, a review and a deviation

*Day 4*

- Keep `artifacts/D3_2/` and `artifacts/D3_4/`: the capstone's platform slice starts there.
- Read the inspections team's design in `labs/data/designs/`: you review it in Session 3.
- Choose which of the three capstone services you would take.
