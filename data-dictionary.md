# Data dictionary

All files are UTF-8 CSV exports with headers. Empty values mean unavailable or not applicable, not zero. The following fields are grouped by analytical role and retain their original export names.

## WSLR_Year_End_Tableau.csv

| Fields | Definition |
|---|---|
| Record ID | Unique annual record identifier; primary key |
| Chart Year, Chart Decade | Year of the countdown and decade grouping |
| Rank, Entry Type | Annual position; Top 50 (1–50), or Just Missing Out (51) |
| Song ID, Song | Stable song identifier and standardized song title |
| Artist ID, Primary Artist | Stable lead-artist identifier and standardized primary artist |
| Credit | Standardized full credit, including features where recorded |
| Original Song, Original Credit, Original Line | Source song, credit and original source text |
| Record Status | Original or Approved correction |
| Source | Original annual countdown filename |
| Collection Method | Retrospective (1999–2008) or Contemporaneous (2009–2026) |

## WSLR_Year_End_Genres.csv

Contains every annual field above, unchanged, plus:

| Fields | Definition |
|---|---|
| Primary Genre | Broad, mutually exclusive category assigned for this comparison |
| Subgenre | More specific style label where available |
| Genre Review Status | Confidence/review classification; mostly provisional |
| Genre Classification Basis | Reason for assignment, including artist-style proxy or editorial classification |
| Genre Evidence URL | Source URL where evidence was recorded; empty does not mean externally verified |

## WSLR_Decade_Comparison_Tableau.csv

| Fields | Definition |
|---|---|
| Comparison ID, Decade | Unique comparison-row ID and decade (2000 or 2010) |
| Song ID, Song, Artist ID, Primary Artist, Credit | Standardized song and primary/full artist identity |
| List Status | Both Lists, Personal Only, or Calculated Only |
| Personal Ranked, Calculated Ranked | Inclusion flags for the respective Top 100 |
| Personal Rank, Calculated Rank | Positions 1–100 when listed; blank otherwise |
| Rank Difference, Absolute Rank Difference | Calculated minus personal rank and absolute magnitude; blank for nonshared songs |
| Rank Preference | Personal Higher, Calculated Higher, Equal Rank, or Not Comparable |
| Calculated Decade Score | Recovered historical score, not freshly computed |
| Annual Record ID, Annual Chart Year, Annual Rank | Linked annual record and source year/rank when available |
| Annual Link Status | Matched, Matched - annual metadata updated, or Unmatched to annual records |
| Personal Record ID, Calculated Record ID | Identifiers in the two original decade lists |
| Original Song ID | Original relationship identifier retained during matching |
| Personal Original Artist, Personal Original Song | Submitted owner-list credit and song |
| Calculated Source Artist, Calculated Source Song | Historical calculated-list credit and song |
| Personal Source, Calculated Source | Source list or source file name |
| Personal Match Status, Calculated Match Status | Matching/review outcomes for each source |

## WSLR_Big_Four_Awards_Tableau.csv

| Fields | Definition |
|---|---|
| Record ID, Year, Award | Unique award record identifier; ceremony year and category |
| Artist ID, Primary Artist, Original Credit | Normalized artist identity and original winner credit |
| Award Work, Song ID | Winning work (song/album), and song identifier where applicable |
| Original Winner Text | Original source winner description |
| Status, Source, Source Correction | Confirmation status, recovered source and approved correction note |
| Annual Record ID, Current Song Credit | Link to annual record and current song credit for song award |
| Award Decade, Award Count | Year grouping and count (one per award row) |
| Career Big Four Wins, Career Award Categories Won | Artist-level total wins and distinct categories; repeated on rows, do not sum |
| Big Four Wins in Year | Artist's award count in that calendar year, repeated on rows |
| Career Grand Slam, Grand Slam Completion Year | Whether all four categories have ever been won and completion year |
| Single Year Sweep | Indicates a year in which all four categories were won by the artist |
| First Song Award Year, First Album Award Year, First Artist Award Year, First Breakthrough Award Year | Earliest winner year in each category |
| First Big Four Award Year, Most Recent Big Four Award Year | Earliest and latest observed award winner year |

### Safe relationships

- Annual → genres: one to one on Record ID. Identical base fields; use genres as an enriched alternative, not a duplicate fact table.
- Decades → annual: optional on Annual Record ID. Do not force unmatched curated entries to a fabricated annual rank.
- Awards → annual: optional on Annual Record ID, principally the Song of the Year category.
- Artist ID is suitable for artist-level grouping across subject areas; joining raw fact rows directly by Artist ID can multiply records. Aggregate each subject first.
