# Hill of Towie Turbine Output Analysis
This project aims to build an estimation model for the active output power of one wind turbine based
on operational data from other nearby wind turbine.

## Context
The Hill of Towie wind farm open dataset [[source](https://zenodo.org/records/14870023)] provides
over 8 years of operational data from a commercial wind farm in Scotland. Specifically, the data
are collected from 21 Siemens SWT-2.3-VS-82 turbines in the wind farm between 2016 to 2024 with
most entries recorded down to the 10-minutes resolution.

There are two version of the Hill of Towie dataset, with version 1 covering data up to August 2024
and version 2 up to April 2026. For the purpose of this project, only data from version 1 would be
use for the initial model building and validation. This is done to faithfully represent the context
and data constraints that define the original brief this project seeks to address.

The goal of this project is to showcase the design, implementation and validation of a peer-based
estimation model over large timeseries panel with significant structural breaks and schema drift
over time. The project is timebox for half a working day (4 hours) and aim to provide a minimum
viable take on the stated objective.

## Research Objective
The objective of this project is to build an estimation model for the active power output for one of
the 21 turbines from the Hill of Towie dataset. The project brief highlighted two possible usecases
for the estimate in the form of:

1. Stand-in measurement when the turbine's own sensor is offline or faulty
2. Baseline setting to evaluate whether the target is underperforming given signals provided by its
   peers

Mathematically, we can represent the high-level objective as the following:

```math
\text{ActivePower}_j = f(\text{feature}_i) \quad \text{or} \quad \sum_{i \in I} f(\text{feature}_i)
```

Whereby the goal is to estimate the active power of target turbine $j$ based on features/signals
observed in operational data of nearby turbine $i$ or turbines $I$.

Faithful to the brief, the objective of this project would be to provide a nowcasted rarther than
forecasted estimate for rated power output, which means both past $0...t-1$ and present $t$ signals
from the neaby turbine(s) at the targeted timeframe $t$ can be used as feature variables.

## Interpretation
The brief specified that the output prediction for the target turbine should be based on data from
**other** turbines _nearby_. Based on this description two inferences are made when tackling the
research project:

- The word _nearby_ will be taken to mean the other 20 turbines in the Hill of Towie windfarm. While
  the model might not use data from all 20 turbines outside of the target, the understanding is that
  the latter are all **valid** feature data that _can_ be included in the model.
- The brief suggest picking _a_ turbine as the target for prediction but does not specified which
  turbine so, to add a bit more challenge to the task, the project will validate the model based on
  its performance when the target is _any_ of the 21 turbines on the Hill of Towie.

## Use of AI
Since this project is a demonstration of modern research workflows for estimation models, it would
not shy away from the use of generative AI. Specifically, it uses CLAUDE agents to help summarise
the content of the source repository and outlined data quality quirks throughout the 600+ tables
covered by the open-data.

Given that this is my first time working with Wind Generation data, the agent will also help me
understand some of the terminology used in the source documentation and other related resources.
All agentic work will be rigorously fact checked with strict links back to the source materials.
For the agent used by this project see [CLAUDE.md](./CLAUDE.md)

## Setup
The project uses the package manager uv to run the project install uv and run

```bash
uv sync --all-extras
```