# Paper 100

[Quant-Grade](https://github.com/Quant-Grade)  /  [Field guide](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md)  /  Simulation and learning

I wanted to run a hundred small experiments side by side without letting one policy spend another’s cash or learn from tomorrow’s close. That meant keeping three records straight for every account. What did it know, what did it hold, and what was it allowed to learn?

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/QG-Paper-100/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-Paper-100/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/paper-100.md)

## When can a paper account learn?

Ten instruments each have ten numerical learners. An account owns its model statistics, cash and pending decisions. Waiting for the receipt makes the simulation slower to learn than an idealized replay with every observation already on disk.

![Minute 20 decision, 21 entry, 27 outcome and 29 receipt. Ninety fills precede one hundred eligible updates.](docs/decision.svg)

**Historical replay and separate forward trial · synthetic clock.** The public counter models timing and eligibility. Training, private data and strategy rules stay outside this repository.

## Four times matter

At a decision point the replay filters observations by their availability. A simulated entry is delayed until the next eligible minute. An outcome matures later. The model can update only when the final observation and its receipt are available. A clean chart downloaded after the fact can disguise how long that last step took.

A separate verifier checks decisions, timestamps, costs and account state. Across the 100 accounts the historical replay contained 412,342 decisions and 11,170 simulated fills. Ninety-nine accounts traded. Twelve finished positive after the modeled costs. All ten mechanism groups were negative in aggregate. The verifier can check accounting consistency without establishing that every feature choice was sound.

<details>
<summary>Inspect the responsibilities</summary>

- **Learning** · Ten independent numerical policies per instrument update from mature labels.
- **Accounting** · Modeled entry and exit costs enter each paper account separately.
- **Verification** · A replay summary and a separate verifier cover different parts of the experiment. A forward trial has its own record.

</details>

## A different test going forward

A separate December 7–8, 2026 prospective exercise carried over learned state while resetting simulated funds. It recorded 97 settled observations and three missing contexts, with zero trades. That checks parts of the recording path. It adds no evidence about realized fills. Funding and real order-book impact remain outside this simulation.

## Advance the clock

Save [demo.html](demo.html) with **Download raw file** and open it locally. The browser compares 7 synthetic scenarios evaluated by the [Python model](demo.py). Use **Inspect the sample input** to see the values behind each decision.

![Decision time — 0 fills / 0 updates](art/first.svg)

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

**Look closer.** At minute 27 the outcome exists. Move the clock to 29 without changing prices. The extra two minutes change eligibility for every account, including the ten that skipped entry.

### Run locally

Use Python 3.11 or later in the extracted project directory. The examples use the standard library.

```sh
python demo.py
python -m unittest -v
```

<details>
<summary>Change the input and check the result</summary>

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

</details>

---

Algorithm Lab examines a different question. Does a more accurate forecast improve the decision?

**Continue to [Algorithm Lab](https://github.com/Quant-Grade/QG-Algorithm-Lab-)** · [All studies](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md) · [RaveBear](https://github.com/Quant-Grade)
