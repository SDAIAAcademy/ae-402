---
course: "AI Solution Architecture and Platform Design"
code: "AE-402"
version: "2027.4.0"
deck: "day4"
day: 4
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ae-402/slides/day4.html"
---

# AI Solution Architecture and Platform Design

## Day 4: Reference designs and reviews

A golden path, fitness checks, a structured review and a deviation decided on one page

#### [day4#title] Reference designs and reviews

*SDAIA Academy · AI Solution Architecture and Platform Design*

Day 4: A golden path, fitness checks, a structured review and a deviation decided on one page

AI Engineering Track · 4 teaching days + capstone day · 4 sessions · 4 labs · AE-402

#### [day4#agenda] Reference designs and reviews

*Today*

- **Session 1 · Golden paths**: A golden path makes the compliant way the easy way: a template with its gates on by default
- **Session 2 · Fitness functions**: Fitness functions turn the reference design's rules into checks that fail a build
- **Session 3 · Structured architecture review**: A structured review weighs a design against its prioritised scenarios, not a checklist
- **Session 4 · Deviations and sponsors**: A deviation is a time-boxed decision with conditions, explained to a sponsor in numbers

#### [day4#review-day3] Which control contains a leaked key to one team?

*Review of Day 3*

**Question:** Each team now has its own key. The planning team's leaks and calls the external model 400 times a minute. What keeps the other eight teams served?

- A. Revoking that team's key when its rate spikes, under per-team budgets
- B. A cap on each team's share of the ministry-hosted model
- C. A larger shared budget for the hour
- D. A monthly cost report that names the planning team

### Session 1: Golden paths

#### [day4#s1] Golden paths

*Session 1*

- Turn a team's service into a template other teams generate from
- Put evaluation, classification checks and tracing on by default
- Make switching a gate off visible to the platform

Course map: Day 4 of 4, session 1 of 4

#### [day4#golden-path] Make the compliant way the easiest way to start

*From a road to a path*

A golden path is a paved road the platform maintains, with gates: checks that can stop a build.

- **A working start.** A service generated in minutes.
- **Gates on by default.** Evaluation, classification and tracing come with it.
- **Optional.** A team may build its own way.

#### [day4#template-or-library] In the template, in a library, or in the gateway?

*What belongs in the template*

| Concern | Where | Why |
| --- | --- | --- |
| Service layout, evaluation set, prompts | the template | each team adapts it |
| Trace format, audit fields | a shared library, versioned | one fix reaches every service at its next release |
| Classification check | the gateway, and the template too | it must hold for a service that left the path |

#### [day4#hard-coded] What one team hard-coded becomes the template's questions

*From one service to a template*

| In the permits service | In the template | Guard rail |
| --- | --- | --- |
| `SERVICE = "permits-rag"` | service_name | required |
| `TEAM = "T01"` | team | required |
| `LEVEL = "Restricted"` | classification | three choices |
| `MODEL = "ksa-general-m"` | model_alias | must be allowed for the level |
| `python eval.py`, by hand | eval_gate, eval_min_score | on by default, and 0.80 or more |

#### [day4#validator] A Restricted team picks an external model

*The template's model question*

```yaml
# file: copier.yml
model_alias:
  type: str
  choices: [ext-frontier-l, ksa-general-m, own-open-s]
  default: ksa-general-m
  validator: >-
    {% set hosting = {'ext-frontier-l': 'external', ...} %}
    {% if hosting[model_alias] not in ok[classification] %}
    {{ classification }} data may not go to {{ model_alias }}{% endif %}
```

- refused: Validation error for question 'model_alias': Restricted data may not go to ext-frontier-l (external)
- when: before any code exists

#### [day4#three-gates] Its pipeline passes three gates nobody on its team wrote

*The inspections assistant, generated*

- evaluation: pass · the right passage found for 10 of 10 questions: 1.00 against 0.85
- classification: pass · Restricted data to ksa-general-m (ksa_cloud)
- tracing: pass · 2 steps recorded, no question text
- pipeline: exit code 0

#### [day4#gate-off] A team with no evaluation set may switch the gate off. On what terms?

*A team that is not ready*

- evaluation: off · switched off by the team: no evaluation set yet; due 2026-12-15
- classification: pass
- tracing: pass

- Without a reason, the template refuses.
- A register lists every gate that is off, its team and its date.

