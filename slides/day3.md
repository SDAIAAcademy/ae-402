---
course: "AI Solution Architecture and Platform Design"
code: "AE-402"
version: "2027.6.2"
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

**Question:** Decision record 1 hosts the permits assistant's model in a cloud region of the Kingdom. Volume moves the three-year cost by half, token price by 3%. What should its trigger watch first?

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

- **Users.** Nine teams with different data levels and needs.
- **A roadmap from demand.** What most teams use and ask for, in phases.
- **Measured by use.** Adoption and satisfaction, not features shipped.

#### [day3#thinnest-platform] Build the thinnest platform that speeds the teams up

*How much platform*

The thinnest viable platform is the smallest set of capabilities that does this. Three ways to work with a team:

- **Collaboration.** The platform and one team work out something new.
- **As a service.** Settled, documented, offered to every team.
- **Facilitating.** Help a team adopt it, then step back.

#### [day3#platform-today] Six months of logs from the pilot platform

*May to October 2026*

- **3,312** daily usage rows from nine teams
- **6** models called
- **1** key with no owner, still calling a model

#### [day3#demand-matrix] What would you build first?

*Nine teams, seven capabilities*

A demand matrix counts the teams that use a capability or ask for it.

| Item | Value |
| --- | --- |
| Embeddings | 5 teams |
| Classification, vision, speech, agent tools | 1 each |
| Chat | 8 |
| Batch | 3 |

#### [day3#asked-and-used] The survey and the logs do not always agree

*Reading the matrix*

|  | Used in the logs | Not used |
| --- | --- | --- |
| Asked for | build or keep | ask why before you build |
| Not asked for | keep, and learn what it does for them | leave out |

#### [day3#phasing] Share what most teams need, and only that

*Phasing*

| Phase | Rule | Capabilities |
| --- | --- | --- |
| Phase 1 | five or more teams | chat, embeddings |
| Phase 2 | two to four teams | batch |
| Team-owned | one team: a paved road, a template for a service it owns | classification, vision, speech, agent tools |

#### [day3#capability-contract] What does "shared" commit the platform to?

*Chat, phase 1*

| **Owner** | the platform team |
| --- | --- |
| **Objective** | up 99.95% of minutes; the gateway adds under 50 ms at p95 |
| **Interface** | one API, versioned; an old version kept six months |
| **Support** | on call in working hours |
| **Retirement** | announced six months ahead |

#### [day3#logs-breach] For two months, a Restricted team called the external model

*What the logs show*

**47,556** requests from the reports team, whose reports carry phone numbers and locations

- The gateway kept no prompt text, by design.
- The prompt template of those months still exists.

#### [day3#platform-measures] Measure the platform by what teams do with it

*Is the platform working?*

| Measure | Says |
| --- | --- |
| Teams calling models only through the gateway | whether teams route around it |
| Days from request to first production call | whether it speeds teams up |
| Keys with no owner | whether it is governed |
| Teams' satisfaction, twice a year | whether they would choose it |

#### [day3#check-phase] Should the platform build a shared vision service now?

*Checkpoint*

**Question:** Only the inspections team uses vision, and its candidate model has no Arabic evaluation. The team asks the platform to offer vision to everyone.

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

*The model catalogue*

Admission decides whether teams may use a model, and for which data.

1. **Licence** government production use allowed
2. **Evaluation** the ministry's Arabic and English sets
3. **Data terms** retention, no training on prompts
4. **Owner** and a review date

#### [day3#admitted] Which would you admit, and for which data?

*Six candidates*

| Candidate | Arabic / English | Licence | Hosting | Verdict |
| --- | --- | --- | --- | --- |
| ext-frontier-l | 0.91 / 0.93 | production | external | Public only |
| ksa-general-m | 0.86 / 0.88 | production | cloud in the Kingdom | up to Restricted |
| own-open-s, own-embed-m | 0.79 / 0.82, 0.88 / 0.90 | production | ministry | up to Secret |
| ext-mini-r | 0.84 / 0.89 | research only | external | rejected |
| ksa-vision-x | none / 0.81 | production | cloud in the Kingdom | rejected |

