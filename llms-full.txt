---
course: "AI Solution Architecture and Platform Design"
code: "AE-402"
version: "2027.4.0"
scope: "course"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ae-402/"
---

# AI Solution Architecture and Platform Design

Turn requirements into tested scenarios, costed options and recorded decisions, then design the shared AI platform many teams build on

Participants practise the architect's loop on AI systems and apply it to the shared platform many teams build on. For a fictional ministry of municipal services with nine product teams and data at three classification levels, they turn requirements into measurable scenarios, draw views as code, cost three options including a non-generative one, keep a decision log, design a model catalogue, gateway, tenancy model, golden paths and a topology that survives a failed site inside the placement rule, enforce a reference design with fitness checks, and review a peer's architecture. Serving optimisation is left to AE-401, the running cost of models and its attribution to AE-312, and the reliability engineering of running services to AE-403.

- **Audience:** Specialists. Engineers who have completed the level 300 core or can show equivalent work: a production AI system they built, operated and can defend.
- **Prerequisites:** AE-305 Operating Machine Learning and Language Model Systems; AE-308 Securing Language Model and Agent Applications; AE-311 Shaping the Build: Product Sense and Delivery Practice; AE-312 AI Cost Engineering and Model Routing; AE-403 Reliability Engineering for AI Services; Has built and deployed at least one AI service that other people used; Reads a cloud usage export or bill; Can name the four national data classification levels
- **Case study:** A national ministry of municipal services: The case organisation is a fictional national ministry of municipal services whose nine product teams build on its shared AI platform, with data at three classification levels. Participants architect its building-permits assistant (scenarios, classified flows, views as code, three costed options and a decision log), then design the platform itself: a demand matrix, model admission, a gateway that refuses Restricted data to an external model, tenancy, a topology that survives a failed site, a golden path, fitness checks and a structured review of the inspections team's design. All data is synthetic and generated with a fixed seed.

## Outcomes

- LO1 (Applied): Prepare quality-attribute scenarios with measurable targets for answer quality, latency, cost, privacy and human oversight, given the case brief, three interview notes and the data inventory
- LO2 (Performance): Design an end-to-end architecture with context, container and data-flow views and a per-request latency and cost budget, given the scenario sheet and the classification of each data flow
- LO3 (Performance): Evaluate at least three solution options, including a non-generative baseline, and record the resulting decisions, given weighted criteria, a three-year volume forecast and price ranges
- LO4 (Performance): Design a shared AI platform covering model admission, gateway, tenancy, golden paths and resilience across sites, given nine teams, three classification levels, synthetic usage logs and a year of outages
- LO5 (Performance): Design a reference architecture with fitness functions that check conformance automatically, given a recurring pattern: retrieval over classified documents
- LO6 (Performance): Review a peer's architecture with a structured trade-off method and decide on a requested deviation, given a peer design, the reference designs and a deviation request

## Day 1: From requirements to architecture

Drivers, scenarios with numbers, classified flows and views as code for the permits assistant

#### [day1#title] From requirements to architecture

*SDAIA Academy · AI Solution Architecture and Platform Design*

Day 1: Drivers, scenarios with numbers, classified flows and views as code for the permits assistant

AI Engineering Track · 4 teaching days + capstone day · 4 sessions · 4 labs · AE-402

#### [day1#agenda] From requirements to architecture

*Today*

- **Session 1 · The architect's loop for AI systems**: The loop an architect runs on an AI system, starting from drivers, constraints and the people who hold them
- **Session 2 · Quality attributes with numbers**: Quality-attribute scenarios with a measure a reviewer can compute, answer quality and oversight included
- **Session 3 · Regulation as a design constraint**: Classification levels and transfer rules as inputs that decide where each data flow may be processed
- **Session 4 · Views as code**: Context and container views generated from one model, and one request budgeted for latency and cost

#### [day1#course-map] The course at a glance

*AI Solution Architecture and Platform Design*

#### [day1#setup-check] Every lab runs on a laptop processor or in Colab, with no key

*Before Session 1*

```bash
# file: labs/
uv sync
uv run prepare_data.py
uv run jupyter lab
```

In Colab, the first cell of each notebook clones the course and installs what is missing.

- The data is synthetic and already in `labs/data/`; the generator rebuilds the same files.
- No model is downloaded. Where a lab needs a model, a scripted stand-in answers, labelled as such.
- Each lab starts from supplied reference files: missing a lab never blocks the next one.

### Session 1: The architect's loop for AI systems

#### [day1#s1] The architect's loop for AI systems

*Session 1*

- Describe the architect's loop and where an AI system adds steps to it
- Separate drivers, constraints, concerns and assumptions in a brief
- Name the stakeholder who owns each concern

Course map: Day 1 of 4, session 1 of 4

#### [day1#course-assumes] Five ideas this course uses from its first hour

*A refresher*

- A token is a piece of text that a model reads as one unit; prices and limits count tokens.
- The p95 of a set of times: 95 in every 100 are at or under it.
- Retrieval finds the passages a question needs and puts them in the prompt. Embeddings, lists of numbers that stand for meaning, help to find them.
- An AI gateway is the one service that every model call passes through; it holds the keys and the limits.
- A classification level says how much harm disclosing the data would do. From lowest to highest: Public, Restricted, Secret, Top Secret.

#### [day1#architects-loop] An architect's work is a loop, not a line

*How an architect works*

1. **1 · Drivers** the goals the system exists for, and their limits
2. **2 · Scenarios** requirements with a number to test
3. **3 · Options** three, costed
4. **4 · Decisions** written, with when to reopen them
5. **5 · Review** tested against the scenarios

Views are drawn all along. A review that finds a failed scenario sends you back to step 3.

