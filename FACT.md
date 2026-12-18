# Fact check

Reviewer: fresh Claude Opus subagent (Codex out of quota), 19 December 2026, independent of the wrangler.

Round 1: every row and per-year count matched the USGS download; live counts agreed. PASS WITH FIXES. Fixed: magnitudes before 1973 carry two decimals, so threshold counts undercounted early decades and produced a spurious upward M7 trend; the query now starts at 5.95 and all counts use magnitudes rounded half up to one decimal (new `magnitude_rounded` column), which removes the trend (slope +0.5 a century); figures recomputed (13.5 a year, 6 to 24, about 135 M6 a year recently, 108 M8+); licence changed from US-PD to CC BY-SA 4.0 because about half the rows come from ISC-GEM (CC BY-SA 3.0); automatic-status, completeness, proxy-magnitude and depth wording corrected.
Round 2 (fresh Opus subagent): all fixes verified (counts recomputed, no trend: OLS t=0.50, Mann-Kendall p=0.40; licence reasoning sound). Wording: 24 also in 1905 and 1938; applied. PASS.
