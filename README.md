Where does Great Britain's electricity come from, and how fast has coal gone? This dataset gives electricity from each source (gas, coal, nuclear, wind, solar, biomass, hydro, imports and more) for every day since 2009, with yearly totals, shares and the carbon intensity of the grid, from the National Energy System Operator (NESO).

## What stands out

- **Coal has gone.** It supplied 42% of Britain's electricity in 2012 and none in 2025: the last coal plant, Ratcliffe-on-Soar, closed in September 2024.
- **Wind has overtaken gas.** On NESO's measure of the grid, wind supplied 30% of electricity in 2025 against 27% from gas, after first beating gas in 2024; in 2009 it supplied about 1%. Government figures for the whole UK, which also count industrial gas plants and leave out imports, still had [gas ahead in 2025](https://assets.publishing.service.gov.uk/media/688a28656478525675739051/DUKES_2025_Chapter_5.pdf), at 32% against 29.5% for wind.
- **The grid is much cleaner.** Each kilowatt hour produced about 460 grams of CO2 in 2009 and 130 in 2025, a fall of more than two-thirds.
- **Imports matter more.** Imports through undersea cables supplied 15% of electricity in 2025, against 2% in 2009. NESO does not subtract exports; net of them, imports were nearer 10% in 2025.

## Data

- `data/annual.csv`: one row per complete year: electricity from each source in terawatt hours, the total, the share of the main sources and average carbon intensity.
- `data/daily.csv`: one row per day: electricity from each source in gigawatt hours, the total and average carbon intensity. The latest day may be partial (see `half_hours`).

NESO publishes the data every half-hour; that file, about 65 MB, is linked under Source and licence.

## Method and caveats

NESO reports average output in megawatts for each half-hour; this dataset converts it to energy and adds it up by day and year (UTC). The total is NESO's generation figure: output from the transmission network, NESO's estimates for small wind and solar, and imports. NESO counts imports as flows into Great Britain and sets exports and pumping to zero rather than subtracting them, so the total is not demand. Shares are shares of that total, as NESO calculates them; government statistics for the whole UK use a different base and give different shares (coal about 39% in 2012, for example). Wind and solar on local distribution networks are NESO estimates. The solar column covers only those small installations: transmission-connected solar farms and batteries are counted in `other`, so solar's true share is somewhat higher. Biomass is reported separately only from November 2017; before then it is in `other`. NESO cleans and revises recent data. From March 2026 NESO's carbon intensity runs higher relative to the fuel mix than before (about 600 to 700 grams per kilowatt hour of gas output, against about 500), with no change in method announced; the gap narrows from November 2026. Compare 2026 values with care. After the last coal plant closed, a few days show tiny amounts of coal (under 1 GWh).

## Source and licence

National Energy System Operator (NESO), [Historic GB Generation Mix](https://www.neso.energy/data-portal/historic-generation-mix), half-hourly since 1 January 2009, retrieved 19 December 2026. Licensed under the [NESO Open Data Licence](https://www.neso.energy/data-portal/ngeso-open-licence), modelled on the Open Government Licence: free to copy, adapt and use commercially, with the attribution statement "Supported by National Energy SO Open Data". The licence text is archived in `archive/`.

Supported by National Energy SO Open Data.

## Upkeep

Living, updated weekly. A GitHub Action (`.github/workflows/update.yml`) downloads the NESO file every Monday (`scripts/fetch.sh`), rebuilds the CSVs (`scripts/build.py`) and commits them when they change, after a data check. The figures quoted above are for 2025 and change only when a new complete year is added.