#### [day1#what-ai-adds] What changes for the architect when the system uses AI?

*What is different*

A quality attribute is how well a system works, not what it does: speed, security, availability. AI adds four.

- **Answer quality.** Correctness varies by question type, language and model version.
- **Cost per request.** Tokens make cost a function of each prompt, not of a server count.
- **Data in prompts.** Every prompt sends data to wherever the model runs.
- **Human oversight.** Some answers must go to a person, by design.

> **What goes wrong.** Teams discover these four after launch, through a complaint, a bill or a data protection officer.

#### [day1#the-ministry] One ministry, nine product teams, one shared platform

*The case study*

- **9** product teams on the shared AI platform
- **3** classification levels in use: Public, Restricted, Secret
- **38,000** building-permit applications a year

A national ministry of municipal services, the case organisation: fictional, with synthetic data. Days 1 and 2 architect the **permits assistant**, which answers building-permit questions; Days 3 and 4 design the **platform** itself.

#### [day1#four-kinds] Four statements from the interviews. What do you do with each?

*Sorting what people say*

| Somebody said | Kind | What you do with it |
| --- | --- | --- |
| Bring returns for missing documents from 34% to under 15% | **Driver**: a goal | Turn it into a measure |
| Use the portal's national single sign-on | **Constraint**: a decision already taken | Obey it; record its owner |
| No wrong requirement told to a citizen | **Concern**: somebody's worry | Answer it with a scenario |
| Engineering offices will use it if it answers within seconds | **Assumption**: believed, not checked | Test it before relying on it |

#### [day1#stakeholders] A concern without an owner is never closed

*Stakeholders*

| Concern | Owner |
| --- | --- |
| No wrong requirement told to a citizen | Sponsor |
| The assistant must never sound as if it approves | Inspectors |
| Know it is an assistant; reach a person | Applicants |
| Logs must not be used to rank performance | Permit staff |
| Traffic doubles after a fee change | Permits team |

- **The owner signs the scenario.** The inspectors' concern becomes a scenario with a target, and the inspectors agree that target. That closes the concern.

#### [day1#said-once] The constraint that matters most was said once, in passing

*One remark in an interview*

**Data protection officer:** Applicant files hold national identity numbers, deeds and site plans. They are Restricted, and they do not leave the Kingdom: not for storage, not for processing, not for a quick look by a model.

- **Ruled out.** An external service that reads scanned deeds; an external model with applicant context; logs to an external dashboard.
- **Still open.** A model hosted in the Kingdom; external embeddings of the published code.

#### [day1#deliverables] Every lab produces a piece of an architecture a panel can test

*The course in one ladder*

1. **Scenarios**: with numbers (Day 1)
2. **Views**: as code (Day 1)
3. **Options**: and decisions (Day 2)
4. **Platform**: a working slice (Day 3)
5. **Checks**: and review (Day 4)

#### [day1#check-constraint] Which statement is a constraint?

*Checkpoint*

**Question:** Four sentences from the permits-assistant notes. Which one is a constraint the design must obey?

- A. Cut the median permit cycle from 21 to 10 days
- B. The permits system offers a read interface only this year
- C. Inspectors fear the assistant will sound as if it approves
- D. Most questions are about the same 40 topics

#### [day1#lab-1-1] Drivers, constraints and stakeholders

Lab 1.1 · 25 min

Sort twenty statements from the permits-assistant brief and three interview notes into drivers, constraints, concerns and assumptions, name each concern's owner, and find the constraint said once that rules out three designs.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-402/blob/main/labs/D1_1_drivers.ipynb)

- [ ] Read the brief and the three notes (5 min)
- [ ] Sort twenty statements (8 min)
- [ ] Name the owner of each concern (5 min)
- [ ] The hidden constraint and what it rules out (7 min)
- [ ] ✱ Stretch: Write two statements the notes are missing

### Session 2: Quality attributes with numbers

#### [day1#s2] Quality attributes with numbers

*Session 2*

- Write a scenario with its six parts and a measurable response
- Express answer quality, privacy and human oversight as targets
- Test a scenario against measurements

Course map: Day 1 of 4, session 2 of 4

#### [day1#ai-attributes] Five attributes carry most of the risk. What would you count for each?

*The permits assistant*

- **Answer quality.** Share of correct answers, per question type and language
- **Latency.** A percentile of the end-to-end time
- **Cost.** Riyals per answer, from tokens and the price card
- **Privacy.** Answers that expose another person's data
- **Human oversight.** Cases that must reach a person, and do
- **And the classics.** Availability, security, ease of change stay

#### [day1#six-parts] A scenario says one thing in six parts

*One scenario*

1. **Source** an engineering office
2. **Stimulus** asks any question
3. **Environment** a normal working day
4. **Artefact** the permits assistant, through the gateway
5. **Response** a complete answer
6. **Measure** p95 ≤ 4,000 ms

> **Testable.** The response measure names a metric that is recorded, a statistic and a target.

#### [day1#vague-to-measure] "Fast, accurate and available": finish the sentence

*From the brief*

| The brief says | The scenario measures | Who measures it |
| --- | --- | --- |
| fast | p95 of end-to-end latency ≤ 4,000 ms on a normal day | gateway logs |
| accurate | share of correct answers to requirements questions ≥ 0.90 | reviewers, on a sample |
| available at all times | share of working-hours requests accepted ≥ 0.995 over a month | the platform team |

> **What goes wrong.** A target nobody measures. The pilot never recorded availability, so the platform team owes a measurement.

#### [day1#quality-by-type] Measure answer quality per question type, on a reviewed sample

*Answer quality is a number*

- A reviewer marks each pilot answer correct or not, against the building code.
- The scenario names the slice: requirements questions, 197 of the 400.
- Fee questions are 26 of the 400: too few to claim anything about them yet.

