# WSLR: Where Music Matters — 28 Years of Musical Taste

**Wesley Hunt | Data analytics portfolio | December 2026**

[**Explore the interactive Tableau story**](https://public.tableau.com/app/profile/wesley.hunt4515/viz/WSLRWhereMusicMatters28YearsofMusicalTaste/WSLRRadioSimulation)

WSLR is a personal passion project that simulates a radio station through personally curated musical choices. At its core is an annual countdown of my 50 favorite songs of the year, complemented by decade rankings and music awards. I started the project in 2009 and compiled the first ten chart years (1999–2008) retrospectively.

This analysis transforms a long-running personal archive into structured data, then examines how my tastes changed, which artists remained prominent, where a calculation diverged from my own judgment, and what it means for a song or artist to define a year.

| 28 chart years | 1,400 Top 50 entries | 200 curated decade ranks | 112 Big Four awards |
|:---:|:---:|:---:|:---:|
| 1999–2026 | plus 28 honorable mentions | plus 200 calculated ranks | across 75 primary artists |

![Static analytical overview computed from the packaged CSV data](images/analysis-overview.png)

*Static companion graphic, generated from the CSVs; the linked Tableau story contains the complete interactive dashboards.*

## Five chapters, one story

| Story point | Analytical focus | Finding |
|---|---|---|
| 1. Evolution of Music Taste | Genre mix, artist diversity, discovery, decade leaders and Song of the Year | Annual Top 50 lists contain 36–46 distinct primary artists; the mix of genres changes over time. |
| 2. Artist Loyalty | Career span, active chart years, decade representation and total appearances | King Gizzard & the Lizard Wizard leads with 17 Top 50 appearances. A long chart span is not the same as consistent annual representation. |
| 3. Personal Taste vs. Calculated Performance | Overlap, rank comparisons, and the largest differences | 75 of 100 songs overlap in the 2000s and 58 of 100 in the 2010s. Even a ranking methodology I designed did not capture my preferences perfectly. |
| 4. WSLR Awards: The Big Four | Award history, versatility, breakthrough success and Grand Slams | Coldplay leads with five awards. Turnstile swept all four categories in 2025; Fontaines D.C. completed a career Grand Slam in 2026. |
| 5. Conclusion | Synthesis and reflection | An artist can have several great songs across the years without ever having the defining song of a year. |

## How the project was built

1. Recover and inventory the 28 annual countdown documents, two curated decade Top 100 lists, two recovered calculated decade rankings, and Big Four award results.
2. Standardize song and artist credits, preserve original source text, assign stable identifiers, and record approved corrections without inventing missing material.
3. Validate year/rank coverage and join keys; distinguish original records, curated rankings, calculated rankings and provisional genre classifications.
4. Build 19 Tableau worksheets, four analytical dashboards and a conclusion; assemble and publish the final story.
5. Recheck the delivered CSVs with a repeatable Python validation script.

**Simulated weekly countdowns are excluded.** WSLR is not a real broadcast or a representative survey of music listeners; this is a longitudinal study of one person's curated musical tastes.

## Repository contents

| File / folder | Description |
|---|---|
| [data/WSLR_Year_End_Tableau.csv](data/WSLR_Year_End_Tableau.csv) | 1,428 annual ranking records (1,400 ranked entries and 28 Just Missing Out entries) |
| [data/WSLR_Year_End_Genres.csv](data/WSLR_Year_End_Genres.csv) | Same records, enriched with genre, classification basis and review status. |
| [data/WSLR_Decade_Comparison_Tableau.csv](data/WSLR_Decade_Comparison_Tableau.csv) | 267 unique decade/song comparison rows across two personal and two calculated Top 100 lists. |
| [data/WSLR_Big_Four_Awards_Tableau.csv](data/WSLR_Big_Four_Awards_Tableau.csv) | 112 confirmed award records and career-level fields. |
| [docs/methodology.md](docs/methodology.md) | Source history, analytical definitions, provenance and limitations. |
| [docs/data-dictionary.md](docs/data-dictionary.md) | Field-level guidance for all four CSVs. |
| [docs/validation-results.json](docs/validation-results.json) | Output of the reproducible checks. |
| [scripts/validate_data.py](scripts/validate_data.py) | Standard-library Python validation and summary. |
| [tableau/WSLRFull_With_Conclusion.twbx](tableau/WSLRFull_With_Conclusion.twbx) | Local five-dashboard packaged workbook with embedded extracts, saved before the final Story was assembled. The published link above is the final Story version. |

## Reproduce the data checks

With Python 3 installed, run from the root of this repository:

```bash
python scripts/validate_data.py
```

Run the optional preview script with Matplotlib installed:

```bash
python scripts/make_preview.py
```

The data are original WSLR record exports as of December 27, 2026, with documented corrections. Artist and song titles are identifiers—not audio recordings or lyrics. Source documents remain in the personal archive; filenames and original text are preserved in the CSVs. The author has not assigned a blanket open-data or code license.

**Tools:** Tableau Public, CSV, Python, historical source reconciliation, data quality validation, and data storytelling.

> The data tells the story. The music gives it meaning.
