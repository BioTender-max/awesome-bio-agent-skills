"""Build the local, CLI and combined catalogs from the reviewed metadata. Python 3.9+."""

import argparse
import csv
import hashlib
import html
import io
import json
import re
import sys
import textwrap
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HUB = 'bio-agent-skills-hub'
FIELDS = ['skill_name', 'folder_name', 'source_repo', 'category', 'description',
          'file_count', 'archive_path']
EXTRA = ['access', 'alias_of', 'repository', 'source_status', 'upstream_ref', 'url',
         'cli_name_collision', 'external_license', 'license_url', 'access_note']
CATEGORIES = {
    'literature': 'Literature and Scientific Writing',
    'research-data': 'Research Data and Reproducibility',
    'genomics': 'Genomics',
    'proteomics': 'Proteomics',
    'single-cell': 'Single-Cell Analysis',
    'biology-other': 'Biology and AI',
    'clinical': 'Clinical and Medical',
    'transcriptomics': 'Transcriptomics',
    'database-query': 'Database Query',
    'multi-omics': 'Multi-Omics Integration',
    'bioinformatics-general': 'Bioinformatics Utilities',
    'visualization': 'Visualization',
    'workflow': 'Workflow Orchestration',
    'epigenomics': 'Epigenomics',
    'pathway': 'Pathway Analysis',
    'metagenomics': 'Metagenomics',
    'protein-design': 'Protein Design',
}
SLUG = re.compile(r'[a-zA-Z0-9][a-zA-Z0-9_.+-]*')
LABELS = {'local': 'Local', 'hub': 'Parent hub', 'upstream-required': 'Requires upstream',
          'external-skill': 'External', 'external-collection': 'External collection'}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def inventory(root):
    """Group files by nearest SKILL.md and compare complete directories, including assets."""
    skills = root / 'skills'
    paths = []
    for file in skills.rglob('*'):
        require(not file.is_symlink(), f'Unexpected symlink: {file}')
        if file.is_file() and file.name != '.DS_Store' and '__pycache__' not in file.parts:
            paths.append(file.relative_to(skills))
    folders = {p.parent for p in paths if p.name == 'SKILL.md'}
    counts = Counter()
    trees = {folder: hashlib.sha256() for folder in folders}
    for path in sorted(paths):
        owners = [parent for parent in path.parents if parent in folders]
        if not owners:
            continue
        counts[owners[0].as_posix()] += 1
        file = skills / path
        digest = hashlib.sha256()
        with file.open('rb') as stream:
            for block in iter(lambda: stream.read(1024 * 1024), b''):
                digest.update(block)
        for parent in owners:
            tree = trees[parent]
            tree.update(path.relative_to(parent).as_posix().encode('utf-8') + b'\0')
            tree.update(digest.digest())
    groups = defaultdict(list)
    for folder, tree in trees.items():
        groups[tree.digest()].append(folder.as_posix())
    aliases = {}
    for paths in groups.values():
        canonical = min(paths, key=lambda p: (len(p), p))
        aliases.update({p: canonical for p in paths if p != canonical})
    return counts, aliases


def metadata(source):
    return dict(repository=source['repository'], source_status=source.get('status', ''),
                upstream_ref=source.get('revision', ''))


def read_local(root, sources):
    counts, aliases = inventory(root)
    rows = {}
    with (root / 'bioskill_index_v3.csv').open(encoding='utf-8', newline='') as stream:
        reader = csv.DictReader(stream)
        require(reader.fieldnames == FIELDS, 'Unexpected v3 columns or encoding')
        for row in reader:
            line = reader.line_num
            require(None not in row and all(v and v.strip() for k, v in row.items()
                                            if k != 'file_count'), f'Invalid v3 row {line}')
            key, source, folder = row['archive_path'], row['source_repo'], row['folder_name']
            require(key not in rows, f'Duplicate v3 path: {key}')
            require(source in sources and SLUG.fullmatch(folder), f'Invalid source or folder: {key}')
            parent = source == folder == key == HUB
            require(parent or key == f'{source}/{folder}', f'Unexpected v3 path: {key}')
            require(key in counts, f'Missing local SKILL.md: {key}')
            access = 'hub' if parent else 'local'
            if sources[source].get('requires_upstream'):
                access = 'upstream-required'
            row.update(file_count=str(counts[key]), access=access, alias_of=aliases.get(key, ''),
                       url=f'skills/{key}/SKILL.md', **metadata(sources[source]))
            rows[key] = row
    missing = sorted(counts.keys() - rows.keys())
    require(not missing, f'Unindexed SKILL.md folders: {missing}')
    # The CLI selects by source/folder but installs into just the folder name.
    names = Counter(r['folder_name'].casefold() for r in rows.values() if r['access'] != 'hub')
    for row in rows.values():
        conflict = row['access'] != 'hub' and names[row['folder_name'].casefold()] > 1
        row['cli_name_collision'] = 'yes' if conflict else ''
    return [rows[key] for key in sorted(rows)]