**0.92** correct on requirements questions in the pilot; target 0.90

#### [day1#oversight-number] Human oversight becomes the share of cases that reach a person

*One question from the pilot*

- applicant: Will my extension be approved if I move the stairs?
- rule: approval question: only an inspector decides
- answer: I cannot approve designs. An inspector can review it; shall I book a hand-over?

**46 of 53** approval questions offered a person in the pilot

> **Target 0.99.** The pilot reaches 0.87: it fails.

#### [day1#privacy-sum] One pilot answer in 400 showed another applicant's file. Pass or fail?

*Pilot request P0288*

- As a mean, the leak rate is 0.0025. It looks like success.
- As a count with a target of zero, it fails, as it should.
- One leaked deed is a reportable incident, not a rate. **For privacy, count: a mean hides the one that matters.**

#### [day1#pilot-results] The pilot against the whole scenario sheet

*400 pilot requests*

| Scenario | Measure | Pilot | Result |
| --- | --- | --- | --- |
| Q1 answer quality | mean correct, requirements ≥ 0.90 | 0.919 | passes |
| Q4 privacy | leaks = 0 | 1 | fails |
| Q5 oversight | approval questions offered a person ≥ 0.99 | 0.868 | fails |
| Q3 cost | mean ≤ SAR 0.05 per answer | 0.022 | passes |
| Q2 latency | p95 ≤ 4,000 ms | 4,866 | fails |

Three of five fail. Any later design can be tested the same way.

#### [day1#check-scenario] Which scenario can a reviewer test?

*Checkpoint*

**Question:** Four drafts for the inspectors' concern. Which one can be tested against pilot data?

- A. The permits assistant never sounds as if it approves a design
- B. At least 99% of all answers offer a person
- C. At least 99% of approval questions get an offer of a person
- D. The prompt tells the model that only inspectors approve

#### [day1#lab-1-2] Five measurable scenarios

Lab 1.2 · 25 min

Rewrite the brief's vague targets, write five scenarios for answer quality, latency, cost, privacy and human oversight, and test each against 400 pilot requests.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-402/blob/main/labs/D1_2_scenarios.ipynb)

- [ ] The six parts of a scenario (4 min)
- [ ] Fix the brief's three vague targets (6 min)
- [ ] Write five scenarios, answer quality and oversight included (8 min)
- [ ] Test them on the pilot measurements (7 min)
- [ ] ✱ Stretch: A scenario for the fee-change peak

### Session 3: Regulation as a design constraint

#### [day1#s3] Regulation as a design constraint

*Session 3*

- Classify a data flow by the highest level it carries
- Derive placement constraints from classification and transfer rules
- Find the flows a design must change

Course map: Day 1 of 4, session 3 of 4

#### [day1#four-levels] Four levels, set by the impact of unauthorised disclosure

*National data classification*

| Level | Impact of disclosure | In the ministry |
| --- | --- | --- |
| Top Secret | high | none in this case |
| Secret | medium | tender documents, land disputes, state land surveys |
| Restricted | low | applicant files, status records, conversation logs |
| Public | none | the published building code, fee schedule, zoning maps |

#### [day1#three-principles] Three principles of the policy that shape a design

*National data classification*

- **Open by default.** Data is accessible unless its nature or sensitivity requires more protection.
- **Highest level.** A dataset that combines levels takes the highest of them. A prompt is such a dataset.
- **Timely.** Data is classified when created or received, so a new log needs a level on day one.

#### [day1#transfer-rules] Transfer abroad is a regulated path, not a hosting preference

*Personal data outside the Kingdom*

- **Adequacy.** The competent authority publishes the countries and organisations that give an appropriate level of protection.
- **Safeguards.** Otherwise, in set cases: standard contractual clauses, binding common rules or an accreditation certificate.
- **Onward transfer.** The Law still applies when data moves on from the first recipient.

> **For the architecture.** Each flow that could leave the Kingdom names its path, or does not leave.

#### [day1#placement-rule] Where may each level be processed?

*The ministry's own rule*

| Level | Ministry data centre | Cloud region in the Kingdom | External service |
| --- | --- | --- | --- |
| Public | yes | yes | yes |
| Restricted | yes | yes | no |
| Secret | yes | no | no |

This placement rule is platform policy P-01: the case's own, stricter by choice than the minimum the national texts set.

#### [day1#prompt-is-a-flow] Where may this prompt go?

*One applicant's question*

- question: Which documents are still missing from my application?
- retrieved: clause 4.2 of the published code (Public)
- status read: application record with identity number (Restricted)
- prompt level: Restricted: the highest of its parts
- placement: the ministry or a cloud region in the Kingdom only

A prompt is a data flow. It takes the level of what it holds.

#### [day1#three-violations] Three of the fourteen flows break a rule. Which rule?

*The permits assistant's flows*

| Flow | Carries | Goes to | Breaks |
| --- | --- | --- | --- |
| F07 | scanned deeds and site plans | external text recognition | applicant files stay in the Kingdom |
| F09 | conversation logs | external analytics | logs are personal data |
| F14 | unpublished draft circulars | external summary model | an unchecked assumption: "regulation documents may go anywhere" |

> **Allowed, and worth saying so.** F04 sends the published code to an external embedding model.

#### [day1#ethics-inputs] Ethics principles enter the design as scenarios, not as a final check

*Responsible AI from the start*

- **Privacy and security.** Q4: no answer shows another applicant's file.
- **Transparency and explainability.** Citizens know it is an assistant; answers cite the clause.
- **Accountability and responsibility.** Q5: approvals stay with an inspector, by measure.

#### [day1#check-flow-level] Where may this flow go?

*Checkpoint*

