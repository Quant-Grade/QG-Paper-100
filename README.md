# Paper 100

**[Quant-Grade](https://github.com/Quant-Grade) / RaveBear**   ·   100-policy paper trading simulation

Ten policies across ten instruments produce a hundred separate paper accounts. A decision can be on record long before its outcome is eligible for learning.

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/QG-Paper-100/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-Paper-100/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/paper-100.md)

![Decision time — 0 fills / 0 updates](art/first.svg)

## Try the public edition

Save [demo.html](demo.html) with **Download raw file** and open it locally. The browser compares 7 synthetic scenarios evaluated by the [Python model](demo.py). Use **Inspect the sample input** to see the values behind each decision.

Advance the clock from decision time through the simulated fill and the arrival of the outcome. Compare the number of updates with the number of positions. A skipped position can still teach a policy something.

![Delayed fill — 90 fills / 0 updates](art/compare.svg)

| Scenario | Expected result |
| --- | --- |
| Decision time | 0 fills / 0 updates |
| Delayed fill | 90 fills / 0 updates |
| Outcome ends | 90 fills / 0 updates |
| Input arrives | 90 fills / 100 updates |
| Missing symbol | 81 fills / 90 updates |
| Everyone skips | 0 fills / 100 updates |
| All participate | 100 fills / 100 updates |

The exercise models a single decision per account, with synthetic labels and a fixed illustrative cost. It demonstrates bookkeeping and timing without training a predictive model.

## Run it with your own inputs

Use Python 3.11 or later in the extracted project directory. The examples use the standard library.

```sh
python demo.py
python -m unittest -v
```

For a custom run, copy the following input into `trial.json`, change one value and run `python demo.py --input trial.json`. Keep the same field names and types.

```json
{
  "now": 20,
  "received": 29,
  "skipped": [
    0
  ],
  "missing": []
}
```

[The tests](test_demo.py) check the expected outcomes in [cases.json](cases.json), repeat each evaluation and verify that the input stayed intact. The offline view contains the original examples and does not read your custom file.

---

**Inside the wider project** · The following design notes cover the source project. Any historical results refer to those earlier builds.

## An account for each experiment

Paper 100 runs ten numerical learning policies on each of ten instruments. Each policy maintains its own learned state, paper cash and pending decisions. A skipped trade and a missing observation mean different things. A policy can learn from an eligible outcome even when it took no position.

## Four times matter

At a decision point the replay filters observations by their availability. A simulated entry is delayed until the next eligible minute. An outcome matures later. The model can update only when the final observation and its receipt are available. A clean chart downloaded after the fact can disguise how long that last step took.

A separate verifier checks decisions, timestamps, costs and account state. The historical exercise contained 412,342 decisions and 11,170 simulated fills. Ninety-nine accounts traded. Twelve finished positive after the modeled costs. All ten mechanism groups were negative in aggregate. The verifier can check accounting consistency without establishing that every feature choice was sound.

| Component | What to check |
| --- | --- |
| **Learning** | Ten independent numerical policies per instrument update from mature labels. |
| **Accounting** | Modeled entry and exit costs enter each paper account separately. |
| **Verification** | A replay summary and a separate verifier cover different parts of the experiment. A forward trial has its own record. |

## A different test going forward

A small prospective exercise carried over learned state while resetting simulated funds. It recorded 97 settled observations and three missing contexts, with zero trades. That checks parts of the recording path. It adds no evidence about realized fills. Funding and real order-book impact remain outside this simulation.