def valid_external_path(path):
    return all(SLUG.fullmatch(part) or part == '.agents' for part in path.split('/'))


def external_rows(entries, sources):
    seen = set()
    rows = []
    for item in entries:
        key, path = item['source'], item['path']
        source = sources[key]
        # Fresh links must not assign their revision to a pre-existing local snapshot.
        ref = source.get('external_revision', source.get('revision', ''))
        require(re.fullmatch('[0-9a-f]{40}', ref), f'Pin an upstream commit for {key}')
        require(valid_external_path(path), f'Invalid path: {path}')
        require(item['kind'] in ('skill', 'collection'), f'Unknown external kind: {path}')
        url = f"https://github.com/{source['repository']}/tree/{ref}/{path}"
        require(url not in seen, f'Duplicate external entry: {url}')
        seen.add(url)
        label = item.get('license', source.get('license', ''))
        proof = item.get('license_path', source.get('license_path', 'LICENSE'))
        require(label.strip() and label[0].isalnum() and valid_external_path(proof),
                f'Missing license or invalid license path for {key}/{path}')
        note = item.get('note', '')
        require(not note.lstrip().startswith(('=', '+', '-', '@')), f'Invalid note: {path}')
        reference = f"https://github.com/{source['repository']}/blob/{ref}/{proof}"
        provenance = metadata(source)
        provenance['upstream_ref'] = ref
        rows.append(dict(skill_name=item['name'], folder_name='', source_repo=key,
                         category=item['category'], description=item['description'],
                         archive_path='', file_count='', access='external-' + item['kind'],
                         alias_of='', url=url, cli_name_collision='', external_license=label,
                         license_url=reference, access_note=note, **provenance))
    return sorted(rows, key=lambda r: r['url'])


