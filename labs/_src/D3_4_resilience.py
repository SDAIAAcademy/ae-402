# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 3.4 · Resilience inside the placement rule
#
# Day 3 · Session 4 (Resilience across sites and zones) · 25 min.
#
# The permits assistant's own containers and stores run at the main data centre of a national ministry of municipal
# services (the case organisation); its answer model runs in one zone of a cloud region in the Kingdom. The
# sponsor's new scenario R1 asks for 99.95% of the year's minutes and no interruption longer than 30 minutes. You
# compute what the textbook formulas promise, replay a year of outages against five topologies, check each data
# store's recovery targets, remove what the placement rule forbids, and record the choice with the drill that keeps
# it true.
#
# **Reference state.** `data/resilience/`: sites, a designed year of outages, five topologies with monthly prices,
# three data stores and scenario R1, all synthetic. Nothing from earlier labs.
#
# **Tasks**
# - [ ] 1 · What the formulas promise (5')
# - [ ] 2 · Replay a year of outages (7')
# - [ ] 3 · Recovery targets for each data store (5')
# - [ ] 4 · Remove what the placement rule forbids, then choose (5')
# - [ ] 5 · The decision, its trigger and its drill (3')
# - [ ] ✱ Stretch · What does a minute of avoided downtime cost?

# %%
import os, sys, subprocess
from pathlib import Path

IN_COLAB = "google.colab" in sys.modules
if IN_COLAB:
    REPO_URL = "https://github.com/SDAIAAcademy/ae-402.git"
    if not Path("/content/ae-402").exists():
        subprocess.run(["git", "clone", "-q", REPO_URL, "/content/ae-402"], check=True)
    os.chdir("/content/ae-402/labs")
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-r", "requirements-colab.txt"], check=True)
else:
    while not Path("_tools").exists() and Path.cwd() != Path.cwd().parent:
        os.chdir("..")  # solutions/ notebooks run from labs/
sys.path.insert(0, os.getcwd())

import json
import pandas as pd
import labkit as A

sites = A.read_csv("resilience/sites.csv")
outages = A.read_csv("resilience/outages.csv")
TOPOLOGIES = {t["id"]: t for t in A.read_json("resilience/topologies.json")["topologies"]}
stores = A.read_csv("resilience/stores.csv")
R1 = A.read_json("resilience/scenario.json")
ref = A.reference("resilience")
HOSTING = dict(zip(sites.site, sites.hosting))
YEAR_MIN = 365 * 1440

print(sites.to_string(index=False))
print(outages.groupby("site").minutes.agg(["count", "sum"]))
for t in TOPOLOGIES.values():
    print(t["id"], t["name"], A.sar(t["monthly_sar"]), "a month")
print("R1:", R1["measure"])

# %% [markdown]
# A `region` outage takes zones a, b and c down together. The helper below turns the outages into the minutes of the
# year in which each site is down, and the availability of each site over the year.

# %%
def down_minutes() -> dict:
    down = {s: set() for s in sites.site}
    for o in outages.itertuples():
        span = set(range(o.start_minute, o.start_minute + o.minutes))
        for target in (["zone-a", "zone-b", "zone-c"] if o.site == "region" else [o.site]):
            down[target] |= span
    return down


DOWN = down_minutes()
AVAIL = {s: 1 - len(m) / YEAR_MIN for s, m in DOWN.items()}
print({s: f"{100 * a:.3f}%" for s, a in AVAIL.items()})

# %% [markdown]
# ## 1 · What the formulas promise (5')
#
# Parts that must all work are in **series**: multiply their availabilities. Copies of which one is enough are in
# **parallel**: the service fails only if all fail, so 1 minus the product of their unavailabilities.
#
# ✏️ **Exercise** · Write `series(xs)` and `parallel(xs)`, then the availability the formulas promise for T3: the
# stack at dc1 or dc2, in series with the model in zone a, b or c.

# %%
def series(xs) -> float:
    # BEGIN SOLUTION
    p = 1.0
    for x in xs:
        p *= x
    return p
    # END SOLUTION


def parallel(xs) -> float:
    # BEGIN SOLUTION
    q = 1.0
    for x in xs:
        q *= 1 - x
    return 1 - q
    # END SOLUTION

# %%
try:
    naive_t3 = series([parallel([AVAIL["dc1"], AVAIL["dc2"]]), parallel([AVAIL[z] for z in ("zone-a", "zone-b", "zone-c")])])
except NotImplementedError:
    naive_t3 = ref["naive_t3"]
    print("(using the reference)")
print(f"T3 by the formulas: {100 * naive_t3:.5f}%")
A.check(abs(naive_t3 - ref["naive_t3"]) < 1e-7, "the formulas give the reference figure for T3")

# %% [markdown]
# 🔍 **Look at** the number: better than 99.9999%. The formulas assume that the copies fail independently and that
# switching to a copy takes no time. Step 2 tests both assumptions against the year.