#### [day4#template-update] The gates get a fix. Which services receive it?

*After the first day*

- **Copied once.** None that started before the fix. Each goes its own way.
- **Generated, with its answers kept.** All, through `copier update`; conflicts show as a diff.

#### [day4#template-releases] Release the template like any other product

*Template releases*

- **Versions.** A change that breaks generated services is a new major version.
- **Notes.** What changed, why, and the command that brings it.
- **Window.** Services further behind are listed, with a date to update.

#### [day4#path-measures] Four numbers test a golden path

*The path in use*

| Measure | Worry when |
| --- | --- |
| New services generated from the template | fewer than most |
| Time from generation to first deployment | longer than without the template |
| Services with a gate off | a gate is off past its date |
| Services a major version behind | more with each release |

#### [day4#check-golden] Why did the reports team's service miss the new gate?

*Checkpoint*

**Question:** In March the platform adds an Arabic evaluation gate to the template. The reports team's service, generated in January, does not have it.

- A. The reports team should have read the release notes
- B. The template should have had more questions
- C. The service was treated as a one-time copy, with no update path from the template
- D. The gateway should run the evaluation

#### [day4#lab-4-1] A golden path from the permits team's service

Lab 4.1 · 25 min

Turn the permits team's retrieval service into a Copier template whose questions refuse a disallowed placement, generate the inspections assistant's service from it and run its three gates as the pipeline would.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-402/blob/main/labs/D4_1_golden_path.ipynb)

- [ ] What the permits team hard-coded (4 min)
- [ ] The template: questions with guard rails (9 min)
- [ ] Generate the inspections assistant's service and run its gates (7 min)
- [ ] A register of the gates switched off (5 min)
- [ ] ✱ Stretch: Refuse an evaluation set without Arabic

### Session 2: Fitness functions

#### [day4#s2] Fitness functions

*Session 2*

- Describe a design as data a program can read
- Write a check for a blocking evaluation gate before deployment
- Write a placement check that follows fallbacks

Course map: Day 4 of 4, session 2 of 4

#### [day4#fitness-function] A fitness function turns a sentence in a standard into a failing build

*Standards as checks*

1. **Standard** "Restricted data never leaves the Kingdom"
2. **Design as data** components, hosting, flows, levels
3. **Check** a function over the file
4. **Pipeline** exit code 1 stops the merge

#### [day4#fitness-kinds] Each check has its moment and its source

*Three checks*

| Check | Runs | Reads |
| --- | --- | --- |
| Placement of Restricted data | at each commit | the design file |
| An evaluation that can block | at each commit | the pipeline definition |
| p95 within the latency scenario | all the time | production traces |

#### [day4#design-data] Where can a Restricted photo end up, according to this file?

*A design file*

```json
// file: designs/inspections.json
{"service": "inspections_assistant", "team": "T03", "classification": "Restricted",
 "components": [
  {"id": "vision", "kind": "model", "model": "ksa-vision-x",
   "hosting": "ksa_cloud", "fallback": "vision_ext"},
  {"id": "vision_ext", "kind": "model", "model": "ext-vision-q", "hosting": "external"}],
 "flows": [{"id": "F2", "from": "inspections_assistant", "to": "vision", "level": "Restricted"}],
 "pipeline": [{"stage": "test"},
  {"stage": "evaluate", "blocking": true, "min_score": 0.8, "sets": ["en"]},
  {"stage": "deploy"}]}
```

With an external model, through the fallback.

#### [day4#fitness-results] Which of these designs would each check fail?

*Two checks, five designs*

| Design | What its file says | Evaluation gate | Placement |
| --- | --- | --- | --- |
| permits_reference | evaluates before deploying; model in the Kingdom | pass | pass |
| zoning_public | Public data to an external model | pass | pass |
| reports_triage | evaluates after deploying, without blocking | fail | pass |
| staff_assistant | an employee's leave record to an external model | pass | fail |
| inspections | Restricted photos, with an external fallback | pass | fail |

#### [day4#follow-fallback] Follow every fallback: it is where the data goes when things fail

*The placement check, step by step*

- F2: inspections_assistant → vision · Restricted
- vision: ksa-vision-x · ksa_cloud · allowed
- fallback: vision_ext · ext-vision-q · external · not allowed
- FAIL: flow F2 sends Restricted data to vision_ext (fallback of vision), hosted external

