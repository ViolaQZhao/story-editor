# The Story Editor

**A tool for exploring how environmental and sustainability decisions perform across many possible futures.**

*Viola (Qianqian) Zhao · Master of Landscape Architecture, University of British Columbia*
*Graduate project report: [doi.org/10.14288/1.0452435](https://doi.org/10.14288/1.0452435)*

Decisions about the environment take effect over decades, under climate, social and ecological conditions that cannot be known in advance. In the Story Editor, the user assembles a model of a place or system from events, decisions and the elements that matter to their project, runs it many times, and reads the results as a distribution of outcomes and as storylines that can be traced back to the choices that shaped them.

The method is meant for any spatial and temporal project shaped by many interacting factors, across environmental planning and sustainability. Because the tool is assemblable, people in different fields can bring the factors and questions of their own projects.

This is an ongoing project. Testing starts from the field I know best, landscape and planting design: the current prototype tests a real planting design on Nootka Street, Vancouver ([jump to the prototype](#current-prototype-nootka-street-november-2026)).

## Roadmap

![Roadmap of The Story Editor, December 2025 to 2027](images/roadmap.png)

The engine is currently a rule-based simulation. The next steps bring in data and machine learning:

1. **Learn parameters from data**: replace judgement-based ranges with estimates fitted to tree inventory, growth and climate data.
2. **Extract source-linked knowledge**: use language models to draw events and causal relationships from research and policy documents, each linked to its source.
3. **Explore faster**: train surrogate models on simulated runs so outcomes update as soon as a user changes a choice.

The full history and plan are in [ROADMAP.md](ROADMAP.md).

## Origin: the graduate project

*The Story Editor: A Representational Method for Landscape Indeterminacy* began as my Master of Landscape Architecture graduate project.

> Representation not as a finished output that fixes a single reading,
> but as a **substrate**: assemblable, transmissible, and open to continuation.

Conventional landscape representation works as output: a plan, a render or a section fixes one interpretation. The graduate project reframes representation as substrate. Landscape is modelled as an event network in which **nodes** are events, **edges** are causal relations, and **parameters** carry observable data.

![The Story Editor](images/SE_General.jpg)

![The Story Editor interface](images/SE_Screenshot.png)

Four structural features:

- **Deep time**: a 2.5-million-year baseline weights events across every scale, so a single afternoon and an ice age can be read on the same ground.
- **Multi-scale interaction**: micro, global and continental events share one timeline, reconciled through parameter weights.
- **Irreversibility**: entropy accumulates as the network grows; choices cannot be undone.
- **Parallel possibilities**: branching subgraphs and a reboot mechanic make the plurality of futures something you can enter and compare.

![Structural features](images/Cosmic_Features.jpg)

The method was demonstrated on the Rhône Glacier, chosen as a vehicle rather than a subject.

[![Rhône Glacier demonstration: click to watch the demo video](images/Rhone_Demonstration.jpg)](https://youtu.be/N-haaHhczXE)

**▶ [Watch the Rhône Glacier demo video on YouTube](https://youtu.be/N-haaHhczXE)**

## Current prototype: Nootka Street (November 2026)

The prototype simulates 50 years of the forest section of the Nootka Street ecological corridor, between East 14th and East 16th Avenue (the site of my 2025 Sustainability Scholars project with the City of Vancouver). It asks one question: fifty years after planting, can the plant community support habitat for Steller's jay and Anna's hummingbird?

![Nootka Street prototype: the report of one storyline at year 50, with plan, section, block model and habitat tests](images/nootka_report.png)

![The same storyline at years 1, 10, 30 and 50](images/nootka_growth.png)

- **Simulate**: one run is one possible future of one design. Each year trees grow, and each tree can be lost to modelled causes such as drought, heat, wind, shade or age. Seven external events can be switched on or off.
- **Explore**: a run of the browser app meets 60 designs with the same 20 sampled futures, 1,200 timelines in total, and groups them by which birds have their habitat conditions met.
- **Assemble**: after a first run, the user switches event modules on or off, sets management (watering, replanting, invasive plant control, glade management, red alder removal) and anchors the plants they have settled on before the next run.
- **Read**: any timeline opens as a report with a plan, a section and a block model for each decade, the fate of every tree, and the most critical issues to address in the next design change.
- **Evidence**: parameters come from a [literature table](nootka/literature/) in which each value is marked verified, unverified or a gap.

Code, how to run it and known limits: [nootka/](nootka/).

## Repository layout

```
README.md            this page
ROADMAP.md           how the project got here, current state, known limits and next steps
images/              figures
nootka/              Nootka Street prototype
  engine/            simulation engine (Python), self-checks, report and drawing scripts
  engine/app/        browser app (runs the same engine in the browser via Pyodide)
  literature/        parameter table with sources
  data_scripts/      script and notes for downloading the City of Vancouver open data
```

## How this is built

I design the model, choose the site, events, decisions and outcome tests, and review the parameters and results. Much of the code is written with AI coding tools (Claude Code, Codex), under my direction.

---

**Viola (Qianqian) Zhao** · Master of Landscape Architecture, University of British Columbia

All rights reserved. If you would like to use or build on this work, please contact me.