# %% [markdown]
# ## 2 · Replay a year of outages (7')
#
# A topology has a **stack** (the permits assistant's containers and stores) and a **model**:
#
# - stack with one site: down when that site is down. With two sites and `failover_min`: when the first is down and
#   the second up, the service is down for the first `failover_min` minutes of the outage, then runs at the second;
# - model: up while any of its zones is up. With a `fallback` site and `fallback_min`: when every zone is down and the
#   fallback is up, down for the first `fallback_min` minutes, then answers from the fallback.
#
# ✏️ **Exercise** · Write `is_down(t, m)`: is topology `t` down at minute `m`? `RUN[site][m]` tells you how many
# minutes the site has been down up to and including minute `m`; `ZONES_RUN[key][m]` the same for "every zone of the
# model down".

# %%
def run_length(down_set) -> dict:
    run = {}
    for m in sorted(down_set):
        run[m] = run.get(m - 1, 0) + 1
    return run


RUN = {s: run_length(m) for s, m in DOWN.items()}
ZONES_RUN = {}
for t in TOPOLOGIES.values():
    key = tuple(t["model"]["sites"])
    ZONES_RUN[key] = run_length(set.intersection(*(DOWN[z] for z in key)))


def is_down(t: dict, m: int) -> bool:
    # BEGIN SOLUTION
    stack, model = t["stack"], t["model"]
    s0 = stack["sites"][0]
    stack_down = False
    if m in DOWN[s0]:
        if len(stack["sites"]) == 1 or m in DOWN[stack["sites"][1]]:
            stack_down = True
        else:
            stack_down = RUN[s0][m] <= stack["failover_min"]
    zr = ZONES_RUN[tuple(model["sites"])]
    model_down = False
    if m in zr:
        fb = model.get("fallback")
        model_down = True if fb is None or m in DOWN[fb] else zr[m] <= model["fallback_min"]
    return stack_down or model_down
    # END SOLUTION

# %%
def replay(t: dict) -> dict:
    out = {m for m in set().union(*DOWN.values()) if is_down(t, m)}
    runs = run_length(out)
    return {"down_min": len(out), "availability": round(1 - len(out) / YEAR_MIN, 6),
            "longest_min": max(runs.values()) if runs else 0}


try:
    year = pd.DataFrame({tid: replay(t) for tid, t in TOPOLOGIES.items()}).T
except NotImplementedError:
    year = pd.DataFrame(ref["replay"]).T
    print("(using the reference replay)")
year = year.astype({"down_min": int, "longest_min": int})
year["monthly_sar"] = [TOPOLOGIES[t]["monthly_sar"] for t in year.index]
print(year.to_string())
A.check(all(year.loc[t, "down_min"] == ref["replay"][t]["down_min"] for t in TOPOLOGIES), "the replay matches the reference")

# %% [markdown]
# 🔍 **Look at** T3: 340 minutes down, not the ten seconds the formulas promised. The region failed twice and took
# all three zones with it, and every failover to dc2 cost 20 minutes. Copies in one failure domain are not
# independent, and a switch takes time.

# %% [markdown]
# ## 3 · Recovery targets for each data store (5')
#
# The **recovery point objective** (RPO) is how much data, in minutes, a failover may lose; the **recovery time
# objective** (RTO) is how long the store may be unavailable. Worst loss: 0 for `sync`, `lag_min` for `async`, 1,440
# for `nightly copy`, 0 for `rebuild` (it rebuilds from the source documents). Recovery: the topology's 20-minute
# failover for `sync` and `async`, `restore_min` for the others.
#
# ✏️ **Exercise** · Return, per store, the worst loss, the recovery time and whether both targets are met.

# %%
def store_check(row) -> dict:
    # BEGIN SOLUTION
    rep = row["replication"]
    loss = {"sync": 0, "async": row["lag_min"], "nightly copy": 1440, "rebuild": 0}[rep]
    recovery = 20 if rep in ("sync", "async") else row["restore_min"]
    return {"store": row["store"], "worst_loss_min": loss, "recovery_min": recovery,
            "meets": bool(loss <= row["rpo_target_min"] and recovery <= row["rto_target_min"])}
    # END SOLUTION

# %%
try:
    checked = pd.DataFrame([store_check(r) for _, r in stores.iterrows()])
except NotImplementedError:
    checked = pd.DataFrame(ref["stores"])
    print("(using the reference)")
print(stores.merge(checked, on="store").to_string(index=False))
A.check(list(checked.meets) == [s["meets"] for s in ref["stores"]], "the store checks match the reference")

# %% [markdown]
# 🔍 **Look at** the two failures. The decision log must lose nothing (every refusal is evidence), so it is written
# to both sites before the gateway answers: a few milliseconds a call against Q2's 4,000. The index loses nothing by
# rebuilding and takes six hours; a nightly copy at dc2 loses at most a day of regulation changes and restores in 10
# minutes. Both changes go into the decision.

# %%
stores_fixed = stores.copy()
stores_fixed.loc[stores_fixed.store == "Gateway decision log", ["replication", "lag_min"]] = ["sync", 0]
stores_fixed.loc[stores_fixed.store == "Regulations index", ["replication", "lag_min", "restore_min"]] = ["nightly copy", 1440, 10]
try:
    fixed = pd.DataFrame([store_check(r) for _, r in stores_fixed.iterrows()])
    print(fixed.to_string(index=False))
    A.check(fixed.meets.all(), "with the two changes every store meets its targets")