#### [day4#policy-as-code] The language of the check matters less than where it runs

*Same idea, other tools*

Policy as code is a rule written so that a program can apply it.

| Tool | Checks |
| --- | --- |
| A Python function (the lab) | design files |
| Open Policy Agent with conftest | JSON, YAML and infrastructure files, in Rego |
| Tests over infrastructure definitions | the deployed resources' code |

#### [day4#check-limits] What would pass these checks and still be wrong?

*Limits*

- A file that says "ksa_cloud" for a service deployed abroad.
- An evaluation set in the wrong language.
- A design that meets every rule and misses its scenarios.

- **So.** Checks read the file at every commit. A review asks whether file and design are right.

#### [day4#declared-deployed] Put it back, or write it into the code?

*The platform's settings*

Infrastructure as code declares settings in reviewed files. In drift, what runs differs from them.

| Platform setting | Declared | Deployed | Changed by hand |
| --- | --- | --- | --- |
| fallback of ksa-general-m | own-open-s | ext-frontier-l | in an outage, no ticket |
| reports team budget, SAR a month | 18,000 | 24,000 | emergency ticket approved |
| audit log retention, days | 365 | 90 | to free storage, no ticket |

The placement check passes on the declared file and fails on what runs.

#### [day4#revert-or-codify] Revert a hand change nobody approved; codify one that was

*The answer to the three drifts*

- **Fallback and retention: revert.** No ticket, no record of why. Apply the declared file again.
- **Reports budget: codify.** The ticket was approved. Write it into the code through a reviewed change.

In code, a second person reviews each change and checks run first.

#### [day4#check-fitness] Should the placement check fail this design?

*Checkpoint*

**Question:** The planning team's zoning assistant sends questions about published plans, classified Public, to the external model. A colleague proposes failing every design with an external model.

- A. Yes: external models are a risk whatever the data
- B. Pass it with a warning that cannot be silenced
- C. Send every external design to the board for review
- D. No: the check enforces the rule by level, and Public data may go to an external host

#### [day4#lab-4-2] Two fitness checks over designs as data

Lab 4.2 · 25 min

Write two checks over five teams' design files, one for a blocking evaluation gate and one for the placement of every classified flow, and run them as a pipeline step that fails three designs.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-402/blob/main/labs/D4_2_fitness_checks.ipynb)

- [ ] Read a design as data (4 min)
- [ ] Check 1: a blocking evaluation gate before deployment (7 min)
- [ ] Check 2: every flow is placed where its level may go (8 min)
- [ ] Run both as a pipeline step (6 min)
- [ ] ✱ Stretch: A third check: the evaluation includes Arabic

### Session 3: Structured architecture review

#### [day4#s3] Structured architecture review

*Session 3*

- Prioritise scenarios in a utility tree
- Tell risks, sensitivity points, trade-off points and non-compliance apart
- Write a review report with a verdict a team can act on

Course map: Day 4 of 4, session 3 of 4

#### [day4#atam] Review against prioritised scenarios, not against a checklist

*A structured review*

ATAM: the Architecture Tradeoff Analysis Method.

1. **Drivers** the business goals and constraints
2. **Utility tree** scenarios ranked by importance and difficulty
3. **Analysis** the design against the leading scenarios
4. **Findings** what holds and what may not
5. **Risk themes** tied to the drivers

#### [day4#atam-steps] ATAM has nine steps; the lab runs its core

*The method in full*

| Step | What happens | In the lab |
| --- | --- | --- |
| 1–3 | present the method, the drivers, the architecture | read the design file |
| 4 | identify the architectural approaches | given |
| 5–6 | build the utility tree; analyse the approaches against it | yes |
| 7–8 | stakeholders add and rank scenarios; analyse again | not run |
| 9 | present the results | the report |

#### [day4#utility-tree] Which scenarios should lead the review?

*The inspections assistant*

| Scenario | Importance | Difficulty |
| --- | --- | --- |
| Q1 · Arabic shop signs read correctly in 90% of the ministry's set | High | High |
| P1 · no photo with faces or plates processed outside the Kingdom | High | Medium |
| S1 · a leaked key contained to one client within 30 minutes | High | Medium |
| O1 · every filed report approved by its inspector | High | Low |
| L1 · a draft on the tablet within 5 s at p95 on 4G | Medium | High |

#### [day4#reading-the-tree] Analyse first what is both important and hard