#### [day3#catalogue-entry] The name teams call, and the version behind it

*One catalogue entry*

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
review: 2027-05-17
```

Teams call the alias; the version behind it can change.

A new version needs a new admission before it takes traffic.

#### [day3#gateway-duties] One door for every model call, with six duties

*The gateway*

- **Credentials.** A key per team; provider keys stay inside.
- **Quotas and budgets.** Per key: requests a minute, spend.
- **Fallback.** A fallback is the model that answers when the first one fails.
- **Tools.** Only allowed tools reach the model.
- **Audit.** Who, which model, level and decision.
- **New: policy.** Classification decides where a request may go.

#### [day3#policy-code] A Restricted team declares nothing. Which level does its request get?

*The gateway's policy*

```python
# file: Lab 3.2
def classification_policy(ctx):
    levels = [G.detect_level(ctx["text"])]
    levels.append(ctx["request"].get("classification")
                  or ctx["key_info"]["max_level"])
    level = A.highest(levels)
    ctx["level"] = level
    hosting = ctx["entry"]["hosting"]
    if not A.allowed(level, hosting):
        return 403, f"{level} data may not go to a model hosted at '{hosting}'"
```

Restricted: with nothing declared, the team's own highest level counts.

#### [day3#decide-and-enforce] One place decides, several enforce, all read one table

*Where the policy lives*

1. **Enforcement points** the gateway, the service template, the cluster
2. **Decision** level and hosting in, allowed or not out
3. **Policy as data** P-01's table, versioned and reviewed

> **One table changes once.** Three copies soon disagree.

#### [day3#nine-tests] The pilot let all of these through. Would the policy?

*200 passes, 403 refuses*

| Test | Request | Pilot | With the policy |
| --- | --- | --- | --- |
| G1, G5, G7, G8 | Public, external; Restricted, cloud; Secret, ministry | 200 | 200 |
| G2 | Restricted, declared, to the external model | 200 | 403 |
| G3 | Restricted team, nothing declared, external model | 200 | 403 |
| G6 | Secret tender text to the cloud model | 200 | 403 |
| G4 | declared Public, holds an identity number, external model | 200 | 403 |

#### [day3#audit-hash] Was this text ever sent? The log must answer without holding it

*The audit log*

- seq 4: team T05 · alias ext-frontier-l · level Restricted · 403
- prompt: sha256 cf48bdcd010a953f

A hash is a short fingerprint of a text: the same text always gives the same one.

A log full of prompts is a second copy of Restricted data.

#### [day3#fallback-placement] The ministry's own model is busy. What should the gateway do?

*A Secret request*

- request: contracts team, Secret, alias own-open-s
- own-open-s: busy
- fallback: ksa-general-m refused: Secret may not go to ksa_cloud
- answer: no model available (503)

A fallback must pass the same policy.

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

#### [day3#isolation-levels] Tenancy: what teams share, and what each gets alone

*Sharing a platform*

| Model | Teams share | Each team gets | Fits |
| --- | --- | --- | --- |
| Pooled | key, budget, capacity | nothing | a pilot |
| Per-team controls | capacity, under caps | a key, a budget, a capped share | Public and Restricted teams |
| Dedicated | the gateway only | its own model deployment | Secret teams with steady load |

#### [day3#isolation-layers] Five things that teams can share, or not

*Isolation has layers*

| Layer | Per-team control |
| --- | --- |
| Identity | a key per team, for the models of its level |
| Data | the gateway's level check; an index per team |
| Capacity | a capped share of each hosted model |
| Spend | a budget per key |
| Failure | a dedicated deployment, where level or load needs it |

#### [day3#three-incidents] Three things go wrong in one hour

*A replay*

- **Leaked key.** The planning team's key calls the external model 400 times a minute for 15 minutes.
- **Noisy neighbour.** One team takes the others' capacity: the contact team's batch adds 300 requests a minute.
- **Runaway agent.** An inspections agent loops for 40 minutes at six times the tokens.

#### [day3#incident-results] How much does the worst-off other team lose?

*Share of requests served*

| Incident | Tenancy | On the ministry's own model | On paid models |
| --- | --- | --- | --- |
| Noisy neighbour | pooled | 83.1% | 100% |
| Leaked key | pooled | 100% | 61.7% |
| Runaway agent | pooled | 100% | 43.3% |
| All three | per team | 100% | 100% |

#### [day3#control-map] Each incident needs its own control

*Which control for which incident*

| Control | Contains | Does nothing for |
| --- | --- | --- |
| A cap on each team's share of capacity | noisy neighbour | spend |
| A budget per key | runaway agent | capacity |
| A key per team, revoked on a spike | leaked key | a slow, legitimate overload |

#### [day3#cap-worked] A cap protects the others. What does it cost?

*Capacity 120 a minute, cap 0.5*

| Asked a minute | Contact team gets | Two others get | Idle |
| --- | --- | --- | --- |
| contact 300; others 30 and 10 | 60 | 30 and 10 | 20 |
| contact 300; others 70 and 40 | 40 | 40 and 40 | 0 |
| contact 300; others ask nothing | 60 | 0 | 60 |

Smallest demands first, the rest shared evenly, never above the cap.

#### [day3#blast-radius] One team's incident should stay that team's incident

*The principle*

**5 minutes** without paid models for the planning team, until its new key

- The blast radius, the set of teams one incident touches, is one team.
- A leaked Public key reaches no Restricted model.

#### [day3#key-lifecycle] A key's life is a platform process

*Keys as a routine*

1. **Issue** to a team, with an owner
2. **Scope** the models of its level, a budget
3. **Rotate** every 90 days, with a week's overlap
4. **Revoke** on a spike, or when the owner leaves

#### [day3#dedicated-when] A deployment of its own needs a reason

*The third model*

- **Take it when.** the team's level forbids sharing, its steady load fills a copy, or its objective is stricter.
- **Its price.** idle copies, its own upgrades, and a second copy for availability.

#### [day3#check-tenancy] Which control stops this from harming other teams?

*Checkpoint*

**Question:** The contact team's nightly batch moves to working hours and asks the ministry-hosted model for more than twice its capacity. Budgets are untouched; the other teams' answers slow down.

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

#### [day3#failure-domains] Copies help when they fail apart

*Resilience as a quality attribute*

| Failure domain: all that fails together | Takes down |
| --- | --- |
| A zone of the cloud region | its hosts, power and network |
| The cloud region | every zone, through the services they share |
| A ministry site | everything in one data centre |
| A provider region abroad | its own zones only |

> **Scenario R1, from the sponsor.** When one site or region fails: up 99.95% of the year's minutes, no interruption over 30 minutes.

#### [day3#series-and-parallel] What do the formulas promise for two sites and three zones?

*On paper*

```text
# file: availability
series   = a1 × a2 × ...
parallel = 1 − (1 − a1) × (1 − a2) × ...

