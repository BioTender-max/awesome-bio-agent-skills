# Contributing

The directory covers biomedical research and scientific computing. A useful contribution describes a concrete task, names the original source and tells readers what the skill requires. Start with an issue for a proposed category or removal. Suggest a new category when at least five entries would fit.

## Adding an entry

Check [the combined index](bioskill_index_v4.csv) for existing copies and related tools. Verify the original repository, license, revision and supporting files. Keep third-party notices with the material. Do not include secrets, evaluation answers, test labels, private data or unresolved Git LFS pointers.

For a new source, add its key and GitHub `owner/repository` to [catalog/sources.json](catalog/sources.json). Record the upstream commit when known. Use a new source key if the snapshot differs from an existing pinned source. Mark a documentation-only source with `requires_upstream` and explain the dependency in its README.

### Local folder

1. Include `skills/<source>/<folder>/SKILL.md` with any redistributable supporting files and license notices.
2. Add one row to [bioskill_index_v3.csv](bioskill_index_v3.csv). Use the same `source_repo` key and `folder_name` as the directory, and `<source>/<folder>` for `archive_path`. Choose a topic from [the builder](scripts/catalog.py). Supply a concise one-line description and set `file_count` to `0` until regeneration.
3. Run the checks below and review the generated pages. An identical folder keeps its source path but is marked as an alias.

### Link to an upstream skill or collection

Add a record in [catalog/external.json](catalog/external.json). Set `source`, `path` relative to the upstream root, `name`, `category`, `description` and `kind`. Use `skill` for a folder containing `SKILL.md` directly or `collection` for a group of folders. Add a short `note` for important dependencies, data access conditions or scope limits.

Pin the source to a full 40-character Git commit in `revision`. If it also has local copies, keep their original metadata and pin the links separately with `external_revision`. Check the actual folder and license at that commit. Set `license` on the source or entry. Use `license_path` when the declaration appears somewhere other than the root `LICENSE` file. Entry settings override source defaults. Add a different source key if you need links to multiple snapshots.

External entries are searchable with `python3 scripts/search_catalog.py --external` and stay out of the npm CLI index.

## Building and checking

Use Python 3.9 or newer from the repository root. The catalog checks use only the standard library and never import third-party skills.

```sh
python3 -B scripts/catalog.py
python3 -B scripts/catalog.py --check
python3 -B scripts/check_content.py
python3 -B -m unittest discover -s tests
npx --yes awesome-lint@2.3.0
```

The last command uses Node.js. The linter reads the current branch’s Git remote to identify the repository.

Edit the v3 metadata and catalog JSON directly. Regeneration updates file counts, the v2 CLI view, the combined v4 CSV, topic pages, source lists and marked README sections. Source README files opt in with `<!-- source-list:start -->` and `<!-- source-list:end -->` on separate lines. Keep licensing and hand-written notes outside those markers. Include the generated changes in your pull request. The offline checks do not verify external URLs or run the skills.

## Pull requests

Explain the task, source, license, upstream revision and any additional requirements. Link related issues, list the checks you ran and note what you could not verify. Small corrections and link fixes are welcome.

Please follow the [code of conduct](code-of-conduct.md).