**Question:** A missing-documents check sends the published building code, an applicant's form with identity number and a site plan to a model. Under the ministry's rule, where may the model run?

- A. In the ministry or in a cloud region in the Kingdom
- B. Anywhere, since most of the prompt is the published code
- C. Only in the ministry's own data centre
- D. Anywhere, once the identity number is masked

#### [day1#lab-1-3] Classified flows and placement

Lab 1.3 · 25 min

Complete the data inventory, give each of the permits assistant's fourteen flows its level, derive where it may be processed, and find the three flows that break the ministry's placement rule.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-402/blob/main/labs/D1_3_data_flows.ipynb)

- [ ] Fill the three blank levels (5 min)
- [ ] The level of each flow (6 min)
- [ ] Where each flow may go (6 min)
- [ ] The violations and what each breaks (8 min)
- [ ] ✱ Stretch: Redesign the violating flows

### Session 4: Views as code

#### [day1#s4] Views as code

*Session 4*

- Generate context and container views from a model as code
- Show hosting and classification on the views
- Budget one request's latency and cost against the scenarios

Course map: Day 1 of 4, session 4 of 4

#### [day1#c4-levels] Each view answers one question for one audience

*Views*

- **Context.** The context view: who and what does the system talk to? Sponsors read this.
- **Container.** The container view: which parts run, where, and how do they talk? Architects and security.
- **Data flow.** Which data, at which level, goes where? The data protection officer.
- **Request trace.** One request through every hop, with time and cost.

#### [day1#permits-assistant-context] In the context view, the permits assistant is one box

*The permits assistant's context*

1. **Applicant** citizen or office
2. **Permits assistant** on the shared AI platform
3. **Permits system** status, read only

- **National single sign-on.** signs the applicant in
- **Contact centre.** takes hand-overs
- **Inspector.** reviews and approves

#### [day1#views-as-code] Write one model file and generate every view from it

*Views as code*

```text
# file: views/containers.mmd
flowchart LR
  subgraph permits_assistant["Permits assistant"]
    gateway["Platform gateway<br/>hosting: ministry"]
    answer_model["Answer model<br/>hosting: ksa_cloud"]
  end
  gateway -->|routes by classification| answer_model
```

- The model file holds elements and relations.
- A change of hosting is a difference that a reviewer sees in the pull request.
- A check can read the same file: Day 4 does.

#### [day1#hosting-on-boxes] Write hosting on every box, so placement can be read off the view

*The container view*

| Container | Technology | Hosting |
| --- | --- | --- |
| Permits-assistant service | Python | ministry |
| Platform gateway | AI gateway | ministry |
| Regulations index | vector and keyword index | ministry |
| Reranker: puts the best clauses first | small scoring model | ministry |
| Answer model | ksa-general-m | ksa_cloud |
| Log store | object store, 90-day expiry | ministry |

No box breaks the rule: only the answer model leaves the ministry, for a cloud region in the Kingdom.

#### [day1#request-hops] Where does the time of a request go?

*One request traced*

| Item | Value |
| --- | --- |
| Portal, sign-on, gateway | 160 ms |
| Status read | 400 ms |
| Retrieval | 180 ms |
| Reranker | 650 ms |
| Answer model | 2,900 ms |

p95 per hop, from the supplied hop measurements (synthetic). The log write is off the user's path.

#### [day1#budget-result] Does one request fit its time and its cost?

*The budget*

Targets: 4,000 ms at p95 and SAR 0.05 a request.

- **4,290 ms** sum of the hops' p95s: 290 ms over
- **SAR 0.025** from tokens and the price card: half the budget
- **3,640 ms** without the reranker, for status questions

#### [day1#sum-is-bound] The hops add up to 4,290 ms; the pilot measured 4,866. Why?

*Reading a budget*

- Slow tails rarely meet in one request, so the sum usually overstates. It is an estimate, not a guarantee.
- Retries and queues add time that no single hop shows. Here they pushed the total above the sum.
- Budget per hop to find where to cut; measure end to end to know you are done.

> **What goes wrong.** A budget built from medians. It fits on paper, and half the users wait longer.

#### [day1#check-budget] Which change can bring the permits assistant under 4,000 ms?

*Checkpoint*

**Question:** The sum of p95s is 4,290 ms: model 2,900, reranker 650, status read 400, the rest 340. Which single change most likely brings the p95 under 4,000 ms without a new model?

- A. Write the conversation log faster
- B. Tune the index for a faster median query
- C. Add a second gateway check before the model
- D. Skip reranking for status questions and send fewer clauses

#### [day1#lab-1-4] Views as code and a request budget

Lab 1.4 · 25 min

Generate the permits assistant's context and container views as Mermaid from one model file, then trace a request through eight hops and add up its latency and cost against the scenarios.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-402/blob/main/labs/D1_4_views_budget.ipynb)

- [ ] Read the model of the permits assistant (3 min)
- [ ] The context view as Mermaid (7 min)
- [ ] The container view, with hosting on every box (7 min)
- [ ] One request end to end: latency and cost (8 min)
- [ ] ✱ Stretch: Cut the request to fit 4,000 ms

#### [day1#wrap-up] Three things to keep

*Day 1*

- **Sort before you design.** Constraints said once rule out designs; find them first.
- **Numbers make scenarios testable.** A metric, a statistic and a target, owned by the stakeholder.
- **Classification decides placement.** Every flow has a level, and every box shows where it runs.

#### [day1#next] Tomorrow: three options, their cost over three years, and the decisions

*Day 2*

- Keep `artifacts/D1_2/scenarios.json` and `artifacts/D1_4/architecture.md`: the capstone reuses their shape.
- Read the three-year forecast in `labs/data/options/` once before the first session.
- Bring one decision from your own work that nobody wrote down.