stack  = parallel(dc1 99.929%, dc2 99.954%)
model  = parallel(zone a, b, c, about 99.91% each)
```

Parts that must all work are in series.

Copies of which one is enough are in parallel.

```text
# file: topology T3
T3 = series(stack, model) = 99.99997%
```

True if copies fail **independently** and switch **at once**.

#### [day3#nines-as-minutes] One copy of the model, against R1

*R1 against the request path*

> **Recap.** An availability target is a budget of minutes: 99.95% of a year leaves about 263 minutes down.

```text
# file: in series
gateway        99.95%
one model copy 99.9%
```

```text
# file: a year has 525,600 minutes
path 0.9995 × 0.999 = 99.85%
                    ≈ 788 min down
```

- The gateway alone spends all of R1's minutes; the path spends three times as many.
- Only copies of both, in other failure domains, close the gap.

#### [day3#year-of-outages] The formulas promised T3 six nines. What does the year give it?

*One year of outages, five topologies*

| Topology | SAR a month | Minutes down | Availability | Longest, min |
| --- | --- | --- | --- | --- |
| T1 one site, one zone | 70,000 | 855 | 99.837% | 240 |
| T2 model in three zones | 82,000 | 655 | 99.875% | 240 |
| T3 plus a standby site | 118,000 | 340 | 99.935% | 170 |
| T4 plus a fallback model abroad | 124,000 | 64 | 99.988% | 20 |
| T5 plus a fallback at the standby site | 141,000 | 64 | 99.988% | 20 |

The region failed as one, and each failover, the switch to the standby, took 20 minutes.

#### [day3#rto-rpo] Does each plan meet its targets?

*Recovery targets*

Recovery point objective (RPO): how much recent data a failover may lose. Recovery time objective (RTO): how long the store may be down.

| Store | RPO | RTO | Plan | Result |
| --- | --- | --- | --- | --- |
| Conversation store | 5 min | 30 min | copy lags 2 min | meets both |
| Gateway decision log | 0 | 60 min | copy lags 1 min | misses its RPO |
| Regulations index | 1 day | 30 min | rebuild in 6 hours | misses its RTO |

> **Fixes:** write the log to both sites first; copy the index to the second site nightly.

#### [day3#standby-temperature] A warmer standby costs more

*What the second site holds*

| Second site | Holds | Typical failover | Cost |
| --- | --- | --- | --- |
| Cold | space, power and network | days | lowest |
| Warm | systems installed; data restored on failover | hours | middle |
| Hot | systems running; data copied continuously | minutes: T3's 20 | high |
| Mirrored | both sites serve all the time | none | highest |

R1's 30 minutes need hot or mirrored. Lab 3.4 calls T3 a warm standby; by these NIST names it is hot.

#### [day3#two-sites-cannot-vote] The link between the two sites is cut. Which one serves?

*Who decides that a site is down*

- **Two sites.** Each sees the other gone. If both take over, two decision logs disagree.
- **Two sites and a witness.** A vote in a third place. The site that reaches it serves; the other stops.

#### [day3#placement-rules-the-standby] Which of the two do you recommend?

*Both meet R1*

- **T4 · SAR 124,000 a month.** Fallback model in a provider region abroad. **Removed by P-01** before price is compared: the prompts are Restricted.
- **T5 · SAR 141,000 a month.** Fallback: a smaller model at the second site. **Chosen.** Fewer questions are answered well while the fallback runs.

> **In-Kingdom hosting is a quality attribute.** It decides where copies may go.

#### [day3#drill-or-it-is-paper] A failover nobody has rehearsed is a plan on paper

*Decision, trigger, drill*

- **Decision.** T5 with both store fixes: the cheapest permitted topology that meets R1.
- **Trigger.** A failover over 30 minutes, or a region down over 300 minutes in a year.
- **Drill.** Twice a year, fail over for real; record minutes and data lost.

#### [day3#check-resilience] Three zones, and still down for hours

*Checkpoint*

**Question:** A model runs in three zones of one cloud region, each zone up 99.9% of the year. The formulas promise far better than 99.99%; the log shows 280 minutes without the model. Why?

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
- **Policy at the door.** The gateway refuses by classification and logs no text.
- **Contain and survive.** Per-team controls keep incidents local; copies elsewhere keep the service up.

#### [day3#next] Tomorrow: a service template, automatic checks, a review and an exception

*Day 4*

- Keep `artifacts/D3_2/` and `artifacts/D3_4/`: the capstone's platform slice starts there.
- Read `labs/data/designs/inspections.json`: Session 3 reviews it.
- Choose one of the three capstone services.
