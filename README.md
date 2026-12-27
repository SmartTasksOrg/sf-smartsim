# sf-smartsim — simulate before it hits you — see your role's task-by-task collapse

**Play forward how pressure builds on a role or system over time, before it happens for real.**

```
pip install sf-smartsim        # one command · imports out of the box
```

Keywords: scenario simulation · role collapse · pressure over time · what-if modeling · resilience planning · failure timeline · stress simulation.

🏛 **Maps to:** NIST AI RMF MAP · EU AI Act Art.9 · Colorado AI Act impact assessment — supporting technical controls + audit evidence, **not** a compliance product (see COMPLIANCE-CROSSWALK.md; not legal advice).

---

## 🔎 Symptoms you may be seeing

- You get **blindsided by failures you could have seen coming** if you'd played them forward.
- Planning is **static** — no sense of how pressure compounds over time.
- You want to **stress-test a role or workflow** before committing to it.
- Risk conversations are **anecdotal**, not a timeline you can point at.

## 👥 Who this is for

Planners, risk owners, and anyone who wants a forward view of how a role or system degrades under load.

## ⚠️  The problem

Failures rarely arrive all at once; they compound. A static risk list hides the sequence — the order in which things give way is the part you need to see.

## 🔥  The risk

| if this happens … | area | unchecked |
|---|---|:--:|
| compounding pressure | resilience | ✕ unseen |
| no forward view | planning | ✕ reactive |
| anecdotal risk | decision support | ✕ vibes |

## ✅  The solution

```python
from sf_smartsim.core import timeline
t = timeline()               # Timeline(ticks, collapse_pressure[]) over time
```

## 🔌  Snaps into your stack

| you have | the one line |
|---|---|
| your own series | `timeline(series=[...])` |
| a role profile | `sequence(profile)` → tasks weakest-moat first |
| the bundled scenario | `timeline()` with no args |

## ▶  Reproduce *your* symptom in 60 seconds

```
python -m pytest tests/test_symptoms.py -q
python tests/test_symptoms.py
```

## 🔬  Proof

```
 ✓ imports out of the box
 ✓ timeline() returns a tick-by-tick pressure series
 ✓ symptom tests pass — real timeline() producing a rising curve
```

## 🧩 The rest of the stack — this is one control; the family is the moat

| the gap this package doesn't close alone | the sibling that does |
|---|---|
| score exposure | **sf-smartmoat** |
| the fleet cascade model | **sf-smartfabric** |

Closure is a property of the **stack** (24 installable packages + `iaiso-layer0-governor`, the out-of-process Layer-0 enforcer) plus the infra you run (egress proxy, the hypervisor/KVM host) — not of any single package.

Part of the IAIso / Smart family. Apache-2.0.
