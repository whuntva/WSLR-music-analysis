# Methodology and source provenance

## Scope and evidence

WSLR began in 2009. Annual records dated 1999–2008 were created retrospectively; records from 2009–2026 were curated contemporaneously. These are personal rankings, not audience ratings, streams, airplay counts or objective measures of popularity. The first ten years are analytically useful but must not be treated as ten contemporaneous observations.

| Evidence class | Included material | Completeness |
|---|---|---|
| Original annual records | 28 year-end documents, 1999–2026 | Every year has ranks 1–50 and one rank-51 honorable mention |
| Owner-curated decade records | Official personal 2000s and 2010s Top 100 lists | 100 positions each; exact submitted ranking retained |
| Historical calculated rankings | Recovered 2000s and 2010s calculated Top 100 outputs from WSLR_2000s_full.csv and WSLR_2010s_full.csv | 100 positions each; scores and source titles retained |
| Big Four award results | Confirmed WSLR award winner lists and annual No. 1 records | 28 years × 4 categories = 112 records |
| Genre enrichment | Editorial and limited source-informed classification | Complete coverage of broad categories, but mostly provisional |
| Weekly countdowns | Historical simulations and related reconstructed archives | Excluded, rather than inventing lost original records |

The 28 annual source documents are identified by filename in the `Source` field. The source archive is not bundled; `Original Line`, `Original Song` and `Original Credit` preserve the corresponding source material. The final annual and genre exports incorporate a later manual correction pass. `Record Status` flags approved corrections: 90 rows, including semantic credit/name corrections; this number is not a count of substantive rank changes. Two anachronistic entries were identified and corrected during owner review; overall results were not materially affected. No simulated weekly statistics are used.

## Record model and normalization

- Annual grain: one record per year and rank, keyed by `Record ID` (YE-year-rank). Ranks 1–50 form the default analytical population; rank 51 is a separate Just Missing Out entry. There are 1,428 rows including those honorable mentions, and 1,400 Top 50 rows.
- Year is the chart's year, not necessarily the release year. `Chart Decade` groups that year by decade. 1999 is the only 1990s year; the 2020s are observed only through 2026.
- `Credit` preserves the standardized full credit; `Primary Artist` is the normalized lead artist used in the analysis. Featured/co-credited acts are not counted separately in primary-artist charts. `Artist ID` and `Song ID` support stable identity. Original source strings remain separate.
- Genre enrichment is a one-to-one extension of annual data with the same Record IDs. Do not append the two annual datasets to one another or count their rows twice.
- Genre is a single broad category, not a complete description of an artist or song. Most classifications use an artist-style proxy; 4 rows are unresolved. The supplied review status and evidence fields disclose the limitations. Genre chart shares divide each year's Top 50 entries in a category by that year's total Top 50 entries. Multi-genre interpretations and release dates are not independently verified for every entry.

## Dashboard 1 — evolution

**Artist diversity:** count distinct Artist IDs among the year's Top 50 entries. This compares breadth of represented primary artists rather than musical diversity in all its dimensions.

**Artist discovery:** for each Artist ID, find its earliest Top 50 chart year. In that year it is a new artist; in subsequent years it is returning. This is discovery within this archive, not first career release, first listening or first airplay.

**Decade leaders:** count Top 50 records by primary artist and Chart Decade. The visible comparison excludes the single 1999 year and includes a partial 2020s period. Compare raw counts cautiously across unequal periods.

**Song of the Year:** filter annual chart Rank to 1. The winner is an editorial choice, not a commercial measure. None of the three decade appearance leaders won this award anywhere in the observed period.

## Dashboard 2 — artist loyalty

- **Four Decade Club:** count distinct chart decades containing at least one Top 50 entry; the four observed decades are 1990s (1999 only), 2000s, 2010s and 2020s (through 2026).
- **Chart longevity / career span:** last Top 50 chart year − first Top 50 chart year + 1. It includes gaps and is not a measure of uninterrupted chart appearances.
- **Active chart years:** distinct years with at least one Top 50 entry.
- **Total chart appearances:** number of Top 50 entries by primary artist; multiple songs in one year count as multiple appearances.

## Dashboard 3 — personal vs. calculated rankings

The two lists for each complete decade serve different purposes. The personally curated Top 100 is the owner's retrospective judgment. The calculated Top 100 was produced by an earlier scoring procedure using annual rankings and all-time aggregate information. The recovered files include original rank/score outputs; the precise original scoring weights are not independently verified in this release. No weighting formula is invented or retroactively applied to the corrected data. The analysis treats the recovered calculated rankings as frozen outputs.

The comparison dataset takes the union of both lists per decade, matched on normalized song and artist identifiers with original credits retained. It does not impute ranks for songs that appear in only one list.

- Shared songs: 75 in the 2000s and 58 in the 2010s.
- Each list has exactly 100 positions, so overlap percentages are shared count / 100, not shared count / union.
- `Rank Difference = Calculated Rank − Personal Rank` for shared songs. Positive = personally preferred; negative = calculated higher; zero = equal. Absolute difference measures magnitude.
- Scatterplot uses shared songs only. Rank 1 is best; it is not a popularity or interval-scale score.
- Decade Top 10 includes any song ranked 1–10 in either list.
- 17 personally curated records are unmatched to the annual archive. These are valid curated entries, not fabricated annual records. Six rows are linked with updated annual metadata. The comparison retains source labels and match statuses; historical calculated ranks have not been recomputed after the annual correction pass.

## Dashboard 4 — Big Four awards

Four categories, one award per category per year: Song of the Year, Album of the Year, Artist of the Year, and Breakthrough Artist. Results are confirmed against the owner's winner lists; annual No. 1 entries independently cross-check Song of the Year. `Award Count` is 1 per award, so career fields are repeated descriptive attributes and must not be summed across award records.

- **All-time awards leaders:** count individual award rows by primary Artist ID.
- **Award versatility:** count distinct award categories won by an artist and show category-level win counts.
- **Breakthrough Artist success:** only artists who won Breakthrough Artist qualify; one award per career. Other Big Four Wins = career wins − 1, including same-year awards. Zero is meaningful; newer winners have had less follow-up time. This is descriptive, not a causal claim about breakthrough awards.
- **Career Grand Slam:** an artist wins each of the four categories at least once. The completion year is the latest of the four first-win years.
- **Single-year sweep:** all four awards won in one year. Turnstile completed one in 2025. Fontaines D.C. earned its career Grand Slam over 2022, 2024 and 2026.

## Limitations and versioning

The data describe one curator. Results are shaped by editorial choices, genre labels, early retrospective reconstruction, and the observed time window. Artist-level charts omit featured acts as independent artists, and appearance counts are not listener counts. Decade comparisons cover only the two completed decade lists; no 2020s Top 100 or missing weekly data has been invented.

The four CSVs are the final saved Tableau source exports. The downloadable local workbook has four analytical dashboards and a text-based conclusion; the author assembled the Story afterward and published it. The published Tableau Public version is the authoritative presentation. The packaged workbook is not claimed to be the exact published Story export. No earlier master spreadsheet is distributed because it predates later annual-file revisions.
