# Catalog guide

[Browse by topic](../README.md#browse-by-topic) · [Combined CSV](../bioskill_index_v4.csv) · [Contributing](../contributing.md)

Use the CSV in the same checkout as the files you inspect. GitHub's **Code → Download ZIP** includes the matching catalog and directories. For reproducibility, download the source archive for a specific commit. The old `bioskill_collection_v3.zip` had a different layout and included evaluation labels. It is no longer part of the current tree and remains in earlier Git history.

## Offline search

Run the following examples from the repository root using Python 3.9 or later. Search reads only the v4 CSV. It does not download, install or execute skills.

```sh
python3 scripts/search_catalog.py --category literature citation
python3 scripts/search_catalog.py --external --category research-data metadata
python3 scripts/search_catalog.py --source K-Dense-AI/scientific-agent-skills --external --json
python3 scripts/search_catalog.py --external --limit 5 FHIR
```

All words must match somewhere in the name, description, topic, source, repository or path. Title matches rank first. Search is case-insensitive and shows ten results by default. Use `--source` to see aliases for a particular source. JSON results include every column in the CSV.

## How to read an entry

| Field | Meaning |
| --- | --- |
| `skill_name`, `description`, `category` | Display name, searchable summary and topic. Names can repeat across sources. |
| `source_repo`, `folder_name` | Source key and local folder. For a CLI entry, join them with a slash. |
| `archive_path` | Path relative to `skills/`. Empty for external resources. |
| `file_count` | Local files owned by the nearest enclosing skill, excluding nested skills, OS metadata and Python caches. Empty for external resources. |
| `access` | How the material is provided. See the table below. |
| `alias_of` | For a duplicate, the preferred local path relative to `skills/`. Empty for other entries. |
| `repository`, `source_status` | GitHub owner and repository, plus any known upstream limitation. A blank status conveys no assurance of availability. |
| `upstream_ref` | Pinned upstream reference where known. For OmicsClaw this is the required upstream checkout. A blank field means the original revision wasn't recorded. |
| `url` | Local path to `SKILL.md` relative to the repository root, or a commit-pinned external URL. |
| `cli_name_collision` | `yes` means another CLI entry uses the same folder name, ignoring case. Choose one source per destination. |
| `external_license`, `license_url` | License label and supporting file at the pinned revision, for external rows only. Mixed collections can have different terms for each component. |
| `access_note` | Additional requirements or limitations for a linked resource, where known. A blank field makes no claim about dependencies. |

| Access | What to expect |
| --- | --- |
| `local` | The folder is included here. Check its own requirements before use. |
| `hub` | The top-level [directory guide](../skills/bio-agent-skills-hub/SKILL.md). The current CLI lists its child and skips the parent. |
| `upstream-required` | Local documentation only. Read the [OmicsClaw instructions](../skills/omicsclaw/README.md) for the upstream dependency. |
| `external-skill` | A link to a specific upstream folder. The skill is not bundled in the CLI. |
| `external-collection` | A link to a group of skills. It counts as a single external entry. |

Topic pages show one preferred path per set of identical local folders. The comparison covers relative filenames and file bytes, including supporting files. It ignores file times and permissions. The shortest path wins, with ties settled lexicographically. This rule preserves alternate source paths and makes no judgment about which method works best. Distinct folders can still cover similar tasks.

## Compatibility

**Shared folder names.** The CLI selects a skill by `source/folder` but writes to `<destination>/<folder>`. For example, `kdense/literature-review` and `claude-science/literature-review` would both write to `literature-review/`. To avoid mixing files, select one source or pass separate destination roots with `--dir`. Preview each choice with `--dry-run` first.

- [v4](../bioskill_index_v4.csv) is the combined export for new consumers. Filter on `access` before resolving a path. For the same view as the topic pages, exclude rows with a nonempty `alias_of`.
- [v3](../bioskill_index_v3.csv) contains all local entries in the original seven columns. Maintainers edit the metadata here. The builder checks folder paths and recalculates file counts.
- [v2](../bioskill_index_v2.csv) is generated for the published CLI. It contains local child folders with the same seven columns and one physical line per entry. The historical ZIP layout is retired.

## Source notes

The [external directory](EXTERNAL.md) links to original projects and their declared terms. For ClawBio and K-Dense, the linked items point to newer upstream commits than the bundled collection. Those revisions apply only to the links. A repository license may differ from a specific skill's license. Check the linked file before reusing content.

The December 2026 expansion added 50 external entries from 20 repositories, including 18 new sources. Each new entry was checked for a readable `SKILL.md` at the listed commit, a license declaration and overlap with the earlier catalog. These checks covered names and identical files. They do not establish that two different tools never overlap in purpose or that the linked software has been tested.

The `literature` category gathers reference management, literature search, evidence review and scientific writing. The `research-data` category covers dataset documentation, archiving and reproducibility. Both keys are available in the v2, v3 and v4 exports. Scripts that filter on the former topic of a reclassified skill should use its stable path instead.

[Claude Science](../skills/claude-science/) uses the community snapshot [fb309c3](https://github.com/JimLiu/science-skills/commit/fb309c3). See its [third-party notices](../skills/claude-science/THIRD_PARTY_LICENSES.md). Changes on the upstream default branch do not automatically update bundled files.

The directory links to selected [BioDSH](https://github.com/sagirimo/BioDSH/tree/a89e2699cb64114527dace7b1dd63c8823b0a108) and [clinical research toolkit](https://github.com/kaider22/clinical-research-toolkit/tree/17a64a4e73285785f1bd30db734ca12e8f24941b) resources proposed in [#5](https://github.com/BioTender-max/awesome-bio-agent-skills/pull/5) and [#12](https://github.com/BioTender-max/awesome-bio-agent-skills/pull/12). These links do not install dependencies or imply independent validation of the software.

[GPTomics/bioSkills](https://github.com/GPTomics/bioSkills) is archived. The recorded SciAgent and NeuroClaw URLs returned 404 during the December 2026 check. Their historical repository names and local copies are retained. A 404 does not establish whether a repository has moved, been made private or been deleted.

The [content check](../scripts/check_content.py) looks for specific evaluation identifiers, retrieval labels and unresolved Git LFS pointers. Researchers using the collection in benchmarks should independently check their evaluation environment for overlap.
