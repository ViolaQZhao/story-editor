# Nootka Street forest section: literature parameters

> **Authorship note.** This literature table was compiled with an AI research assistant (Claude). "I" and "me" in the notes below and in the CSV refer to the assistant. Values marked **verified** were read on the opened source page; Viola Zhao reviewed the table and decides which values the engine uses.


Literature support for The Story Editor v2 (Nootka St, E 14th to E 16th Ave, Vancouver; focal species Steller's jay and Anna's hummingbird). Compiled 22 Nov 2026.

## Files
- `nootka_literature.csv`: one row per sourced value. Columns: species, trait, value_or_range, unit, source_citation, url, note.
  - `note` starts with **verified** when I read the number on the opened source page. **UNVERIFIED** marks a number I could not confirm on the page (for example, it came from a search summary, or it is my own arithmetic). **GAP** marks a trait with no value found.
  - Where a value is my calculation from raw data, the note says "computed by me" (Urban Tree Database medians, North Creek survival %).
- `build_csv.py`: script that writes the CSV (edit there, then rerun).
- `sources/` (not published): the raw HTML/PDF/text of the opened pages is kept privately for checking, since it is third-party content. Each CSV row carries the source citation and URL.

## Main sources
USDA Silvics of North America (5 trees); USDA FEIS (12 of the 16 species plus English ivy and Himalayan blackberry); E-Flora BC (Klinka indicator text, Illustrated Flora of BC heights); BC MoF Tree Species Compendium and Klinka et al. 2000 tolerance tables; Burke Herbarium (Washington flowering months); Urban Tree Database (McPherson et al. 2016); Hilbert et al. 2019 (urban tree mortality); BC Breeding Bird Atlas; E-Fauna BC; CWHR Steller's jay model; Marzluff et al. 2004.

## Coverage gaps
1. **Young height growth in urban or planted settings.** Only bigleaf maple has urban data (Longview, WA, Urban Tree Database). The other four trees have forest or plantation values only, and site index at 50 years is a best-forest-site upper bound. Shrubs, ferns and strawberry have no growth-rate data: only mature heights.
2. **Flowering months for coastal BC.** E-Flora only gives a USDA season ("Mid Spring"). Months come from the Burke Herbarium (Washington flora next door), FEIS and Silvics. No BC month-level source was found online. Pojar 1975, *Hummingbird flowers of BC*, is cited by FEIS but I did not open it.
3. **Annual mortality of young planted trees by species.** None of the sources gives a species-specific annual rate. Available evidence:
   - general urban rates (Hilbert et al. 2019: establishment-phase median about 6.6-7.0%/yr);
   - a W WA/OR modelling assumption of 1%/yr;
   - small restoration plantings in Washington: North Creek, a student report, and Hamlin Park, with survival counts over 1-3 seasons.
4. **Watering 2 vs 5 years.** No study compares the two. Guidance says 3 years (USDA Western WA/OR Tree Guide; Portland), with up to 5 years to establish. Clark & Kjelgren 1990 report close to 100% survival in Seattle with 2 years of irrigation, but that figure is a personal communication.
5. **Steller's jay.** Nest height is covered: 2.4-4.6 m (CWHR) and 3-9 m (Audubon), usually in a young conifer. No nest-tree DBH or canopy-cover threshold was found. The suburban vs wildland nest numbers from Vigallon & Marzluff 2005 are UNVERIFIED because the full text was blocked.
6. **Spread rates for ivy and blackberry.** Ivy has a BC value: 22 cm/month on the forest floor and 17 cm/month on trees (Larocque 2010, Victoria), plus "about 1 m/yr" in Stanley Park (press). Blackberry has PNW and Australian values only (7 m canes per season; a 5 m thicket in 2 years). No landscape-scale area-per-year spread rate was found for either.
7. **Windthrow of young urban trees in the PNW.** No rate was found. Available instead:
   - BC wind-resistance classes;
   - PNW Tree Failure Database counts, which are not normalised by population;
   - the Stanley Park 2006 event (41 ha);
   - storm frequency in Seattle: 6 storms over 50 kt in 30 years.
8. **Hummingbird use of winter-flowering plants.** Use is confirmed only by extension or press sources, for Mahonia x media, Camellia sasanqua, Arbutus unedo, Grevillea victoriae, Ribes malvaceum and Ribes sanguineum. For Viburnum x bodnantense, Jasminum nudiflorum, Sarcococca and Erica carnea, only the bloom period is confirmed; hummingbird use is UNVERIFIED. Invasiveness was checked against the ISCMV 2020 ranking only. None of the ornamentals are on it, but that does not prove they are safe.
9. **Conflicting shade-tolerance ratings.** For Sitka spruce, E-Flora and FEIS say intolerant, the BC compendium says medium and Silvics says tolerant. For bigleaf maple, BC and E-Flora say low while FEIS says moderate.
