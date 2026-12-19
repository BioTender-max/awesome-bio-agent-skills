"""Search the local v4 CSV, including pinned external entries, without network access."""

import argparse
import csv
import json
import textwrap
from pathlib import Path

INDEX = Path(__file__).resolve().parents[1] / 'bioskill_index_v4.csv'
SEARCH_FIELDS = ('skill_name', 'description', 'category', 'source_repo', 'repository', 'archive_path')
REQUIRED = {*SEARCH_FIELDS, 'access', 'alias_of', 'url', 'cli_name_collision'}


def search(rows, words, *, category='', source='', external=False):
    terms = set(' '.join(words).casefold().split())
    category, source = category.casefold(), source.casefold()
    matches = []
    for number, row in enumerate(rows, 2):
        if None in row or None in row.values():
            raise csv.Error(f'invalid column count in record {number}')
        if row['alias_of'] and not source:
            continue
        if external and not row['access'].startswith('external-'):
            continue
        if category and row['category'].casefold() != category:
            continue
        if source and source not in (row['source_repo'].casefold(), row['repository'].casefold()):
            continue
        text = ' '.join(row[field] for field in SEARCH_FIELDS).casefold()
        if all(term in text for term in terms):
            matches.append(row)

    def rank(row):
        title = row['skill_name'].casefold()
        return (-sum(term in title for term in terms), title, row['source_repo'], row['url'])

    return sorted(matches, key=rank)


def main(argv=None, index=INDEX):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('words', nargs='*', help='Match all terms, ignoring case. Title matches rank first.')
    parser.add_argument('--category', default='', help='Exact category key, e.g. visualization')
    parser.add_argument('--source', default='', help='Source key or owner/repo. Also shows aliases.')
    parser.add_argument('--external', action='store_true', help='Only external skills and collections')
    parser.add_argument('--limit', type=int, default=10, help='Maximum results (default 10)')
    parser.add_argument('--json', action='store_true', help='Print complete matching rows as a JSON array')
    args = parser.parse_intermixed_args(argv)
    if args.limit < 1:
        parser.error('--limit must be positive')

    try:
        with index.open(encoding='utf-8-sig', newline='') as stream:
            reader = csv.DictReader(stream, strict=True)
            if not REQUIRED.issubset(reader.fieldnames or ()):
                parser.error(f'{index} is missing required v4 columns')
            rows = search(reader, args.words, category=args.category,
                          source=args.source, external=args.external)
    except (OSError, UnicodeError, csv.Error) as error:
        parser.error(f'Cannot read {index}: {error}')

    results = rows[:args.limit]
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
        return
    print(f'Showing {len(results)} of {len(rows)} matches.')
    for row in results:
        print(f"\n{row['skill_name']} · {row['source_repo']} · {row['category']} · {row['access']}")
        print('  ' + textwrap.shorten(row['description'], width=160, placeholder='…'))
        print('  ' + row['url'])
        if row.get('external_license'):
            print(f"  License: {row['external_license']} · {row['license_url']}")
        if row.get('access_note'):
            print('  ' + row['access_note'])
        if row.get('source_status'):
            print(f"  Upstream {row['source_status']}")
        if row['alias_of']:
            print(f"  Alias of {row['alias_of']}")
        if row['cli_name_collision'] == 'yes':
            print('  Shared folder name. Choose one source per installation directory.')


if __name__ == '__main__':
    main()