## Day 2: Options and decisions

Patterns, three options costed over three years, lock-in and a decision log

#### [day2#title] Options and decisions

*SDAIA Academy · AI Solution Architecture and Platform Design*

Day 2: Patterns, three options costed over three years, lock-in and a decision log

AI Engineering Track · 4 teaching days + capstone day · 4 sessions · 4 labs · AE-402

#### [day2#agenda] Options and decisions

*Today*

- **Session 1 · Patterns and when each fits**: Six architecture patterns for AI needs, and the fit questions that choose between them
- **Session 2 · Three-year cost of ownership**: Every line the ministry pays for three years, the team and the cost to leave included, and the assumptions the ranking depends on
- **Session 3 · Lock-in and exit**: Where lock-in sits, what leaving costs, how weights mislead, and contract terms that keep the exit open
- **Session 4 · Decision records**: Decision records with both kinds of consequence and a trigger that says when to reopen them

#### [day2#review-day1] Which finding of Day 1 changes the options you may draw today?

*Review of Day 1*

**Question:** Day 1 produced a scenario sheet, fourteen classified flows and a request budget. Which finding most limits today's options for the permits assistant's answer model?

- A. The request costs SAR 0.025, half of its cost target
- B. The reranker takes 650 ms of the p95
- C. Prompts with applicant context are Restricted and stay in the Kingdom
- D. One pilot answer showed another applicant's file

### Session 1: Patterns and when each fits

#### [day2#s1] Patterns and when each fits

*Session 1*

- Match a need to a pattern with fit questions
- Test a non-generative baseline on the same data as a generative one
- Explain when a classical model serves a need better

Course map: Day 2 of 4, session 1 of 4

#### [day2#six-patterns] Six needs at the ministry, six patterns

*Patterns*

| A need at the ministry | Pattern | Fits when |
| --- | --- | --- |
| permit questions from the code | Retrieval | answers come from changing documents, with a citation |
| pre-check of a submission | Agent: a model that picks its own next step | the order of the steps depends on results |
| standard inspection letters | Fine-tuning: training a model further on your examples | a stable output form, high volume, thousands of examples |
| routing citizen reports | Classical model | a label from a fixed list, labelled data, speed |
| nightly backlog summaries | Batch | many records, an answer in hours |
| status-change notices | Event-driven: a change in one system starts work in another | something must happen when a record changes |

#### [day2#fit-questions] Five questions choose the pattern before anyone names a model

*Choosing by questions, not habit*

1. **What is the output?** A label, a cited answer, a document, an action.
2. **Are there labelled examples?** Thousands change the options.
3. **Who is waiting?** A person in seconds, a process in minutes, nobody until morning.
4. **How many steps,** and does each depend on the last?
5. **How does the data change?** Stable, weekly, live.

#### [day2#knowledge-or-form] Retrieval brings knowledge; fine-tuning shapes form

*A common confusion*

- **Retrieval.** The building code changes with each circular. Retrieval reads today's version and cites it. An update means re-indexing, not retraining.
- **Fine-tuning.** Inspection letters follow one house style. 9,000 approved letters can teach the form; facts still come from the inspector's notes.

> **What goes wrong.** A model tuned on the code to "know" it is wrong after the next circular, and nobody can see where.

#### [day2#agent-when] Choose an agent only when the next step depends on the last result

*One pre-check*

- task: pre-check submission 2027-114 for missing documents
- step 1: read the forms: building type is a commercial extension
- step 2: so query the permits system for the fire-safety approval
- result: approval missing
- output: two documents missing, with the clauses that require them

#### [day2#nobody-waiting] Some work has nobody waiting for it

*Off the user's path*

- **Batch.** Thirty district summaries a night: run them together at off-peak capacity and retry failures. Nobody sees a latency.
- **Event-driven.** A status change publishes an event; a notifier reacts. 40,000 notices a month, and no applicant has to ask.

A notice can replace a status call: the sponsor's goal of fewer calls can be met by an event, not by a chat.

#### [day2#integration] APIs for questions, events for changes

*Integration*

| Interface | The permits assistant uses it for | Design rule |
| --- | --- | --- |
| Read API of the permits system | status of one application | read only; timeouts and a hand-over |
| Status-change events | notices to applicants | an event can arrive twice, so sending is idempotent: a repeat changes nothing |
| Gateway API (OpenAI-compatible) | every model call | one door for credentials, quotas and audit |

#### [day2#classifier-wins] Routing reports: a small classifier against a generative model

*Two designs, the same 600 test reports*

| Design | Mean latency | SAR a month, 95,000 reports | Accuracy |
| --- | --- | --- | --- |
| Classifier on groups of 2 to 4 letters | 0.1 ms | 0 | 0.938 |
| Generative model (recorded) | 1,340 ms | 156 | 0.908 |

The classifier trains in seconds on a laptop processor, and it is right more often in Arabic too: 0.951 against 0.903.

#### [day2#always-a-baseline] Cost one option without a generative model, every time

*In every options paper*

- This baseline shows what the generative model must beat, in quality and in cost.
- It still answers when the model is down or over budget.
- Sometimes it wins outright, as for report routing.
- When it loses, say on what: for the permits assistant, it answers 70% of questions against 92%.

#### [day2#check-pattern] Which pattern for the street-light reports?

*Checkpoint*

**Question:** The reports team wants each report routed to one of six departments, within seconds, at 95,000 reports a month, with 24,000 labelled reports from last year. Which design do you cost first?

- A. A classifier trained on the labelled reports
- B. Retrieval over past reports, then a generated answer
- C. An agent that reads the report and calls department tools
- D. The strongest generative model, with a routing prompt

#### [day2#lab-2-1] Patterns and a non-generative baseline

