# Autonomous Infrastructure Operating System (AIOs)

Reproducible multi-agent AI prototype for autonomous campus building energy management, integrating solar generation, battery dispatch, demand forecasting, and time-of-use tariffs.

## Research Paper

**Autonomous Infrastructure Operating System (AIOs):
A Pilot for Self-Optimizing Campus Systems**

- Venue: IEEE AIoT 2026 - SustainableAIoT-Afrasia Workshop
- Paper ID: 241
- Status: Accepted for presentation; unpublished.

[Official Accepted Papers List](https://www.ieee-aiot.org/2026/accepted-papers.php)

## Project Status

Research and development ongoing.


## Architecture

```mermaid
flowchart TD
 A[Historical demand and solar] --> B[Forecast agent]
 C[Time-of-use tariff] --> D[Tariff agent]
 B --> E[Coordinator]
 D --> E
 F[Current load, solar and battery SOC] --> E
 E --> G[Constrained battery dispatch]
 G --> H[Grid exchange and cost accounting]
 H --> I[Evaluation]
```

## Run

Python 3.10+; no third-party dependencies. From the repository root:

```bash
python -m unittest discover -s tests -v
python -m src.experiment --seeds 30 --days 7
```

The experiment writes `results/runs.csv`, `results/summary.csv` and `results/example_dispatch.csv`. Each strategy receives the same generated trace for a given seed and solar scale.

## Implemented methods

- Synthetic hourly demand, solar output and time-of-use tariffs.
- Historical same-hour mean forecasting without future measurements.
- Battery state-of-charge, power and efficiency constraints.
- Three dispatch policies: no battery, self-consumption, and forecast-aware coordinated dispatch.
- Deterministic scenario sweeps and automated unit tests.

## Results

30 seeds × 3 solar scales × 3 strategies = 270 seven-day runs. Nine unit tests passed locally. Mean weekly cost at standard solar scale:

| Policy | Cost (simulated monetary units) | Grid imports (kWh) | Peak import (kW) |
|---|---:|---:|---:|
| No battery | 321.39 | 1442.31 | 20.26 |
| Self-consumption | 314.70 | 1407.21 | 20.25 |
| Coordinated | 259.91 | 1455.64 | 23.27 |

Coordinated dispatch reduced cost by approximately 19.1% against no battery, but increased imports and peak demand. These are synthetic results, not actual campus savings. No claim of globally optimal scheduling is made.

## Limitations and future work

The agents are deterministic software components, not trained reinforcement-learning agents. Forecasting uses a simple historical average; dispatch is a heuristic, not an exact optimizer. No export credit, battery aging, demand charges, capital costs, outage modeling or terminal SOC credit is included. All simulated runs start empty, and ending SOC is reported. Tariffs and building parameters are illustrative, not Zanzibar utility rates. Future work: stronger forecasts, constrained optimization, multi-objective dispatch, real telemetry validation and a monitoring interface. Real-world deployment would require professional engineering review and separate safety controls.

See [methodology](docs/methodology.md) for details. Research context: AIOs campus systems pilot, guided by Prof. Manoj Kumar, IIT Madras Zanzibar (as described in the CV). The newly generated code should not be attributed to collaborators without their review. Review publication and licensing permissions before adding original paper materials.