*Importance against difficulty*

| Importance | Hard | Medium | Easy |
| --- | --- | --- | --- |
| High | **Q1: first** | P1, S1: next | O1: confirm quickly |
| Medium | L1: if time allows |  |  |

Tell the sponsor what was not looked at.

#### [day4#five-tags] Each finding asks the team for something different

*Five observations about one design*

| Observation | Tag | Meaning |
| --- | --- | --- |
| R02 · photos fall back to an external model | Non-compliance | breaks a written standard |
| R03 · evaluation in English only | Risk | a scenario may not be met |
| R04 · the vision call takes 3,800 of 5,000 ms | Sensitivity point | a scenario rests on one parameter |
| R05 · compressed photos: faster, cheaper, worse at small text | Trade-off point | helps one attribute, hurts another |
| R06 · the inspector approves every report | Non-risk | a decision that meets a scenario |

#### [day4#writing-a-finding] A finding names its scenario, evidence, consequence and owner

*One finding, written so a team can act*

| Field | R04, a sensitivity point |
| --- | --- |
| Scenario | L1: a draft within 5 s at p95 on 4G |
| Evidence | the vision call takes 3,800 of the 5,000 ms |
| Consequence | any slowdown of the vision call breaks L1 first |
| Action, owner | measure the call over 4G before go-live; the inspections team |

#### [day4#r01-r03] A checklist finds broken rules; a reviewer finds empty gates

*Two findings about Arabic*

- **R01 · non-compliance.** The vision model was not admitted: no Arabic evidence.
- **R03 · risk.** A gate exists and blocks. It runs on English; the signs are Arabic. Only someone who read Q1 sees it.

#### [day4#findings-become-checks] No reviewer should have to find the same thing twice

*After the review*

| Finding | Check for every design |
| --- | --- |
| R03 · evaluation in English only | the blocking stage includes an Arabic set |
| R10 · one key for two clients | each client has its own key |
| R08 · no owner for prompt templates | every prompt template names an owner |

Judgement stays with reviewers.

#### [day4#verdict] "Not approved." What does the team need to read next?

*The board's report*

**12 findings** 2 non-compliance, 3 risks, 2 sensitivity points, 2 trade-off points, 3 non-risks

- **Q1** Arabic quality unproven: R01, R03
- **P1** photos can leave the Kingdom: R02
- **S1** one key for two clients: R10
- **M1** no owner for prompt templates: R08

#### [day4#check-review] How should the board tag this observation?

*Checkpoint*

**Question:** "A 10% sample review of approved reports is the only check that inspectors' approvals are real." The oversight scenario requires every filed report to carry an approval.

- A. Non-compliance
- B. A sensitivity point: whether approvals mean anything rests on that one rate
- C. A non-risk, since every report is approved
- D. A trade-off point

#### [day4#lab-4-3] A structured review of the inspections assistant's design

Lab 4.3 · 25 min

Review the inspections team's design: order its scenarios in a utility tree, tag twelve observations, group the risks into themes and write the report with its verdict.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-402/blob/main/labs/D4_3_review.ipynb)

- [ ] The utility tree: which scenarios lead (6 min)
- [ ] Tag the twelve observations (8 min)
- [ ] Risk themes, tied to scenarios (5 min)
- [ ] The review report and its verdict (6 min)
- [ ] ✱ Stretch: Which finding becomes a fitness check?

### Session 4: Deviations and sponsors

#### [day4#s4] Deviations and sponsors

*Session 4*

- Put numbers on what a deviation breaks and what refusing it costs
- Decide a deviation with verifiable conditions, an expiry and reopen triggers
- Explain a trade-off on one page for a sponsor

Course map: Day 4 of 4, session 4 of 4

#### [day4#deviation] A deviation is a decision record with three more fields

*An exception to a standard*

- **Conditions.** Each with a number a reviewer can check.
- **Residual risk.** What is left once the conditions hold, in numbers, and who accepts it.
- **Expiry.** A date, and the events that reopen it sooner.

#### [day4#request-numbers] The request names no cost. What does each answer cost?

*Inspection photos to a model abroad*

- **SAR 96,000** a month of inspector time if refused: 800 hours
- **5,445** Restricted photos a month abroad if approved as asked
- **about 90** a month abroad if a detector on the tablet holds back the rest

#### [day4#residual-range] How sure is "about 90 photos a month"?

