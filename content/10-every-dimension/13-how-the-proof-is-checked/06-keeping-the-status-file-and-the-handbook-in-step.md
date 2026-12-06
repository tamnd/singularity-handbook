---
title: "Keeping the status file and the handbook in step"
nodes: [SG00000006]
sources: [Mathlib]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Keeping the status file and the handbook in step

Three records give the status of a claim with a Lean side: the Lean line in this volume, the entry in `formalization.yaml` of the Lean repository (Section 1.6), and the table of Section 0.3 with the checklist of the tracking issue of the target. They are written by different pull requests in two repositories, so they can disagree. This section says which disagreements occur, how to find them at a release, and which of them a tool finds. All facts are about the tag `v0.10.33` of tamnd/singularity-lean and its main branch at commit `3312af9`.

### The status file at Release 0.10.33

**Proposition 13.6.1 (the counts at Release 0.10.33).** At the tag `v0.10.33` the entries of `main_results` in `formalization.yaml` have these statuses: 10538 `proved`, 290 `open`, 54 `known`, 5 `refuted` and 2 `statement`. Exactly 55 entries have the key `target`. At the tag `v0.10.32` exactly 19 entries had it (Proposition 1.6.3). At the main branch, commit `3312af9`, the counts are 10617 `proved`, 299 `open`, 57 `known` and 5 `refuted`, and 106 entries have the key `target`.

Status: a count of the lines of the file at the tags and at the commit.

Lean: not in Lean. It is a fact about a file of the repository.

The two entries with the status `statement` are the definitions `Singularity.T3CaseDAtMostM.IsHRFamily` and `Singularity.T3HRSmall.CompletionIsAlgClosed`. Definition 1.6.2 does not list this status. For a definition the status says only that the declaration exists (Definition 1.6.2, item 6), so the right status is `proved`. The disagreement is harmless for the reader, but it shows that no tool checks the statuses of the file. No workflow of the Lean repository reads `formalization.yaml`.

### The disagreements that occur

1. A Lean line of form 2 of Definition 13.1.1 ("on main, not yet in a release") after the release that contains the name. This is the most common case. Section 13.1, Example 13.1.5, counts 31 lines of this form in Volume 10 at Release 0.10.33, and each of the 21 that name a declaration names one that is in the release.
2. A Lean line that says "not in Lean" for a statement that is now in Lean. Findings 6 and 7 of the review record of Section 13.5 are of this kind, in Volume 9.
3. A status in the handbook that differs from the status of the entry. A handbook claim that is "open" can have an entry `proved` for a theorem whose hypotheses are open. That is no disagreement, by Proposition 13.1.2 and Definition 1.6.2, item 1. A real disagreement is a statement with the entry `proved` and the handbook status "open", or the converse.
4. A name in the handbook that is not in the release at all, because it was renamed or never merged.

**Example 13.6.2 (Moh's bound).** At the tag `v0.10.33` the status file has an entry for `Singularity.General.G10Invariants.MohBoundInDim` with kind `statement`, target `G10.8` and status `proved`, and an entry for the theorem `Singularity.General.G10Invariants.mohBoundInDim_holds` with status `proved`. Section 10.2 gives the same theorem with the Lean line "on main, not yet in a release". The status agrees: both say proved in Lean. The release does not agree: the theorem is in Release 0.10.33 (Example 13.1.5). This is a disagreement of kind 1.

### The procedure at a release

After a release of the Lean repository with tag $t$, a writer does these steps, in a clone that has the tag.

1. For each Lean line of forms 1 and 2 in the volume, check that each named declaration is in the tree of $t$, with `git grep` as in Example 13.1.5 or against the record of Section 13.2. Change form 2 to "(Release $t$)" where the name is in $t$. Report each name that is not in $t$ as a disagreement of kind 4.
2. For each entry of `formalization.yaml` with the key `target`, compare its status with the status of the target or sub-target in the handbook. Fix the side that is wrong, in a pull request to that repository.
3. Update the table of Section 0.3 and the checklist of the tracking issue of each target whose status changed (Section 0.3, "How a status is given and changed").
4. Ask for a new record of the Lean declarations in the map tamnd/singularity. The workflow `build` uploads the record `records/lean.json` as an artifact, and its comment says that the record is the input of the index of the map.

For step 1 a short script can list the names that `formalization.yaml` gives and that are not in the record of the build.

```sh
python3 -c '
import json, re
decls = json.load(open("records/lean.json"))["decls"]
raw = re.findall(r"^    - name: (.+)$", open("formalization.yaml").read(), re.M)
names = [n[1:-1].replace("\x27\x27", "\x27") if n.startswith("\x27") else n for n in raw]
print([n for n in names if n not in decls])'
```

The second line removes the YAML quotes that some names need, for example a name that ends with a prime. An empty list means that each entry of the status file names a declaration of the build.

### What a tool finds

At the time of writing no tool runs this procedure.

1. The command `shb check` of the handbook tests the Node lines against the map. It does not test the names on Lean lines against a release (Section 13.1).
2. The record of the map, `records/lean.json`, was written from commit `48af6bd` of the Lean repository on 2026-12-03, which is older than Release 0.7.5. It has no names of `Singularity.General`. Run against this record and the status file of the tag `v0.10.33`, the script above lists 6413 of the 10890 names of the file. So even the test of `shb check` for Node lines that say "the statement only" sees an old tree.
3. No workflow of the Lean repository reads `formalization.yaml`, so no tool tests that its names exist or that its statuses are valid.

So the procedure of this section is manual. Steps 1 and 2 are mechanical, and a script in the handbook could do them from the record of the release. That script is open work of G1.4.

### Exercises

1. Run step 1 of the procedure by hand for the Lean lines of Section 10.2. Which lines change, and to what?
2. Give an entry of `formalization.yaml` with status `proved` and kind `theorem` whose conclusion is an open target. Explain why this is not a disagreement with the handbook.
3. Suppose a theorem is renamed in a pull request after the release that the handbook cites. Which of the four kinds of disagreement does this cause, and which step of the procedure finds it?
4. Design the check that `shb check` would need for step 1. Which input does it need from the Lean repository, and which form of the Lean line would it parse?

### Status

- Proposition 13.6.1 is a count at the tags `v0.10.32` and `v0.10.33` and at commit `3312af9`.
- Example 13.6.2 is a check of the sources at the tag `v0.10.33`.
- The procedure has not been run for Release 0.10.33. The 31 lines of Volume 10 that say "not yet in a release" and the two entries with status `statement` are not yet fixed.
- A tool that runs steps 1 and 2 is open work of G1.4.

### Notes and references

- [Mathlib] The Mathlib Community, Mathlib, version v4.35.0. A change of the Mathlib pin is a change of the build, and it needs a new release and a new run of the procedure of this section.

The status file follows version 0.4 of the formalization schema that resolutionorg/hironaka also uses (Definition 1.6.1). The generated inventory of hypotheses, item A.1 of project note 10, is in Section 1.6. The volume outline (project note 23, Appendix A) asks that the appendix is updated at each release; this section is the procedure for the parts of the volume that change with a release.
