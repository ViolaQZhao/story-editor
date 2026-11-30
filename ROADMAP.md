# Roadmap

The Story Editor is an ongoing project: a tool for exploring environmental and sustainability decisions under uncertainty. Testing starts from landscape and planting design, the field I know best. This page records how the project got here, where the Nootka Street prototype stands and what comes next.

![Roadmap of The Story Editor, December 2025 to 2027](images/roadmap.png)

## How the project got here

**December 2025: The idea.**
Inspired by ideas from cosmology (entropy, parallel universes, deep time and scale), I began asking how landscapes change in a future that cannot be reversed. My first proposal was that landscape uncertainty could be expressed by exploring different timelines.

**January to February 2026: An interactive film.**
With the help of AI tools, I turned the history and possible futures of the Rhône Glacier into an interactive film. Viewers make choices and enter different timelines, each showing one possible future of the glacier.

**February 2026: Turning point.**
During development I noticed a contradiction. On screen, the film appeared to simulate different futures and to show viewers which of their choices mattered. Behind the screen, every path had been scripted in advance, which went against the theory I had started from. While struggling to organize the story, I had built myself a small tool for arranging the script and called it the Story Editor. I realized that using this tool, not watching the film, was where uncertainty was really being simulated.

**March 2026: From script tool to method.**
As I developed the tool further, I found that it suits spatial and temporal projects shaped by many parameters and factors. Most importantly, if the tool becomes fully assemblable, people in different fields can assemble the factors that matter to their own projects and test the outcomes they care about.

**April 2026: Final review.**
I presented the project at my graduate final review. Reviewers from municipal government, environmental organizations and design firms showed strong interest. They asked how the framework could be applied and how it would handle different kinds of data, and they brought real problems for me to work through. This confirmed my decision to keep developing it.

**May to July 2026: Learning the methods.**
Through the DigitalFUTURES workshop and my work as a research assistant on a study, I learned how machine learning, including neural networks, can help process data and simulate environments and parameters.

**September to November 2026: A prototype on a real design.**
I decided to test the Story Editor on a real design project: the ecological corridor I designed for the City of Vancouver. The aim was to find out what the tool can do in practice and where it falls short. The prototype currently tests plant choices in the forest section of the design. Its main question is: fifty years after planting, can the plant community support the habitat the project aims to create for Steller's jay and Anna's hummingbird? The logic of the prototype now runs from start to finish. The engine is a rule-based simulation, and the data behind it is what I am working on now.

## Current state (November 2026)

The prototype simulates 50 years of one planting design for the forest section of Nootka Street between East 14th and East 16th Avenue, Vancouver.

- **Site:** a 1 m grid built from a Rhino site model (zones, parcels, terrain, planting plots).
- **Yearly model:** tree growth and mortality, seven external events (such as drought, heat and invasive ivy), management modules (watering, replanting, invasive plant control, glade management, red alder removal) and per-plot species choices.
- **Outcome tests:** whether the site provides habitat conditions for two focal species, Steller's jay and Anna's hummingbird, plus an ecological value index.
- **Exploration:** many designs are run against the same set of sampled futures. Outcomes are grouped into four types (both species, jay only, hummingbird only, neither), and a leverage analysis ranks which plots and decisions change the result most.
- **Assembly:** after a first run, the user switches event modules on or off, sets management, and anchors a plot or a decision before exploring the rest.
- **Evidence:** parameters come from a literature table in which each value is marked as verified, unverified or a gap.

## Known limits

- Several key parameters, such as drought mortality of young trees and the effect of shade on growth, are set by judgement.
- Competition between plants is limited to shading by taller neighbours.
- The model tests habitat conditions, not bird presence.
- Outcome types are set by fixed thresholds, and leverage is read from simple comparisons.

## Next steps (December 2026 to August 2027)

### 1. Learn parameters from data
- **Goal:** replace judgement-based ranges with estimates fitted to data.
- **Data:** City of Vancouver public street-tree inventory (species, diameter, planting date), Urban Tree Database growth curves, published urban tree mortality rates.
- **Method:** Bayesian estimation, so each parameter is a distribution the engine can sample from, not a single number.
- **Check:** compare fitted ranges with the literature table; test predictions on held-out trees.

### 2. Extract source-linked knowledge
- **Goal:** build event and causal-link modules from research and policy documents instead of reading every source by hand.
- **Method:** language models extract records of the form *event, probability, effect*, each linked to its source page.
- **Check:** a hand-labelled gold set. A pilot on Mount Pleasant plan documents found all 34 extracted records substantively correct, but recall was 3 of 5 on a small gold set. Improving recall is the next target.

### 3. Explore faster and read results better
- **Surrogate model:** train on simulated runs so outcomes update as soon as a user changes a choice, with full simulation to confirm.
- **Adaptive sampling:** let the engine choose which designs to simulate next, focusing on designs that stay robust across many futures.
- **Data-driven reading:** replace fixed outcome types with clustering, and fixed rules with attribution of outcomes to decisions and events.

## Timeline

| Period | Focus |
|---|---|
| Dec 2026 – Feb 2027 | Publish code and parameter table; set up held-out test data |
| Mar – May 2027 | Parameter learning (step 1) |
| Jun – Aug 2027 | Knowledge extraction and surrogate model (steps 2 and 3) |

## How this is built

I design the model, choose the site, decisions and outcome tests, and review the parameters and results. Much of the code is written with AI coding tools (Claude Code, Codex), under my direction.