*Two misses in 121 photos*

A 95% range holds the values that the sample leaves plausible.

| Sample | Miss rate | 95% range | Photos abroad a month |
| --- | --- | --- | --- |
| 2 of 121 Restricted photos | 1.7% | 0.5% to 5.8% | about 25 to 320 |
| 17 of 1,000, if the rate holds | 1.7% | 1.1% to 2.7% | about 60 to 150 |

The data owner has to accept the range, not the 90.

#### [day4#three-options] Which answer would you give the inspections team?

*Three answers*

| Answer | Gives | Costs |
| --- | --- | --- |
| Refuse | the rule kept whole | SAR 96,000 a month |
| Approve as asked | drafts for every photo | 5,445 Restricted photos a month abroad, for twelve months |
| Approve with conditions, until 31 March 2027 | drafts for about 65% of photos | about 90 a month abroad |

The board approves with conditions, if the data owner accepts the range.

#### [day4#verifiable-conditions] In March, how would anyone know that each condition was met?

*Writing the conditions*

| As first written | As approved |
| --- | --- |
| The detector runs on every photo | The gateway refuses a photo without a detector verdict |
| Misses are monitored | Miss rate measured on 1,000 labelled photos within 30 days; above 3% reopens the deviation |
| Data is handled carefully abroad | Provider's terms: no retention, no training on prompts, checked before use |

#### [day4#sponsor-page] The decision first, the trade-off in numbers, and an end date

*One page for a sponsor*

- The recommendation in the first sentence.
- What it gives and risks, in hours, riyals and photos.
- What she is asked to accept, by name, and when it ends.

- **Left out on purpose.** Gateway, fallback, p95, fitness check.

#### [day4#deviation-policy] Which of these four calls should the gateway let through?

*The deviation, written as a policy*

| Key | Photo | Date | Gateway |
| --- | --- | --- | --- |
| inspections | passed by the detector | December 2026 | 200 |
| inspections | flagged | December 2026 | 403 |
| another team | passed by the detector | December 2026 | 403 |
| inspections | passed by the detector | 1 April 2027 | 403, expired |

#### [day4#deviation-register] Keep every deviation in one register

*Deviations as a set*

| Id | Standard | Team | Expires | Status |
| --- | --- | --- | --- | --- |
| DR-2026-07 | P-01, photos | inspections | 2027-03-31 | conditions being met |

- Reviewed monthly: past its date, close it or decide again.
- Several deviations from one standard: the standard may need to change.

#### [day4#capstone-choice] Choose one of three services; all run on the platform

*Your capstone*

- **Citizen reports.** 95,000 reports a month, routing and replies.
- **Call summaries.** 40,000 calls a month.
- **Staff policies.** 6,000 questions a month.

#### [day4#check-deviation] What is missing from this approval?

*Checkpoint*

**Question:** "DR-2026-07: approved. The inspections team may send clean photos to ext-vision-q. Owner: the inspections team lead. Conditions: the detector runs on every photo; flagged photos stay on the manual path."

- A. An expiry, and the events that would bring it back to the board
- B. An owner for the conditions
- C. Any conditions at all
- D. The scope of what is allowed

#### [day4#lab-4-4] A deviation request, decided and explained on one page

Lab 4.4 · 25 min

Measure the inspections team's request to send photos to an external vision model, decide it with conditions and an expiry, write the sponsor's one page and choose your capstone service.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-402/blob/main/labs/D4_4_deviation.ipynb)

- [ ] What the request breaks, and what refusing costs (6 min)
- [ ] Decide, with conditions, an expiry and what reopens it (7 min)
- [ ] One page for the sponsor (7 min)
- [ ] Choose your capstone service (5 min)
- [ ] ✱ Stretch: The deviation as a gateway policy that expires

#### [day4#wrap-up] Three things to keep

*Day 4*

- **Paths, not documents.** A template with gates is a standard teams follow.
- **Checks and reviews.** Checks read the file at every commit; a review asks whether the design is right.
- **Bounded exceptions.** Conditions, a residual risk someone accepts, and a date it ends.

#### [day4#next] Next: build your service's architecture and defend it before the panel

*Capstone day*

- Start a public repository from `labs/capstone/README.md`; commit early.
- Bring a peer's design to review: 15% of the rubric.
- Expect the panel to change one classification level or the forecast.
