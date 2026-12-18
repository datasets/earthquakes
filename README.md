Are earthquakes getting more common? This dataset lists every earthquake of magnitude 6 or more recorded since 1900, about 14,500 of them, with time, location, depth and magnitude, and counts them by year, from the US Geological Survey's earthquake catalogue. It is updated weekly.

## What stands out

- **Big earthquakes are not becoming more frequent.** The world has had about 13 earthquakes of magnitude 7 or more a year since 1900 (12.8 on average to 2025). The count varies from year to year, from 4 in 1930 to 24 in 2010, with no long-term trend.
- **More small quakes are recorded, not more quakes.** The catalogue lists about 35 magnitude-6 earthquakes a year in the 1900s and about 150 today, because seismographs now pick up quakes that once went unrecorded.
- **The largest was Chile in 1960.** The Valdivia earthquake of 22 May 1960 measured 9.5. Four more have reached 9 or more: Kamchatka 1952, Alaska 1964, Sumatra 2004 and Japan 2011. About 100 reached magnitude 8.

## Data

- `data/earthquakes-per-year.csv`: earthquakes of magnitude 6, 7 and 8 or more each year since 1900.
- `data/earthquakes.csv`: every magnitude 6+ earthquake since 1900: USGS event ID, time (UTC), latitude, longitude, depth, magnitude, magnitude type, place and review status.

The current year is incomplete.

## Method and caveats

The data comes from the ANSS Comprehensive Earthquake Catalog (ComCat), which USGS compiles from its own network, regional networks and, for events before the 1970s, mainly the ISC-GEM Global Instrumental Earthquake Catalogue, which recomputed early locations and magnitudes. Magnitudes are mostly moment magnitudes, the scale seismologists now prefer; older events may use other scales. The catalogue is thought to be complete for magnitude 7 and above since 1900, but not for magnitude 6 in the early decades, so use the magnitude 7 counts for trends. Locations and magnitudes are revised as events are reviewed, and a few recent events are still automatic.

## Source and licence

US Geological Survey, [ANSS Comprehensive Earthquake Catalog](https://earthquake.usgs.gov/earthquakes/search/), from the FDSN event web service, retrieved 19 December 2026 and archived in `archive/`. USGS: "USGS-authored or produced data and information are considered to be in the U.S. Public Domain" ([copyrights and credits](https://www.usgs.gov/information-policies-and-instructions/copyrights-and-credits)). Events from the ISC-GEM catalogue should also be credited to it: International Seismological Centre, ISC-GEM Global Instrumental Earthquake Catalogue.

## Upkeep

Living, updated weekly. A GitHub Action (`.github/workflows/update.yml`) re-downloads the catalogue every Tuesday (`scripts/fetch.sh`), rebuilds the CSVs (`scripts/build.py`) and commits them when they change, after a data check.