Lab 2.1 · 25 min

Match six case needs to patterns, train a classifier on 2,400 citizen reports on a laptop processor and compare it with a recorded generative run on the same 600 test reports.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-402/blob/main/labs/D2_1_patterns.ipynb)

- [ ] Six patterns, six fit questions (4 min)
- [ ] Match six needs to patterns (6 min)
- [ ] Train a classifier on 2,400 reports (8 min)
- [ ] Compare it with the recorded generative run (7 min)
- [ ] ✱ Stretch: Errors by language

### Session 2: Three-year cost of ownership

#### [day2#s2] Three-year cost of ownership

*Session 2*

- Build a three-year cost model with build, run, people, usage, unanswered work and exit
- Compare options per answered question and by where the money goes
- Test the ranking against volume, staffing and token price

Course map: Day 2 of 4, session 2 of 4

#### [day2#three-options] Three options, one of them without a generative model

*The permits assistant's options*

- **O1 · Hosted in the Kingdom.** A model in a cloud region of the Kingdom, paid per token. Answers 92% of questions.
- **O2 · Ministry-hosted.** An open-weight model, whose weights can be downloaded and run, on the ministry's own servers. Answers 92%.
- **O3 · Non-generative.** Guided search and a document checklist. Answers 70%.

Prices are the case's synthetic ranges, not vendor prices.

#### [day2#cost-lines] Six lines make a three-year cost; the token bill is only one of them

*Three years of cost*

| Line | What it holds | Moves with |
| --- | --- | --- |
| Build | first year only | scope |
| Run | platform fees, support contracts | time |
| People | the team that operates and changes it | the option's skills, and the market |
| Usage | tokens, or servers sized for the peak month | volume and price |
| Unanswered work | questions not answered become calls | volume, and the share answered |
| Exit | the cost to leave at the end of the period | what ties you in: Session 3 |

Together they are the option's total cost of ownership.

#### [day2#base-result] Which option costs least?

*SAR million over three years, base forecast*

| Line | O1 hosted in the Kingdom | O2 ministry-hosted | O3 non-generative |
| --- | --- | --- | --- |
| Build and run | 1.26 | 1.58 | 1.55 |
| Usage | 0.21 | 0.60 | 0 |
| People | 2.52 | 3.15 | 1.89 |
| Unanswered work | 2.26 | 2.26 | 8.48 |
| Exit | 0.54 | 0.32 | 0.36 |
| **Total** | **6.79** | 7.91 | 12.28 |

O1's team costs twelve times its tokens, and leaving it costs more than all its tokens. Per answered question: SAR 1.18, 1.37 and 2.79.

#### [day2#tornado] Which assumption moves O1's total most?

*One assumption at a time*

A sensitivity analysis changes one assumption at a time and notes how far the result moves.

| Item | Value |
| --- | --- |
| Token price ×2 | +3% |
| Token price ×0.5 | -2% |
| People ×1.5 | +19% |
| Low volume forecast | -19% |
| High volume forecast | +54% |

O1's three-year total against its base of SAR 6.79 million.

#### [day2#crossover] From how many requests a month would O2 be the cheaper option?

*At double today's token price*

- **250,000** tokens against servers only
- **810,000** build, run, people, usage, unanswered work and exit

- That volume is the crossover. The high forecast passes it only in its last months.
- At today's price there is none below three million a month. So watch volume first, then price.

#### [day2#ranges-not-points] Show ranges and their sources, never one confident number

*Reading cost models*

- Every price has a source and the date it was read.
- Every volume has an owner who will defend it.
- Every option is costed with the same lines.

> **What goes wrong.** The favourite option costed in detail and the others on a napkin. Reviewers spot it from the number of lines.

#### [day2#check-tco] What should the options paper argue about?

*Checkpoint*

**Question:** In Lab 2.2, doubling the token price moves O1's three-year total by 3%, staffing at 1.5 times by 19% and the high forecast by 54%; O3 loses on unanswered calls. Where should the sponsor's meeting spend its time?

- A. Negotiating the token price
- B. Cutting the build cost of O1
- C. Choosing O3 because it is cheapest to run
- D. The volume forecast, how many questions each option answers, and the team each needs

#### [day2#lab-2-2] Three options over three years

Lab 2.2 · 25 min

Cost a hosted, a ministry-hosted and a non-generative option on a 36-month forecast with seven lines, people and exit included, then move volume, staffing and token price one at a time.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-402/blob/main/labs/D2_2_three_year_cost.ipynb)

- [ ] Read the forecast and the price ranges (3 min)
- [ ] The cost model, year by year, people and exit included (9 min)
- [ ] Three options and where their money goes (5 min)
- [ ] Sensitivity to volume, staffing and token price (8 min)
- [ ] ✱ Stretch: Break-even on the usage bill against the full cost

### Session 3: Lock-in and exit

#### [day2#s3] Lock-in and exit

*Session 3*

- Price the exit of an option from its lock-in factors
- Find the weight at which a weighted ranking flips
- Write procurement requirements a reviewer can verify

Course map: Day 2 of 4, session 3 of 4

#### [day2#where-lockin] Changing the model takes days. What takes months?

*Leaving a provider*

Lock-in is whatever makes leaving a provider slow or costly. It is rarely the model.

- **Data.** Indexes and logs in a store with no bulk export
- **Contract.** Minimum terms and early-exit fees
- **Formats.** Prompts and tools in one provider's shape
- **Evidence.** Evaluation sets kept only in a vendor console

#### [day2#exit-costs] O1 is the cheapest option overall and the dearest to leave

*Exit cost, SAR*

| Option | Exit cost |
| --- | --- |
| O1 hosted in the Kingdom | 540,000 |
| O2 ministry-hosted | 322,500 |
| O3 non-generative | 357,500 |

