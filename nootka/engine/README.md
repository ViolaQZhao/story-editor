# Nootka forest-section engine (Story Editor v2)

Built 24 Nov 2026. One run = one possible 50-year future of one planting design.

- `engine/site.py`   builds the grid (default 1 m) from the Rhino export: zones, parcels, terrain, plots.
- `engine/species.py` species traits, shrub palette and the uncertain parameter ranges (edit here).
- `engine/model.py`  the yearly model: growth, mortality, 7 switchable events, management modules + per-plot species, habitat tests J1-J4 / H1-H4, ecological value index, recovery read-out.
- `inputs/`          geometry, contours and the plot list exported from the Rhino site model (the Rhino file is not published).
- `tests_check.py`   self-checks (reproducible, common random numbers, events behave as intended, 1 m vs 0.5 m).

```python
from engine.site import build_site
from engine.model import run, default_design
S = build_site('inputs/nootka_geom.json', 'inputs/contours.json', 'inputs/plots.json', 1.0)
R = run(S, default_design(S), dict(winter=0, thin=0, water=2, nurse=0), seed=1, record=True)
```
Decisions: `winter` 0 native only / 1 plus winter-flowering shrubs; `thin` 0 natural growth / 1 keep openings;
`water` 2 or 5 years; `nurse` 0 plant all at once / 1 red alder first, conifers at year 5-10.
Per-plot species: `default_design(S, {'T02': 'Grand fir', ...})`.

Limits: habitat conditions, not birds; competition between plants only through shading; shrub patches use an even mix of the six
native shrubs until species are named; thresholds and several ranges are judgement (marked J in species.py).

## Exploration (added 24 Nov)

`engine/explore.py` lets the engine make the design choices itself.

- `candidates(site, "round1")`: western red cedar or Douglas-fir at T04, T08, T13, T14, T15; other plots as drawn.
  `candidates(site, "open")`: every plot may change within its type (24 open plots).
- `RECIPES`: four shrub mixes (even, berry, nectar, cover). Winter mahonia is a separate yes/no.
- `CHOICES`: red alder nurse crop, glade management, winter mahonia, watering 2 or 5 years, shrub recipe.
- `explore(site, n_designs, n_futures, locks={...})`: samples designs and meets each with the same futures.
  `locks` fixes a plot (`{"T04": "Douglas-fir"}`) or a choice (`{"water": 5}`): this is the anchoring step.
- `leverage(designs, X, metric)`: which plots and choices move the outcome most.
- `category(X)`: both birds / jay only / hummingbird only / neither.
- `frames(site, design, seed)`: one storyline for the front end (year 1, then every 10 years): species, height,
  crown radius and health (0 dead, 1 stressed, 2 good) of every tree, cover of every shrub patch, events.
- `site_json(site, path)`: the fixed base for the front end (`out/site.json`: cell class and elevation at 1 m).

A storyline is stored as design + seed only and recomputed when opened.
