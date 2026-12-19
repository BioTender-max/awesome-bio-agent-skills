import csv
import io
import re
import tempfile
import unittest
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit

from scripts import catalog


class FolderTests(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.root = Path(work.name)

    def add(self, name, text='example'):
        path = self.root / 'skills' / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8')
        return path

    def test_aliases_include_all_file_names_and_bytes(self):
        for folder in ('a/x', 'longer/x', 'b/y', 'b/z'):
            self.add(folder + '/SKILL.md')
            self.add(folder + '/references/note.txt')
        self.add('b/y/references/note.txt', 'different')
        self.add('b/z/references/note.txt').rename(self.root / 'skills/b/z/references/other.txt')
        counts, aliases = catalog.inventory(self.root)
        self.assertEqual(aliases, {'longer/x': 'a/x'})
        self.assertEqual(counts['a/x'], 2)

    def test_hub_excludes_child_files_from_count(self):
        self.add('hub/SKILL.md')
        self.add('hub/child/SKILL.md')
        self.add('hub/child/NOTICE')
        self.add('hub/child/.DS_Store')
        counts, _ = catalog.inventory(self.root)
        self.assertEqual(counts, {'hub': 1, 'hub/child': 2})

    def test_local_index_must_match_folders_exactly(self):
        self.add('one/a/SKILL.md')
        index = self.root / 'bioskill_index_v3.csv'
        src = {'one': {'repository': 'example/one'}}
        row = 'a,a,one,visualization,Example,0,one/a\n'
        header = ','.join(catalog.FIELDS) + '\n'
        index.write_text(header)
        with self.assertRaisesRegex(ValueError, 'Unindexed'):
            catalog.read_local(self.root, src)
        index.write_text(header + row * 2)
        with self.assertRaisesRegex(ValueError, 'Duplicate'):
            catalog.read_local(self.root, src)
        index.write_text(header + row.replace('one/a', 'one/b'))
        with self.assertRaisesRegex(ValueError, 'Unexpected v3 path'):
            catalog.read_local(self.root, src)
        index.write_text(header + row.replace('a,a,', 'b,b,').replace('one/a', 'one/b'))
        with self.assertRaisesRegex(ValueError, 'Missing local'):
            catalog.read_local(self.root, src)

    def test_external_requires_commit_and_safe_path(self):
        item = dict(name='example', source='demo', path='skills/demo', kind='collection',
                    category='workflow', description='Example collection.')
        source = {'demo': dict(repository='example/demo', revision='main', license='MIT')}
        with self.assertRaisesRegex(ValueError, 'Pin'):
            catalog.external_rows([item], source)
        source['demo']['revision'] = 'a' * 40
        with self.assertRaisesRegex(ValueError, 'Invalid path'):
            catalog.external_rows([dict(item, path='../escape')], source)
        with self.assertRaisesRegex(ValueError, 'Duplicate'):
            catalog.external_rows([item, item], source)
        row, = catalog.external_rows([item], source)
        self.assertEqual(row['access'], 'external-collection')
        self.assertFalse(row['archive_path'])

    def test_external_pin_and_per_entry_license_do_not_change_local_provenance(self):
        item = dict(name='metadata', source='curator', path='.agents/skills/metadata',
                    category='research-data', description='Checks metadata.', kind='skill',
                    license='CC-BY-4.0', license_path='.agents/skills/metadata/SKILL.md')
        source = dict(repository='example/curator', revision='abc1234',
                      external_revision='b' * 40, license='MIT')
        row, = catalog.external_rows([item], {'curator': source})
        self.assertEqual(catalog.metadata(source)['upstream_ref'], 'abc1234')
        self.assertEqual(row['upstream_ref'], 'b' * 40)
        self.assertEqual(row['external_license'], 'CC-BY-4.0')
        self.assertEqual(row['license_url'], 'https://github.com/example/curator/blob/'
                         + 'b' * 40 + '/.agents/skills/metadata/SKILL.md')
        for invalid in ('../LICENSE', 'url#escape', 'https://example.org', 'foo//bar'):
            with self.assertRaisesRegex(ValueError, 'license'):
                catalog.external_rows([dict(item, license_path=invalid)], {'curator': source})

    def test_source_page_preserves_unmarked_text(self):
        path = self.add('demo/README.md', '# Demo\n\nLicense text.\n\n## Skills List\n')
        info = {'repository': 'sample/demo'}
        self.assertEqual(list(catalog.source_page(self.root, 'demo', info, [])), [])
        before = path.read_text()
        after = '\n\n## Support\n\nContact details.\n'
        path.write_text(before + '<!-- source-list:start -->\nold rows\n<!-- source-list:end -->' + after)
        (_, generated), = catalog.source_page(self.root, 'demo', info, [])
        self.assertTrue(generated.startswith(before))
        self.assertTrue(generated.endswith(after))
        self.assertNotIn('old rows', generated)


class PublishedCatalogTests(unittest.TestCase):
    def rows(self, version):
        text = (catalog.ROOT / f'bioskill_index_v{version}.csv').read_text(encoding='utf-8')
        result = list(csv.DictReader(io.StringIO(text)))
        self.assertEqual(len(result) + 1, len(text.splitlines()))
        return result

    def test_legacy_cli_and_local_only_views(self):
        cli = self.rows(2)
        local = self.rows(3)
        combined = self.rows(4)
        self.assertEqual(list(cli[0]), catalog.FIELDS)
        self.assertEqual(cli, [r for r in local if r['archive_path'] != catalog.HUB])
        self.assertEqual(local, [{k: r[k] for k in catalog.FIELDS}
                                 for r in combined if r['archive_path']])
        # Mirror the CLI's enumeration of child folders, including any stray directories.
        folders = {f.relative_to(catalog.ROOT / 'skills').as_posix()
                   for f in (catalog.ROOT / 'skills').glob('*/*')
                   if f.is_dir() and f.name != '__pycache__'}
        self.assertEqual({r['archive_path'] for r in cli}, folders)
        self.assertTrue(all(r['access'] == 'upstream-required'
                            for r in combined if r['source_repo'] == 'omicsclaw'))
        names = Counter(row['folder_name'].casefold() for row in cli)
        for row in combined:
            collision = names[row['folder_name'].casefold()] > 1 and row['access'] != 'hub'
            self.assertEqual(row['cli_name_collision'], 'yes' if collision else '')

    def test_all_topic_links_and_aliases(self):
        rows = self.rows(4)
        preferred = {r['archive_path'] for r in rows if r['archive_path'] and not r['alias_of']}
        for row in rows:
            if row['alias_of']:
                self.assertIn(row['alias_of'], preferred)
        for key in catalog.CATEGORIES:
            text = (catalog.ROOT / 'docs/catalog' / (key + '.md')).read_text(encoding='utf-8')
            targets = re.findall(r'^\| \[.*?\]\(([^)]+)\) \|', text, re.M)
            expected = [('../../' if r['archive_path'] else '') + r['url'] for r in rows
                        if r['category'] == key and not r['alias_of']]
            self.assertEqual(Counter(targets), Counter(expected), key)

    def test_external_directory_and_pinned_terms_match_csv(self):
        page = (catalog.ROOT / 'docs/EXTERNAL.md').read_text(encoding='utf-8')
        for row in self.rows(4):
            if row['archive_path']:
                self.assertFalse(row['license_url'] or row['external_license'] or row['access_note'])
                continue
            revision = row['upstream_ref']
            self.assertRegex(revision, r'^[a-f0-9]{40}$')
            origin = 'https://github.com/' + row['repository']
            self.assertTrue(row['url'].startswith(f'{origin}/tree/{revision}/'))
            self.assertTrue(row['license_url'].startswith(f'{origin}/blob/{revision}/'))
            self.assertTrue(row['external_license'])
            self.assertEqual(page.count('](' + row['url'] + ')'), 1)
            self.assertIn('](' + row['license_url'] + ')', page)

    def test_readme_navigation(self):
        readme = (catalog.ROOT / 'README.md').read_text(encoding='utf-8')
        anchors = {title.lower().replace(' ', '-') for title in re.findall(r'^## (.+)$', readme, re.M)}
        # Include the entry points linked from topic pages and the Chinese guide.
        self.assertTrue({'browse-by-topic', 'sources'}.issubset(anchors))
        for fragment in re.findall(r'(?:href="|\]\()#([^"\s)]+)', readme):
            self.assertIn(fragment, anchors)

    def test_editorial_documents_link_to_existing_files(self):
        files = ['README.md', 'contributing.md', 'skills/bio-agent-skills-hub/SKILL.md']
        files.extend(str(p.relative_to(catalog.ROOT)) for p in (catalog.ROOT / 'docs').rglob('*.md'))
        for path in sorted((catalog.ROOT / 'skills').glob('*/README.md')):
            if '## Skills List' in path.read_text(encoding='utf-8'):
                files.append(str(path.relative_to(catalog.ROOT)))
        for filename in files:
            path = catalog.ROOT / filename
            text = path.read_text(encoding='utf-8')
            links = re.findall(r'\]\(([^\s)]+)\)', text)
            links.extend(re.findall(r'(?:href|src)="([^"]+)"', text))
            for link in links:
                url = urlsplit(link)
                if not url.scheme and url.path:
                    target = (path.parent / unquote(url.path)).resolve()
                    self.assertIn(catalog.ROOT, target.parents, (filename, link))
                    self.assertTrue(target.exists(), (filename, link))
