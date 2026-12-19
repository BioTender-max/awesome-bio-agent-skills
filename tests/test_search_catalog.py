import csv
import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from scripts.search_catalog import main


class SearchCatalogTests(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.index = Path(work.name) / 'bioskill_index_v4.csv'
        local = dict(skill_name='audit', description='Review figures, tables and captions.',
                     category='workflow', source_repo='local', repository='lab/local',
                     archive_path='local/audit', access='local', alias_of='',
                     url='skills/local/audit/SKILL.md', cli_name_collision='yes',
                     source_status='archived', extra_column='额外字段',
                     external_license='', license_url='', access_note='')
        alias = dict(local, source_repo='other', repository='lab/other',
                     archive_path='other/audit', alias_of='local/audit', url='skills/other/audit/SKILL.md')
        remote = dict(local, skill_name='figures', description='Review manuscript tables.',
                      source_repo='remote', category='visualization', repository='lab/remote',
                      archive_path='', access='external-skill', source_status='', cli_name_collision='',
                      url='https://example.org/figures', external_license='MIT',
                      license_url='https://example.org/LICENSE', access_note='Requires R.')
        group = dict(remote, skill_name='tools', description='Report formatting.',
                     access='external-collection', url='https://example.org/tools')
        self.rows = [local, alias, remote, group]
        with self.index.open('w', encoding='utf-8', newline='') as stream:
            writer = csv.DictWriter(stream, fieldnames=list(local))
            writer.writeheader()
            writer.writerows(self.rows)

    def output(self, *args):
        stream = io.StringIO()
        with redirect_stdout(stream):
            main(args, index=self.index)
        return stream.getvalue()

    def test_terms_across_fields_rank_titles_and_limit_after_sorting(self):
        rows = json.loads(self.output('FIGURES', 'Tables', '--json'))
        self.assertEqual(rows, [self.rows[2], self.rows[0]])
        self.assertEqual(json.loads(self.output('figures', '--limit', '1', 'tables', '--json')), rows[:1])
        self.assertEqual(json.loads(self.output('figures', 'missing', '--json')), [])

    def test_filters_without_query_and_explicit_source_alias(self):
        self.assertEqual(json.loads(self.output('--external', '--category', 'Visualization', '--json')),
                         self.rows[2:])
        self.assertEqual(json.loads(self.output('--source', 'lab/OTHER', '--json')), [self.rows[1]])
        self.assertIn('Alias of local/audit', self.output('--source', 'other'))
        self.assertEqual(json.loads(self.output('--source', 'local', '--external', '--json')), [])

    def test_text_shows_local_warnings_and_external_url(self):
        text = self.output('figures')
        for field in ('Shared folder name', 'Upstream archived', 'skills/local/audit/SKILL.md',
                      'https://example.org/figures', 'external-skill', 'remote',
                      'https://example.org/LICENSE', 'Requires R.'):
            self.assertIn(field, text)
        self.assertNotIn('skills/other/audit', text)

    def test_invalid_limit_and_damaged_index_report_cli_errors(self):
        with redirect_stderr(io.StringIO()) as errors:
            with self.assertRaises(SystemExit):
                self.output('--limit', '0')
            with self.index.open('a', encoding='utf-8') as stream:
                stream.write('truncated,row\n')
            with self.assertRaises(SystemExit):
                self.output('--json')
        self.assertIn('positive', errors.getvalue())
        self.assertIn('invalid column count', errors.getvalue())