def csv_text(rows, fields):
    # The published CLI splits CSV into physical lines before parsing the columns.
    out = io.StringIO(newline='')
    writer = csv.DictWriter(out, fieldnames=fields, extrasaction='ignore', lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()


def cell(value):
    text = html.escape(value, quote=False)
    return re.sub(r'([\\*_`\[\]|])', r'\\\1', text)


def listing(category, rows):
    lines = [f'# {CATEGORIES[category]}', '',
             '[All categories](../../README.md#browse-by-topic) · [Catalog guide](../CATALOG.md)', '',
             'Identical local folders appear once. External entries open a pinned upstream version.',
             'For a shared folder name, install only one source per destination.',
             '', '| Skill | Source | Access | Summary |', '| --- | --- | --- | --- |']
    for row in sorted(rows, key=lambda r: (r['skill_name'].casefold(), r['source_repo'])):
        url = ('../../' if row['archive_path'] else '') + row['url']
        label = LABELS[row['access']]
        if row['source_status']:
            label += ' · upstream ' + row['source_status']
        if row['cli_name_collision']:
            label += ' · shared folder name'
        desc = textwrap.shorten(row['description'], width=175, placeholder='…')
        lines.append(f"| [{cell(row['skill_name'])}]({url}) | `{row['source_repo']}` "
                     f"| {label} | {cell(desc)} |")
    return '\n'.join(lines) + '\n'


def external_page(sources, links):
    keys = sorted({row['source_repo'] for row in links})
    lines = ['# External resources', '', '[Back to the directory](../README.md#sources)', '',
             'These links open a fixed upstream version. The bioskill CLI lists local folders only.',
             'A collection counts once. License links show the upstream terms for the listed material.',
             'Data, services and bundled components may have separate terms.', '',
             ' · '.join(f'[{key}](#{key})' for key in keys)]
    for source in keys:
        info = sources[source]
        group = [row for row in links if row['source_repo'] == source]
        repo, rev = info['repository'], group[0]['upstream_ref']
        lines.extend(['', f'## {source}', '',
                      f'[{repo} · {rev[:7]}](https://github.com/{repo}/tree/{rev})', '',
                      '| Entry | Summary and requirements | License |', '| --- | --- | --- |'])
        for row in group:
            kind = ' (collection)' if row['access'] == 'external-collection' else ''
            summary = (row['description'] + ' ' + row['access_note']).strip()
            lines.append(f"| [{cell(row['skill_name'])}]({row['url']}){kind} | {cell(summary)} "
                         f"| [{cell(row['external_license'])}]({row['license_url']}) |")
    return '\n'.join(lines) + '\n'


def section(text, key, lines):
    start, end = f'<!-- {key}:start -->', f'<!-- {key}:end -->'
    require(text.count(start) == text.count(end) == 1 and text.index(start) < text.index(end),
            f'Expected one {key} section in README.md')
    return text.split(start)[0] + start + '\n\n' + '\n'.join(lines) + '\n\n' + end + text.split(end)[1]


def table(headers, body):
    widths = [max(map(len, column)) for column in zip(headers, *body)]

    def line(values):
        return '| ' + ' | '.join(s.ljust(n) for s, n in zip(values, widths)) + ' |'

    return [line(headers), line(['-' * n for n in widths]), *map(line, body)]


def source_page(root, key, info, rows):
    """Preserve the bilingual introduction on the existing per-source index pages."""
    path = f'skills/{key}/README.md'
    file = root / path
    if not file.exists():
        return
    text = file.read_text(encoding='utf-8')
    if '<!-- source-list:' not in text:
        return
    repo = info['repository']
    status = info.get('status', '')
    source = f'[{repo}](https://github.com/{repo})' if status != 'unavailable' else f'`{repo}`'
    if status:
        source += ' · upstream ' + status
    lines = [f'{len(rows)} local · {source} · [All topics](../../README.md#browse-by-topic)',
             '', '## Skills List', '', '| 文件夹 · Folder | 主题 · Topic | 描述 · Description |',
             '| --- | --- | --- |']
    for row in rows:
        slug = row['folder_name']
        desc = textwrap.shorten(row['description'], width=160, placeholder='…')
        if row['alias_of']:
            desc = 'Same files as ' + row['alias_of'] + '.'
        lines.append(f"| [`{slug}`]({slug}/SKILL.md) | {CATEGORIES[row['category']]} | {cell(desc)} |")
    yield path, section(text, 'source-list', lines)


def pages(root, sources, local, links):
    yield 'docs/EXTERNAL.md', external_page(sources, links)
    canonical = [row for row in local if not row['alias_of']]
    cli = [row for row in local if row['access'] != 'hub']
    readme = (root / 'README.md').read_text(encoding='utf-8')
    readme = section(readme, 'summary', [
        '<p align="center">',
        f'  <strong>{len(canonical):,}</strong>&nbsp;local&nbsp;folders&nbsp;·&nbsp;'
        f'<strong>{len(links):,}</strong>&nbsp;external&nbsp;entries',
        f'  &emsp; <strong>{len(CATEGORIES)}</strong>&nbsp;topics&nbsp;·&nbsp;'
        f'<a href="#sources"><strong>{len(sources)}</strong>&nbsp;sources</a>',
        '</p>',
    ])
    topics = []
    for key, title in CATEGORIES.items():
        group = [r for r in canonical if r['category'] == key]
        external = [r for r in links if r['category'] == key]
        require(group or external, f'Empty category: {key}')
        path = f'docs/catalog/{key}.md'
        yield path, listing(key, group + external)
        topics.append((f'[{title}]({path})', str(len(group)), str(len(external))))
    readme = section(readme, 'topics', table(('Topic', 'Local', 'External'), topics))
    counts = Counter(r['source_repo'] for r in local)
    linked = Counter(r['source_repo'] for r in links)
    lines = []
    for key in sorted(sources, key=lambda k: (-counts[k], -linked[k], k)):
        info = sources[key]
        repo = info['repository']
        status = info.get('status', '')
        name = f'[{repo}](https://github.com/{repo})' if status != 'unavailable' else f'`{repo}`'
        if counts[key]:
            yield from source_page(root, key, info, [r for r in local if r['source_repo'] == key])
        details = 'Upstream ' + status if status else ''
        if info.get('requires_upstream'):
            details = 'Requires upstream'
        if counts[key]:
            details = (details + ' · ' if details else '') + f'[Browse files](skills/{key}/)'
        if linked[key]:
            details += (' · ' if details else '') + f'[View links](docs/EXTERNAL.md#{key})'
        lines.append((name, str(counts[key]), str(linked[key]), details))
    readme = section(readme, 'sources', [
        '<details>',
        f'<summary><strong>Browse all {len(sources)} source repositories</strong></summary>',
        '',
        'Local counts include aliases to preserve each source’s original paths.',
        '',
        *table(('Source', 'Local', 'External', 'Notes'), lines),
        '',
        '</details>',
    ])
    upstream = sum(r['access'] == 'upstream-required' for r in local)
    readme = section(readme, 'coverage', [
        f"The CSV lists all {len(local):,} local paths, including {len(local) - len(canonical)} "
        f"aliases. Topic pages count identical folders once. The CLI lists {len(cli):,} paths "
        f"because it skips the parent hub. Of the local entries, {upstream} require upstream files."
    ])
    yield 'README.md', readme


def build(root):
    sources = json.loads((root / 'catalog/sources.json').read_text(encoding='utf-8'))
    for slug, source in sources.items():
        parts = source['repository'].split('/')
        require(SLUG.fullmatch(slug) and len(parts) == 2 and all(SLUG.fullmatch(p) for p in parts),
                f'Invalid source: {slug}')
        require(source.get('status', '') in ('', 'archived', 'unavailable'), f'Bad status: {slug}')
    local = read_local(root, sources)
    links = external_rows(json.loads((root / 'catalog/external.json').read_text(encoding='utf-8')), sources)
    all_rows = local + links
    mixed = {r['source_repo'] for r in local} & {r['source_repo'] for r in links}
    for key in mixed:
        require('external_revision' in sources[key], f'Pin external_revision separately for {key}')
    bundled = {(r['repository'].casefold(), r['folder_name'].casefold()) for r in local}
    for row in links:
        require((row['repository'].casefold(), row['skill_name'].casefold()) not in bundled,
                f"Already bundled from this source: {row['skill_name']}")
    for row in all_rows:
        require(row['category'] in CATEGORIES, f"Unknown category: {row['category']}")
        for value in row.values():
            require('\n' not in value and '\r' not in value, f"Multiline field: {row['skill_name']}")
        for field in ('skill_name', 'description'):
            require(row[field].strip() and not row[field].lstrip().startswith(('=', '+', '-', '@')),
                    f"Invalid {field} for {row['url']}")
    require(set(sources) == {r['source_repo'] for r in all_rows}, 'Unused source in catalog/sources.json')
    yield 'bioskill_index_v3.csv', csv_text(local, FIELDS)
    yield 'bioskill_index_v2.csv', csv_text((r for r in local if r['access'] != 'hub'), FIELDS)
    yield 'bioskill_index_v4.csv', csv_text(all_rows, FIELDS + EXTRA)
    yield from pages(root, sources, local, links)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Report drift without writing files')
    args = parser.parse_args()
    outputs = dict(build(ROOT))
    changed = []
    for path, content in outputs.items():
        dest = ROOT / path
        require(not dest.is_symlink() and ROOT in dest.resolve().parents, f'Unexpected path: {path}')
        if dest.is_file() and dest.read_bytes() == content.encode('utf-8'):
            continue
        changed.append(path)
        if not args.check:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(content.encode('utf-8'))
    if changed and args.check:
        sys.exit('Run python3 scripts/catalog.py to refresh: ' + ', '.join(changed))
    print(f'Catalog verified. {len(changed)} files updated.')


if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError, OSError, csv.Error) as error:
        sys.exit(f'Catalog error: {error}')
