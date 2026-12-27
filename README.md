# Market Agents

[Quant-Grade](https://github.com/Quant-Grade)  /  [Field guide](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md)  /  Research simulation

A specialist can explain why a market move looks interesting. I wanted somebody else to keep score. Market Agents separates research roles from the simulator that follows a proposal to its conclusion.

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/QG-Market-Agents-/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-Market-Agents-/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/market-agents.md)

## Who gets to mark a proposal right?

The specialist has to commit to the available evidence. The simulator waits for subsequent confirmed observations. That boundary keeps a persuasive explanation from awarding itself a fill.

![Snapshot → Proposal → Simulator → Ledger. Proposal accepted. Missing next bar. Leave it unscored.](docs/decision.svg)

**Research bridge and recorded paper trial · synthetic cost model.** The design notes describe the wider project. The public exercise isolates one behavior with sample data. Operational inputs and the wider implementation stay private.

The structure, flow and on-chain roles ask different questions. A role can exist even when its required feed is missing. That distinction matters before a proposal ever reaches the ledger.

## What the simulator has to know

A proposal is attached to a committed evidence snapshot. Before advancing a paper account, the simulator checks the cutoff, the required sources and whether the proposed geometry makes sense. Confirmed subsequent observations determine what happened. A missing observation can leave a gap that prevents scoring. A later explanation cannot fill that gap.

One recorded short paper experiment survived a restart and reached its time limit after five bars. Its gross gain was 1.280436 simulated units. The recorded fees were 1.516711 units. The resulting loss of 0.236275 is a useful example of why a correct directional read and positive net economics are separate questions.

<details>
<summary>Inspect the responsibilities</summary>

- **Specialist** · Commit an interpretation against one timestamped input set.
- **Simulator** · Validate the proposal and advance only on eligible subsequent observations.
- **Account** · Record cost, outcome and the reason a proposal did or did not produce a scored event.

</details>

## What a silent desk means

The later specialist experiments keep forward decisions and comparison runs separate. A series of decisions to stay out can establish that the proposal path ran. With no simulated fills, there is still no sample of execution outcomes. The Visual Lab preserves that distinction when it displays a desk.

## Price the same move twice

Save [demo.html](demo.html) with **Download raw file** and open it locally. The browser compares 6 synthetic scenarios evaluated by the [Python model](demo.py). Use **Inspect the sample input** to see the values behind each decision.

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

**Look closer.** Hold the price path fixed and raise only the costs. Check which term changes sign. Then remove a required observation and look for a score that should never have been assigned.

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
