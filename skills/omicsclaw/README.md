# OmicsClaw entries in this collection

The 28 folders under `skills/omicsclaw/` are catalog entries. Each one contains `SKILL.md` only. They are not a self-contained install.

Most of those files tell an agent to run workflow scripts and to read `references/` or `knowledge_base/scripts/`. Those paths are part of the upstream project and are not vendored here, so copying a folder out of this repository does not produce a runnable skill.

## Install the workflows

Clone the full upstream repository and stay on the pinned commit:

```bash
git clone https://github.com/TianGzlab/OmicsClaw.git
cd OmicsClaw
git checkout 90a3bec3e6549bc33dddbf67e4b23869736c49d1
```

Pinned commit: [`90a3bec`](https://github.com/TianGzlab/OmicsClaw/commit/90a3bec3e6549bc33dddbf67e4b23869736c49d1) (2026-10-07, `main` at the time of this note). Run the workflows from that checkout, where `scripts/`, `knowledge_base/`, and `references/` exist. Upstream licensing stays with TianGzlab/OmicsClaw. This collection's own README remains CC0 and does not relicense those skills.

## Check what is missing locally

From the collection root:

```bash
python3 skills/omicsclaw/check_local_assets.py
```

The checker reads each OmicsClaw `SKILL.md`, collects `scripts/`, `references/`, and `knowledge_base/` paths, and exits non-zero when those paths are absent next to the skill. That is the expected result in this repository. An earlier report found 26 of 28 skills affected. This checker also counts `knowledge_base/scripts/<skill>` references, so it currently flags all 28.
