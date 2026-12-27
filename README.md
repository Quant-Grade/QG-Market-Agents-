# Market Agents

[Quant-Grade](https://github.com/Quant-Grade)  /  [Field guide](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md)  /  Research simulation

A paper short survived a restart and closed after five bars. It gained 1.280436 simulated units before fees. Fees cost 1.516711. The account lost 0.236275 units. That is why I give specialists the research question and a separate simulator the ledger.

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/QG-Market-Agents-/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-Market-Agents-/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/market-agents.md)

## Who gets to mark a proposal right?

A specialist proposes a position against a fixed evidence snapshot. The simulator decides whether the inputs qualify and how the paper account changes. A good explanation alone cannot earn a fill.

![The synthetic long gains 1.25 before fees. Fees of 1.50 give a net loss of 0.25. Fees of 0.20 give a net gain of 1.05.](docs/decision.svg)

**A separate cost exercise.** The offline replay uses a synthetic one-unit long and three closes. Switch between **Fee drag** and **Lower costs**. The move stays identical. The private research system keeps its own inputs and proposal rules.

The structure, flow and on-chain roles ask different questions. A role can exist even when its required feed is missing. That distinction matters before a proposal ever reaches the ledger.

## What the simulator has to know

A proposal is attached to a committed evidence snapshot. Before advancing a paper account, the simulator checks the cutoff, the required sources and whether the proposed geometry makes sense. Confirmed subsequent observations determine what happened. A missing observation can leave a gap that prevents scoring. A later explanation cannot fill that gap.

<details>
<summary>Inspect the responsibilities</summary>

- **Specialist** · Commit an interpretation against one timestamped input set.
- **Simulator** · Validate the proposal and advance only on eligible subsequent observations.
- **Account** · Record cost, outcome and the reason a proposal did or did not produce a scored event.

</details>

## What a silent desk means

The later specialist experiments keep forward decisions and comparison runs separate. A series of decisions to stay out can establish that the proposal path ran. With no simulated fills, there is still no sample of execution outcomes. The Visual Lab preserves that distinction when it displays a desk.

## Price the same move twice

Save [demo.html](demo.html) with **Download raw file** and open it locally. Choose **Inspect the sample input** to compare the saved cases with the [Python exercise](demo.py).

![Fee drag — Net -0.25](art/first.svg)

Compare identical moves with different costs. Remove a required input, then skip one bar. Those attempts have no return to include in an average.

![Lower costs — Net 1.05](art/compare.svg)

| Scenario | Expected result |
| --- | --- |
| Fee drag | Net -0.25 |
| Lower costs | Net 1.05 |
| Late source | Rejected |
| Feed missing | Rejected |
| Bar missing | Unscored |
| Break even | Net 0.00 |

A one-unit long simulation uses fixed total fees and three synthetic closes. There is no order routing, live feed or recommendation.

Hold the price path fixed and raise only the costs. Check which term changes sign. Then remove a required observation and look for a score that should never have been assigned.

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
  "received": 10,
  "required": true,
  "bars": [
    [
      11,
      "100"
    ],
    [
      12,
      "101.5"
    ],
    [
      13,
      "101.25"
    ]
  ],
  "cost": "1.50"
}
```

[The tests](test_demo.py) check the expected outcomes in [cases.json](cases.json), repeat each evaluation and verify that the input stayed intact. The offline view contains the original examples and does not read your custom file.

</details>

---

Visual Lab reads snapshots of two specialist ledgers. Follow an attempt into the display and check whether it enters the average.

**Continue to [Visual Lab](https://github.com/Quant-Grade/QG-Visual-Lab-)** · [All studies](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md) · [RaveBear](https://github.com/Quant-Grade)
