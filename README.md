# Market Agents

**[Quant-Grade](https://github.com/Quant-Grade) / RaveBear**   ·   Autonomous market research agents

The specialist read the direction correctly. Why did the paper account lose money? Follow one proposal from the evidence cutoff through its first eligible fill and final fee.

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/QG-Market-Agents-/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-Market-Agents-/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/market-agents.md)

![Fee drag — Net -0.25](art/first.svg)

## Try the public edition

Save [demo.html](demo.html) with **Download raw file** and open it locally. The browser compares 6 synthetic scenarios evaluated by the [Python model](demo.py). Use **Inspect the sample input** to see the values behind each decision.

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

## Run it with your own inputs

Use Python 3.11 or later in the extracted project directory. The examples use the standard library.

```sh
python demo.py
python -m unittest -v
```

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

---

**Inside the wider project** · The following design notes cover the source project. Any historical results refer to those earlier builds.

## A proposal is only the beginning

The research bridge separates observations, a specialist’s interpretation and the simulated result. The structure specialist examines price references. Another considers flow and positioning. A separate on-chain role investigates transfers. The availability of a role alone says nothing about the coverage of its feed.

## What the simulator has to know

A proposal is attached to a committed evidence snapshot. Before advancing a paper account, the simulator checks the cutoff, the required sources and whether the proposed geometry makes sense. Confirmed subsequent observations determine what happened. A missing observation can leave a gap that prevents scoring. A later explanation cannot fill that gap.

One recorded paper experiment survived a restart and reached its time limit after five bars. Its gross gain was 1.280436 simulated units. The recorded fees were 1.516711 units. The resulting loss of 0.236275 is a useful example of why a correct directional read and positive net economics are separate questions.

| Component | What to check |
| --- | --- |
| **Specialist** | Commit an interpretation against one timestamped input set. |
| **Simulator** | Validate the proposal and advance only on eligible subsequent observations. |
| **Account** | Record cost, outcome and the reason a proposal did or did not produce a scored event. |

## What a silent desk means

The later specialist experiments keep forward decisions and comparison runs separate. A series of decisions to stay out can establish that the proposal path ran. With no simulated fills, there is still no sample of execution outcomes. The Visual Lab preserves that distinction when it displays a desk.