except NotImplementedError:
    print("(step 3 not done)")

# %% [markdown]
# ## 4 · Remove what the placement rule forbids, then choose (5')
#
# The permits assistant's prompts carry application status: Restricted. Policy P-01 lets Restricted data be processed only at the
# ministry's sites and in a cloud region in the Kingdom (`A.allowed`).
#
# ✏️ **Exercise** · Write `permitted(t)`: every site of the topology, the fallback included, may process Restricted
# data. Then choose the cheapest permitted topology that meets R1.

# %%
def permitted(t: dict) -> bool:
    # BEGIN SOLUTION
    used = t["stack"]["sites"] + t["model"]["sites"] + ([t["model"]["fallback"]] if t["model"].get("fallback") else [])
    return all(A.allowed("Restricted", HOSTING[s]) for s in used)
    # END SOLUTION

# %%
target = R1["measure"]
try:
    year["permitted"] = [permitted(TOPOLOGIES[t]) for t in year.index]
except NotImplementedError:
    year["permitted"] = [t in ref["permitted"] for t in year.index]
    print("(using the reference)")
year["meets_R1"] = (year.availability >= target["availability_min"]) & (year.longest_min <= target["longest_interruption_max_min"])
print(year.to_string())
ok = year[year.permitted & year.meets_R1]
chosen = ok.monthly_sar.astype(float).idxmin()
print("chosen:", chosen, TOPOLOGIES[chosen]["name"])
A.check(chosen == ref["chosen"], "the choice matches the reference")

# %% [markdown]
# 🔍 **Look at** T4. It meets R1 and costs SAR 17,000 a month less than T5, and its fallback would send Restricted
# prompts to a provider region outside the Kingdom. The placement rule removes it before price is compared: an
# architecture quality, not a line in the bill. T5's fallback is a smaller model at dc2; it answers fewer questions
# well, and the service says so while it runs.

# %% [markdown]
# ## 5 · The decision, its trigger and its drill (3')
#
# ✏️ **Exercise** · Return the decision as a dict with `chosen`, `because` (with the replayed figures), `changes`
# (the two store changes), `trigger` (a number that reopens it) and `drill` (what is rehearsed, how often, and what
# is measured).

# %%
def decision() -> dict:
    # BEGIN SOLUTION
    return {
        "chosen": "T5",
        "because": "Replayed over a year, T5 is down 64 minutes (99.988%), longest 20 minutes, and meets R1; T4 meets "
                   "it for SAR 17,000 a month less but sends Restricted prompts outside the Kingdom, against P-01.",
        "changes": ["gateway decision log written synchronously to both sites",
                    "nightly copy of the regulations index at dc2"],
        "trigger": "Reopen if a failover in a drill or an incident takes more than 30 minutes, or if the region "
                   "is down more than 300 minutes in a year.",
        "drill": "Twice a year, fail over to dc2 and to the fallback model in working hours; measure the minutes "
                 "to answer again and the data lost, and record them beside the targets.",
    }
    # END SOLUTION

# %%
try:
    d = decision()
    A.check(d["chosen"] == ref["chosen"] and all(d.get(k) for k in ("because", "changes", "trigger", "drill")),
            "the decision names the topology, its reasons, the changes, a trigger and a drill")
    out = A.lab_dir("D3_4") / "resilience_decision.json"
    out.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8")
    print("wrote", out.relative_to(A.LABS))
except NotImplementedError:
    print("(step 5 not done)")

# %% [markdown]
# ## ✱ Stretch · What does a minute of avoided downtime cost?
#
# T5 costs more than T3 every month and removes minutes of downtime from the year. What does each avoided minute
# cost, in SAR? Would you pay it for a service whose users can also call the contact centre?

# %%
def sar_per_minute() -> float:
    # BEGIN SOLUTION
    extra = (TOPOLOGIES["T5"]["monthly_sar"] - TOPOLOGIES["T3"]["monthly_sar"]) * 12
    return extra / (year.loc["T3", "down_min"] - year.loc["T5", "down_min"])
    # END SOLUTION


try:
    print(f"SAR {sar_per_minute():,.0f} per avoided minute")
except NotImplementedError:
    print("(stretch not done)")

# %% [markdown]
# ## Checkpoint
#
# 1. Why did the formulas promise far more than the year delivered?
# 2. Why is the decision log written synchronously and the conversation store not?
# 3. T4 is cheaper and meets R1. Why is it not on the list?
#
# <details><summary>Answers</summary>
#
# 1. They assume independent failures and instant switching; the region took three zones at once, and each failover
#    took 20 minutes.
# 2. Their recovery point objectives differ: the log may lose nothing, the conversation store may lose 5 minutes,
#    and a 2-minute lag is within it.
# 3. Its fallback sends Restricted prompts outside the Kingdom; the placement rule removes it before price.
# </details>
#
# **Carry forward.** `artifacts/D3_4/resilience_decision.json` is the resilience decision of the capstone's platform
# slice; add R1 to your scenario sheet.
