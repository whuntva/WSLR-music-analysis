"""Validate the four delivered WSLR exports; no third-party packages required."""
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def read(name):
    with (ROOT / 'data' / name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

def require(condition, message):
    if not condition:
        raise ValueError(message)

def validate():
    annual = read('WSLR_Year_End_Tableau.csv')
    genres = read('WSLR_Year_End_Genres.csv')
    decades = read('WSLR_Decade_Comparison_Tableau.csv')
    awards = read('WSLR_Big_Four_Awards_Tableau.csv')

    years = set(range(1999, 2027))
    by_year = defaultdict(list)
    for row in annual:
        year, rank = int(row['Chart Year']), int(row['Rank'])
        by_year[year].append(rank)
        require(row['Artist ID'] and row['Song ID'] and row['Source'], 'Missing identity/provenance')
        require(int(row['Chart Decade']) == year // 10 * 10, 'Incorrect chart decade')
        require(row['Collection Method'] == ('Retrospective' if year < 2009 else 'Contemporaneous'), 'Incorrect collection method')
        require(row['Entry Type'] == ('Top 50' if rank <= 50 else 'Just Missing Out'), 'Incorrect entry type')
    require(set(by_year) == years, 'Incorrect year coverage')
    require(all(sorted(ranks) == list(range(1, 52)) for ranks in by_year.values()), 'Incomplete or duplicated annual ranks')
    annual_by_id = {r['Record ID']: r for r in annual}
    require(len(annual_by_id) == len(annual) == 1428, 'Duplicate annual record ID or incorrect row count')
    top = [r for r in annual if r['Entry Type'] == 'Top 50']
    require(len(top) == 1400, 'Incorrect ranked entry count')
    genre_by_id = {r['Record ID']: r for r in genres}
    require(len(genres) == len(genre_by_id) == len(annual), 'Incorrect genre record coverage')
    require(genre_by_id.keys() == annual_by_id.keys(), 'Genre join mismatch')
    for i, row in annual_by_id.items():
        require(all(genre_by_id[i][k] == v for k,v in row.items()), f'Genre base row differs: {i}')
        require(genre_by_id[i]['Primary Genre'] and genre_by_id[i]['Genre Review Status'], 'Missing genre label/review status')

    require(len(decades) == len({r['Comparison ID'] for r in decades}) == 267, 'Incorrect decade comparison grain')
    overlap = {}
    for decade in ('2000','2010'):
        subset = [r for r in decades if r['Decade'] == decade]
        for col in ['Personal Rank','Calculated Rank']:
            require(sorted(int(r[col]) for r in subset if r[col]) == list(range(1,101)), f'{decade}: missing or duplicate {col}')
        statuses = Counter(r['List Status'] for r in subset)
        overlap[decade] = dict(statuses)
        for r in subset:
            p,c = r['Personal Rank'],r['Calculated Rank']
            require(r['List Status'] == ('Both Lists' if p and c else 'Personal Only' if p else 'Calculated Only'), 'Incorrect comparison status')
            if p and c:
                delta = int(c)-int(p)
                require(int(r['Rank Difference']) == delta and int(r['Absolute Rank Difference']) == abs(delta), 'Incorrect rank difference')
                require(r['Rank Preference'] == ('Personal Higher' if delta>0 else 'Calculated Higher' if delta<0 else 'Equal Rank'), 'Incorrect rank preference')
            else:
                require(not r['Rank Difference'] and not r['Absolute Rank Difference'], 'Unranked song assigned a rank difference')
            if r['Annual Record ID']:
                require(r['Annual Record ID'] in annual_by_id, 'Broken annual record reference')
    require(overlap['2000']['Both Lists'] == 75 and overlap['2010']['Both Lists'] == 58, 'Unexpected overlap')

    cats = {'Song of the Year','Album of the Year','Artist of the Year','Breakthrough Artist'}
    require(len(awards) == len({r['Record ID'] for r in awards}) == 112, 'Incorrect award count or duplicate ID')
    require(Counter((int(r['Year']),r['Award']) for r in awards) == Counter({(y,c):1 for y in years for c in cats}), 'Award year/category coverage differs')
    wins = defaultdict(list)
    for r in awards:
        wins[r['Artist ID']].append(r)
        require(r['Award Count'] == '1' and r['Status'] == 'Confirmed', 'Unexpected award status/count')
        if r['Award'] == 'Song of the Year':
            a = annual_by_id[r['Annual Record ID']]
            require(a['Rank']=='1' and a['Chart Year']==r['Year'] and a['Song ID']==r['Song ID'] and a['Artist ID']==r['Artist ID'], 'Song award does not match yearly #1')
    slams = {}
    sweeps = []
    for artist, rows in wins.items():
        by_category = defaultdict(list)
        by_award_year = defaultdict(set)
        for r in rows:
            by_category[r['Award']].append(int(r['Year']))
            by_award_year[r['Year']].add(r['Award'])
        require(len(by_category['Breakthrough Artist']) <= 1, 'Multiple breakthrough wins for same artist')
        actual_categories = {c for c,v in by_category.items() if v}
        slam = actual_categories == cats
        for r in rows:
            require(int(r['Career Big Four Wins']) == len(rows), 'Incorrect career win count')
            require(int(r['Career Award Categories Won']) == len(actual_categories), 'Incorrect career category count')
            require(r['Career Grand Slam'] == ('Yes' if slam else 'No'), 'Incorrect Grand Slam flag')
            require(int(r['Big Four Wins in Year']) == len(by_award_year[r['Year']]), 'Incorrect annual award count')
        if slam:
            completion=max(min(v) for v in by_category.values())
            require(all(r['Grand Slam Completion Year']==str(completion) for r in rows), 'Incorrect Grand Slam completion year')
            slams[rows[0]['Primary Artist']] = completion
        sweeps.extend({'artist':rows[0]['Primary Artist'],'year':int(y)} for y,cs in by_award_year.items() if cs==cats)
    diversity = {str(y): len({r['Artist ID'] for r in top if int(r['Chart Year'])==y}) for y in sorted(years)}
    leaders = {d:Counter(r['Primary Artist'] for r in top if r['Chart Decade']==d).most_common(1)[0] for d in ('2000','2010','2020')}
    award_song_artists = {r['Primary Artist'] for r in awards if r['Award']=='Song of the Year'}
    require(not any(v[0] in award_song_artists for v in leaders.values()), 'Unexpected Song of the Year winner among decade leaders')
    return {
        'validation': 'PASS',
        'annual_rows':len(annual), 'top_50_entries':len(top),
        'honorable_mentions':len(annual)-len(top),
        'annual_years':len(years), 'source_documents':len({r['Source'] for r in annual}),
        'collection_method_all_rows':dict(Counter(r['Collection Method'] for r in annual)),
        'record_status_all_rows':dict(Counter(r['Record Status'] for r in annual)),
        'distinct_primary_artists_top_50':len({r['Artist ID'] for r in top}),
        'artist_diversity_range':[min(diversity.values()),max(diversity.values())],
        'artist_diversity_by_year':diversity,
        'all_time_appearance_leaders':Counter(r['Primary Artist'] for r in top).most_common(5),
        'decade_appearance_leaders':leaders,
        'genre_rows':len(genres), 'genre_review_status_all_rows':dict(Counter(r['Genre Review Status'] for r in genres)),
        'decade_comparison_rows':len(decades), 'decade_overlap':overlap,
        'decade_annual_link_status':dict(Counter(r['Annual Link Status'] for r in decades)),
        'award_rows':len(awards),'winning_primary_artists':len(wins),
        'award_leaders':Counter(r['Primary Artist'] for r in awards).most_common(5),
        'career_grand_slams':slams,'single_year_sweeps':sweeps,
        'scope_note':'Validation checks the final CSVs; it does not independently verify each original release date, genre label, source document, or historical calculated score.',
    }

if __name__=='__main__':
    print(json.dumps(validate(), indent=2, ensure_ascii=False))