| Item | Value |
| --- | --- |
| Evaluation in console | 52,500 |
| Prompt formats | 70,000 |
| Early-exit fee | 167,500 |
| Vector store, no export | 250,000 |

Right: O1's four factors. Person-months at SAR 35,000 plus fees, from the case's exit factors.

#### [day2#weights-pitfalls] Weights are opinions; report how far they can move

*Weighted criteria*

- **Double counting.** Three-year cost and exit cost are both money; say so, or merge them.
- **Ordinal scores.** A 4 is not twice a 2; small score gaps are noise.
- **Hidden weights.** A criterion left out has weight zero, by decision.
- **Rank reversal.** Find the weight at which the leader changes, and print it.

#### [day2#flip-weight] O1 leads O2. How firm is that lead?

*Weighted scores, exit cost at 0.10*

- **4.20** O1's weighted score
- **4.10** O2's weighted score
- **0.13** the exit-cost weight at which O2 leads

> **A fragile ranking.** Three points more on one weight reverse it. The written decision has to say so.

#### [day2#requirements] A procurement requirement keeps the exit open only if it can be verified

*Buying the exit down*

**Weak (weak example):** The provider will make data available where possible.

**Verifiable (good example):** The provider shall export all indexed documents, their embeddings and metadata in JSON Lines or Parquet within 10 working days of a request, at no extra charge.

Test the export once a year: request it, load it into the ministry's index, re-run the evaluation set and record the time taken.

#### [day2#strangler-facade] Replace a legacy system one capability at a time

*Leaving in steps*

> **Recap.** A facade is one address in front of two systems; it decides which of them answers.

1. **Applicants** one enquiry address
2. **Facade** routes each question by its capability
3. **The permits assistant** status, fees, part of documents and setbacks
4. **Guided search** the rest, until retired

- **Route by capability:** status questions, then fees, then documents, each on its own evidence.
- **Keep the way back:** one route flipped in the facade, with no deployment.
- **Retire in steps:** a legacy part goes after four weeks without traffic, and once its rollback window has closed.

#### [day2#facade-week5] For each capability: advance, hold, roll back or retire?

*Week 5 of the move*

| Capability, share on the permits assistant | Correct, new / legacy | Hand-over, new / legacy | Decision |
| --- | --- | --- | --- |
| documents, 50% | 0.925 / 0.905 | 0.045 / 0.050 | advance |
| fees, 100% | 0.905 / 0.905 | 0.040 / 0.060 | hold |
| setbacks, 25% | 0.790 / 0.925 | 0.115 / 0.060 | roll back |
| status, 100%, legacy idle four weeks | 0.970 / 0.895 | 0.025 / 0.050 | retire the legacy part |
| appeals, 0% | none / 0.865 | none / 0.105 | wait |

200 graded answers per path. Advance when the new path is within 0.01 of the legacy one and hands over no more; roll back when it is more than 0.02 below.

#### [day2#check-lockin] Which requirement removes O1's largest exit cost?

*Checkpoint*

**Question:** O1's largest exit factor is its managed vector store with no bulk export (SAR 250,000). Which requirement removes it?

- A. The service shall expose an OpenAI-compatible interface
- B. The provider shall export the index, embeddings and metadata in JSON Lines within 10 working days
- C. The contract shall allow exit with 90 days' notice
- D. The provider shall give reasonable help on exit

#### [day2#lab-2-3] Exit cost, weights and two requirements

Lab 2.3 · 25 min

Price each option's exit, fold it into the weighted score, find the weight that flips the ranking and write two requirements that keep the exit open.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-402/blob/main/labs/D2_3_exit_cost.ipynb)

- [ ] Exit cost per option (6 min)
- [ ] The weighted score, exit cost included (6 min)
- [ ] The weight that flips the ranking (6 min)
- [ ] Two procurement requirements that keep the exit open (7 min)
- [ ] ✱ Stretch: A third requirement for the evaluation data

### Session 4: Decision records

#### [day2#s4] Decision records

*Session 4*

- Write a decision record with drivers, options and consequences both ways
- Set a review trigger someone can test
- Challenge a peer's record for what a lint cannot see

Course map: Day 2 of 4, session 4 of 4

#### [day2#why-records] Who will read today's decision, and what will they need?

*Writing decisions down*

A decision record is a short dated file: what was chosen, why, and what it costs.

- **The next architect.** Why O1, what it cost, what would change it.
- **The auditor.** Who decided, on which drivers, on which date.
- **The panel.** The capstone asks for six, dated, in the repository.

#### [day2#record-shape] Six short sections, based on MADR, a common Markdown template

*The template*

1. **Context** the question
2. **Drivers** with ids
3. **Options** two or more
4. **Outcome** and why
5. **Consequences** good and bad
6. **Review trigger** a number or a date that reopens it

#### [day2#record-one] Which line would you have been tempted to leave out?

*Decision record 1*

```markdown
<!-- file: 0001.md -->
## Decision outcome
Chosen option: "O1", because it is the cheapest over three years
(SAR 6.79 million against 7.91 and 12.28), meets S12 and goes live first.

### Consequences
- Good, because no accelerator servers to buy or operate
- Bad, because it is the dearest option to leave (SAR 540,000)
- Bad, because an exit-cost weight of 0.13 puts O2 first

## Review trigger
Reopen if monthly requests exceed 600,000 or the input price
rises above SAR 12 per million.
```

The last "Bad" line: it admits that the ranking is fragile, and the next architect needs it most.

#### [day2#triggers] A trigger fires on a measurement or a date

*Review triggers*

