# Introduction

This volume treats resolution of singularities in characteristic $p > 0$ in every dimension. Its main statement is G0: for every prime $p$ and every $n \ge 0$, each variety of dimension at most $n$ over a field of characteristic $p$ has a resolution. G0 is known for $n \le 3$. It is open for every prime $p$ and every $n \ge 4$. This volume does not prove G0, and it does not claim a proof of any case with $n \ge 4$.

Volume 9 is the volume of dimension 4. Its targets T0 to T9 are the case $n = 4$ of the targets of this volume. This volume cites Volume 9 by section, and it does not repeat a proof of Volume 9 that works in every dimension.

The volume follows a tree of targets. The root is G0, and the top level has the targets G1 to G12. Chapter $k$ treats the target G$k$, for $k = 0, \dots, 12$. The same number names the milestone "G$k$. Name" and the label `target/Gk` in the two repositories tamnd/singularity-handbook and tamnd/singularity-lean. Section 0.1 gives the top level of the tree with the status of each target.

The chapters come in four groups.

- Chapters 0 to 3 are the frame: the statement and the tree (Chapter 0), faithful statements in Lean and the infrastructure (Chapter 1), the reductions between the general statements (Chapter 2), and the theorems of the literature that the volume cites (Chapter 3). The main arrow gives G0 from three open families of statements and from cited input. It is a reduction, so it belongs to Chapter 2, and Section 0.1 states it.
- Chapters 4 to 8 are the current architecture: Layer I, that is local uniformization over algebraically closed fields (Chapter 4), the degree $p$ step (Chapter 5), defect (Chapter 6), the ground field (Chapter 7) and patching (Chapter 8). The degree $p$ step and defect are parts of Layer I. They have chapters of their own because they are the hard parts.
- Chapters 9 to 11 are three other routes: descent and alterations (Chapter 9), invariants (Chapter 10) and arcs (Chapter 11).
- Chapter 12 is reserved for other approaches. Chapters 13 and 14 are the two appendices: how the proof is checked, and test singularities and experiments. They treat no target, so they have no G number.

The volume is a research report, as Volume 9 is. It changes with the project. In this edition Chapter 0 has six sections, Sections 0.1 to 0.6, Chapter 1 has Sections 1.1 to 1.6, Chapter 2 has Sections 2.1 to 2.7, Chapter 3 has Sections 3.1 to 3.8, Chapter 4 has Sections 4.1 to 4.4, Chapter 5 has Sections 5.1 and 5.2, Chapter 6 has Sections 6.1 to 6.7, Chapter 7 has Sections 7.1 to 7.4, Chapter 8 has Sections 8.1 to 8.5, Chapter 10 has Sections 10.1 to 10.5, Chapter 11 has Sections 11.1 to 11.4, Chapter 13 has Sections 13.1 to 13.6, Chapter 14 has Section 14.1, and each other chapter has only its introduction. Each chapter introduction names its target, the status of the target and its milestone.

Reading paths:

- The frame, for every reader: Chapters 0, 1, 2 and 3.
- The valuative architecture: Chapters 4 to 8, in this order.
- The global routes: Chapters 9, 10 and 11, after Chapters 0 to 3.
- For a reader who checks the Lean side: Chapter 1 and Chapter 13.
- For a reader who wants to compute: Chapter 14.
