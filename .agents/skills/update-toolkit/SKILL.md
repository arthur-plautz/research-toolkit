---
name: update-toolkit
description: Update the research toolkit plugin from its local clone, then refresh this project's toolkit section if it changed.
disable-model-invocation: true
---

Update the toolkit plugin from the clone it was built from. The clone is the only source: pull it from its own upstream, rebuild it with its scripts, and re-register the result. The clone's `INSTALL.md` owns every install step; this skill sequences them for an update. Run git and `scripts/sync.py` against the clone (`git -C <clone>`, `python3 <clone>/scripts/sync.py`), wherever the session is open.

## 1. Read the build record

Read `../../build.json`, relative to this skill's directory: it sits in the plugin root. Its `source` is the clone, `vendor` the vendor the plugin was built for, and `source_commit` the **baseline**, the commit the running plugin was built from. If the file or its `source` field is missing, the plugin predates this skill: ask the user for the clone path and vendor, and take the baseline from `<clone>/dist/<vendor>/build.json` if it exists.

Done when you hold the clone path, the vendor, and the baseline.

## 2. Pull the clone

Run `git -C <clone> pull --ff-only`. A branch with no upstream skips the pull and builds from local `HEAD`. If the pull fails (diverged history, uncommitted changes in the way), stop and show the user git's output: the clone is theirs to reconcile.

Then list `git -C <clone> log --oneline <baseline>..HEAD`. An empty list means the plugin is current: skip to step 4.

Done when `HEAD` is the commit to build and the user has seen the commits since the baseline.

## 3. Rebuild and re-register

Follow the clone's `INSTALL.md` Part A, Steps 1 to 4, for the vendor from step 1. The build wipes `dist/<vendor>/`, so every tailoring is redone from scratch, the Step 1 docs check included.

Done when the plugin is registered or refreshed per Step 4 and the new `build.json` in the plugin root has `source_commit` equal to the clone's `HEAD`.

## 4. Refresh this project

Find this project's toolkit section: the `<!-- research-toolkit:start <commit> -->` marker in its `AGENTS.md` or the vendor's instructions file. No marker means the session is not in a set-up project (the clone itself, for one): skip this step.

Run `git -C <clone> diff --stat <commit>..HEAD -- .agents/AGENTS.example.md .agents/rules`. Output means the section is stale: redo `INSTALL.md` Step 5 for this project, which replaces the block and its commit. No output means the section is current: leave it as it is.

Done when the section is either replaced or confirmed current.

## 5. Report

Report per `INSTALL.md` Step 6, plus: baseline and new commit, the commit list from step 2, and whether this project's section changed. Other projects on this machine get the new plugin automatically, but their toolkit sections refresh only when the user runs `/update-toolkit` there. Commit nothing.