| Cannot fire | Can fire |
| --- | --- |
| If things change | If monthly requests exceed 600,000 |
| If the vendor raises prices | If input tokens cost more than SAR 12 per million |
| When quality drops | If Q1 falls below 0.90 on the monthly sample of 200 |
| Revisit periodically | On 2027-12-31 |

#### [day2#the-log] Six records make a log when they share an index and a status

*The decision log*

- One file per decision, numbered, never renumbered.
- A status: proposed, accepted, or superseded by a later number.
- An index with each record's trigger, so triggers are watched in one place.
- Records are reviewed in pull requests, like code.

#### [day2#peer-challenge] What can a program check in a record, and what needs a person?

*A peer's record: keep answers in a cache for 30 days*

A lint is a program that reads a file and reports missing or badly formed parts.

- lint: no bad consequence; the review trigger has no number or date
- reviewer: A cached answer can outlive a new circular for 30 days. Who carries that?
- reviewer: Q1 answer quality is not a driver, and a stale answer is a wrong answer.

#### [day2#check-record] Which line makes this record reviewable?

*Checkpoint*

**Question:** A record chooses to skip the reranker for status questions. Its trigger reads "revisit if quality drops". Which replacement makes it a trigger someone can act on?

- A. Revisit when the product owner feels quality has dropped
- B. Revisit every three years
- C. Reopen if Q1 on mixed questions falls below 0.90 on the monthly sample of 200
- D. Reopen if p95 latency rises above 4,000 ms

#### [day2#lab-2-4] Two decision records and a challenge

Lab 2.4 · 25 min

Record where the permits assistant's model runs and why status questions skip the reranker, lint both, then challenge a peer's record on its consequences and trigger.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-402/blob/main/labs/D2_4_decision_records.ipynb)

- [ ] Read the template and run the lint (4 min)
- [ ] Record one: where the permits assistant's model runs (8 min)
- [ ] Record two: no reranking for status questions (6 min)
- [ ] Challenge a peer's record (7 min)
- [ ] ✱ Stretch: The decision log index

#### [day2#wrap-up] Three things to keep

*Day 2*

- **Cost a baseline.** A non-generative option shows what the model must beat, and sometimes wins.
- **Find what the ranking depends on.** Volume and the share answered, not token price, at the permits assistant's scale.
- **Record the cost of a choice.** Bad consequences and a trigger that can fire.

#### [day2#next] Tomorrow: nine teams, one platform, and a design that survives a lost site

*Day 3*

- Keep `artifacts/D2_4/`: the two records start your decision log.
- Look at `labs/data/platform/usage.csv`: six months of nine teams.
- Think of one shared service in your own organisation that teams avoid. Why?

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
review: 2027-03-31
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

## Capstone: Capstone project presentations

Ten minutes of architecture and eight of questions, with one classification or forecast changed by the panel

#### [capstone#title] Capstone project presentations

*SDAIA Academy · AI Solution Architecture and Platform Design*

Capstone: Ten minutes of architecture and eight of questions, with one classification or forecast changed by the panel

AI Engineering Track · 4 teaching days + capstone day · 10 min talk and demo · 8 min Q&A · AE-402

#### [capstone#agenda] How the defences run

*Capstone*

- **Expectations and final prep**: the rubric, the panel's change, a last check of the repository
- **Defences**: ten minutes of talk, eight of questions, each timed
- **Review and closing**: what the room learned, the follow-up task

#### [capstone#rubric] Five criteria, 100 points

*How the repository is scored*

| Item | Value |
| --- | --- |
| Scenarios and views | 20% |
| Options and decisions | 25% |
| Platform slice | 25% |
| Fitness checks | 15% |
| Review | 15% |

> **Pass:** 70% overall, and at least 60% on this rubric and on the supervised checks. The repository is 60% of the result, the defence 20%, the supervised checks 20%.

#### [capstone#format] Ten minutes of architecture, then eight minutes of questions

*The defence*

- **3 min · the service.** Drivers, the leading scenarios with their targets, the data-flow view with every level.
- **4 min · the decisions.** The options paper's numbers, two decision records, and the platform slice running: one refused request.
- **3 min · the checks and the review.** The pipeline failing a bad design; the peer review's verdict.

> **AI-full.** Any assistant was allowed in the repository; the questions are where you show the decisions are yours.

#### [capstone#panel-change] The panel changes one input; you name the decisions it reopens

*During the questions*

- **A classification.** "The call recordings are now Secret." Which placements, models, keys and costs change?
- **The volume forecast.** "Year three is three times the base." Which option wins now, and which review trigger fired?

> **What the panel listens for.** Record numbers, not a fresh opinion: the decision records whose triggers fire, and what each would become.

#### [capstone#running-order] Who defends when

*Running order*

| # | Participant | Service and repository |
| --- | --- | --- |
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
| 5 |  |  |
| 6 |  |  |
| 7 |  |  |
| 8 |  |  |

#### [capstone#final-prep] Final prep · 20 minutes

*Before the first defence*

Clone your repository into a new folder and run its pipeline. If the checks or the refusal test fail there, they fail for the panel.

#### [capstone#now-presenting] Talk

*Now defending*

##### Questions

#### [capstone#review] What the room learned

*After the defences*

- **The decision most reopened.** Which record did the panel's changes reopen most often?
- **The best refusal.** Whose gateway or check refused the most with the least code?
- **The cheapest option that won.** Where did the non-generative option hold its own?

#### [capstone#what-next] The follow-up task, and where to go next

*After the course*

- **Follow-up task.** Within a month, write three decision records for a system from your own work, each with good and bad consequences and a review trigger.
- **Keep the repository.** It shows how you decide, with dates.
- **Next in the track:** AE-401 Inference Performance and Cost Engineering.

#### [capstone#thanks] Thank you

*SDAIA Academy*

AI Solution Architecture and Platform Design
