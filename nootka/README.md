# Nootka Street prototype (Story Editor v2)

One run is one possible 50-year future of one planting design for the forest section of Nootka Street between East 14th and East 16th Avenue, Vancouver. Running many designs against the same set of sampled futures shows which outcomes are robust and which plots and decisions matter most.

## Run it

### Option 1: in the browser (no installation beyond Python)

The browser app runs the same Python engine inside the page (via [Pyodide](https://pyodide.org)).

1. Download or clone this repository.
2. Windows: double-click `engine/app/run_local.bat`.
   Other systems: in `engine/app/`, run `python3 -m http.server 8000`, then open <http://localhost:8000/index.html>.

### Option 2: Python

Requires Python 3.10+ with `numpy`, `shapely`, `scipy`, `matplotlib` and `Pillow`.

```bash
cd nootka/engine
pip install numpy shapely scipy matplotlib pillow
python3 tests_check.py      # self-checks (about 1 minute)
python3 make_report.py      # explores 120 designs x 25 futures and writes report/index.html
```

```python
from engine.site import build_site
from engine.model import run, default_design
S = build_site('inputs/nootka_geom.json', 'inputs/contours.json', 'inputs/plots.json', 1.0)
R = run(S, default_design(S), dict(winter=0, thin=0, water=2, nurse=0), seed=1, record=True)
```

See [engine/README.md](engine/README.md) for the modules, decisions and exploration functions.

## What the self-checks test

`tests_check.py` checks that runs are reproducible, that designs compared on the same seed share the same events, and that the model responds in the expected direction: dry summers cost more young trees, five years of watering protects them better than two, storms take more Sitka spruce than grand fir, and results at 1 m and 0.5 m grids agree.

## Known limits

- Several key parameters (for example drought mortality of young trees and the effect of shade on growth) are set by judgement; they are marked `(J)` in `engine/engine/species.py`.
- Competition between plants is limited to shading by taller neighbours.
- The model tests habitat conditions, not bird presence.
- Outcome types use fixed thresholds.

Next steps: [../ROADMAP.md](../ROADMAP.md).

## Data

- Site geometry (`engine/inputs/`) was exported from my Rhino model of the site; the Rhino files are not published.
- City of Vancouver open data (trees, parcels, streets, contours, utilities) and Environment and Climate Change Canada daily climate records were downloaded with `data_scripts/download_nootka_data.py`; see `data_scripts/DOWNLOAD_LOG.md`. City of Vancouver data is used under the Open Government Licence – Vancouver.
- Literature parameters: [literature/](literature/).
