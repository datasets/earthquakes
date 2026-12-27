One earthquake, in Chile in 1960, released about a fifth of the energy of all the big earthquakes since 1900 put together. This dataset lists every earthquake of magnitude 6 or more recorded since 1900, about 15,000 of them, with time, location, depth and magnitude, and counts them by year, from the US Geological Survey's earthquake catalogue. It is updated weekly.

## What stands out

- **Big earthquakes are not becoming more frequent.** The world has had 13 or 14 earthquakes of magnitude 7 or more a year since 1900 (13.5 on average to 2025). The count varies from year to year, from 6 in 1980 to 24 in 1905, 1938 and 2010, with no long-term trend: about 14 a year in 1900-1949, 12 or 13 in 1950-1999 and 15 since 2000.
- **More small quakes are recorded, not more quakes.** The catalogue lists about 35 earthquakes of magnitude 6 or more a year in the 1900s and about 135 in the last decade, because seismographs now pick up quakes that once went unrecorded.
- **The largest was Chile in 1960.** The Valdivia earthquake of 22 May 1960 measured 9.5. Four more have reached 9 or more: Kamchatka 1952, Alaska 1964, Sumatra 2004 and Japan 2011. About 110 reached magnitude 8.

## Data

- `data/earthquakes-per-year.csv`: earthquakes of magnitude 6, 7 and 8 or more each year since 1900.
- `data/earthquakes.csv`: every magnitude 6+ earthquake since 1900: USGS event ID, time (UTC), latitude, longitude, depth, magnitude, magnitude type, place and review status. About 330 place names have a question mark where the USGS feed has lost a letter ("Shing?, Japan" for Shingū).

The current year is incomplete.

## Method and caveats

The data comes from the ANSS Comprehensive Earthquake Catalog (ComCat), which USGS compiles from its own network, regional networks and, for events before the 1970s, mainly the ISC-GEM Global Instrumental Earthquake Catalogue, which recomputed early locations and magnitudes. Magnitudes are mostly moment magnitudes, the scale seismologists now prefer; for early events many are converted from older scales. Magnitudes before 1973 are given to two decimals and later ones to one, so the counts round every magnitude to one decimal (`magnitude_rounded`) to treat old and new events alike; without that, old decades would be undercounted. The catalogue is thought to be close to complete for magnitude 7 and above for most of the period, less certainly before about 1918, and not complete for magnitude 6 in the early decades, so use the magnitude 7 counts for trends. Aftershocks are counted as separate earthquakes. Locations and magnitudes are revised as events are reviewed. Figures here are as of December 2026.

## Source and licence

US Geological Survey, [ANSS Comprehensive Earthquake Catalog](https://earthquake.usgs.gov/earthquakes/search/), from the FDSN event web service, retrieved 19 December 2026 and archived in `archive/`. USGS: "USGS-authored or produced data and information are considered to be in the U.S. Public Domain" ([copyrights and credits](https://www.usgs.gov/information-policies-and-instructions/copyrights-and-credits)). But most events before the 1970s come from the [ISC-GEM Global Instrumental Earthquake Catalogue](https://isc.ac.uk/iscgem/download.php) (doi:10.31905/D808B825), "Copyright (C) 2026 International Seismological Centre and GEM Foundation", which "you may use ... under the terms of the CC-BY-SA 3.0 (unported)". CC BY-SA 3.0 allows adaptations to be shared under later versions, so this compilation is published under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/): credit USGS and ISC-GEM, and share adaptations under the same licence.

## Upkeep

Living, updated weekly. A GitHub Action (`.github/workflows/update.yml`) re-downloads the catalogue every Tuesday (`scripts/fetch.sh`), rebuilds the CSVs (`scripts/build.py`) and commits them when they change, after a data check.
