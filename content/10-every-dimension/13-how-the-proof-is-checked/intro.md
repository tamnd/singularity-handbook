# How the proof is checked

This chapter is the first appendix of the volume. It treats no target, so it has no G number. It explains how a reader can tell, for each claim of the volume, whether it is proved in Lean, proved on paper, cited or open, and how to check the Lean part from a release. Chapter 1 states what the checks guarantee; this chapter gives the procedures and the state of the checks at Release 0.10.33 of tamnd/singularity-lean. Its work belongs to target G1 and to the milestone "G1. Faithful statements and infrastructure". Status: ongoing.

In this edition the chapter has six sections.

- Section 13.1 explains the status words, the Status line and the Lean line, what a Lean theorem with open hypotheses proves, and how to check that a Lean name is in a release.
- Section 13.2 rebuilds a release from its tag: the pinned versions, the layout of the repository, the steps of the build and what must still be trusted.
- Section 13.3 gives the procedure for a change of a pinned statement file, the 22 pinned files at Release 0.10.33, and the statements that the manifest does not see.
- Section 13.4 runs the axiom checks, the second kernels and the comparator, and records the state of the weekly runs at Release 0.10.33.
- Section 13.5 gives the procedure of a faithfulness review, the form of a review record with the one record of the repository as an example, and the division of the vocabulary between Mathlib and the project.
- Section 13.6 keeps the status file, the Lean lines of the volume and the table of Section 0.3 in step at each release.
