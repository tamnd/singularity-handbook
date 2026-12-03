# The cells of dimension four

This chapter treats Target T6, the table of the cells of dimension four, as one text for students. Let $k$ be an algebraically closed field of characteristic $p > 0$, and let $F/k$ be a function field of transcendence degree 4. The main theorem of the chapter is Theorem 13.1.7: if the kernels K2 and K3 of Section 2.7 hold for $k$, then each valuation of $F/k$ has local uniformization. It is Proposition 2.7.14 with kernel K1 replaced by Theorem 4.1.1 (Target T1).

The proof has two reductions and a table. Arrow (a) reduces a valuation of rank at least 2 to valuations of lower transcendence degree, through the coarsening. Arrow (b) reduces a valuation with a transcendental residue field to a valuation over a larger ground field and in lower transcendence degree. After the two arrows, only the valuations of rank one with residue field $k$ are left. They fall into the cells $(r, s)$ of Section 2.7, and the table gives the status of each cell. Sections 3.35 and 3.43 contain the two arrows as research results. This chapter writes them again from the start, with each step of the proof.

### What the chapter proves, and what it does not prove

The chapter does not prove local uniformization in transcendence degree 4, and it does not prove resolution of singularities in characteristic $p$ in dimension 4 or more. Theorem 13.1.7 assumes Conjectures 2.7.11 and 2.7.12, the kernels K2 and K3, and these are open. Theorem 13.1.7 is also only over an algebraically closed field. The step from an algebraically closed field to an arbitrary field of characteristic $p$ is open (Remark 13.1.11).

Sections 13.1 to 13.6 prove these steps in full. Section 13.2 proves the dimension formulas (D1) and (D2) of Lemma 3.43.2 from the Noether normalization, and the finiteness of the rank. Section 13.3 proves the facts on convex subgroups, the coarsening and the residue valuation that arrow (a) uses. Section 13.4 proves arrow (b): the change of the ground field, which is Volume 5, Lemma 1.4.2, and Lemma 3.43.4. Section 13.5 proves arrow (a): the gluing lemma and the results of Section 3.43 that follow from it. The chapter cites local uniformization in transcendence degree at most 3 over each field of characteristic $p$ (Lemma 3.43.3, with [Lip78] and [CP19]), the theorems of Knaf and Kuhlmann [KK05] and [KK09], and Theorem 4.1.1. Theorem 4.1.1 and the results of Section 3.43 are results of this project with written proofs. An outside expert has not read them.

Lean: the statements of Section 13.4 are proved in Lean, with local uniformization in lower transcendence degree as a hypothesis. The Lean proofs of the gluing lemma and of Proposition 13.5.5 are in progress (tamnd/singularity-lean#687). Many facts of Sections 13.2 and 13.3 are proved in Lean, and each statement names them. The Lean form of Theorem 13.1.7, `Singularity.localUniformizationAlgClosedFour_of_cellTable`, and the Lean files for the dimension formulas and the reduction to rank one are in progress (tamnd/singularity-lean#687). Remark 13.1.8 gives the planned Lean statement and its hypotheses.

### The sections

Section 13.1 states Theorem 13.1.7, local uniformization $\mathrm{LU}(p, n)$ over each field of characteristic $p$, the invariants of a valuation and the cells. It proves that a rational function field is not perfect (Lemma 13.1.9), and it explains why the ground field of $\mathrm{LU}(p, n)$ is each field of characteristic $p$ and not only an algebraically closed field. It gives the table of the cells and the plan of the chapter.

Section 13.2 proves the dimension theory of domains of finite type over a field: the Noether normalization, the transcendence degree of the quotients, and the formulas (D1) and (D2) for the height and the dimension (Lemma 13.2.8). It proves that the convex subgroups of a value group form a chain and that the rank of a valuation of a function field is finite.

Section 13.3 proves that a value group of finite rank has a smallest nonzero convex subgroup $\Delta$, and that $\Delta$ is archimedean. It builds the coarsening $\nu_1$ with respect to $\Delta$ and the residue valuation $\bar\nu$ on the residue field of $\nu_1$. It proves that the rank and the rational rank split along $\nu_1$ and $\bar\nu$, and that $\nu_1$ has a transcendental residue field (Theorem 13.3.9).

Section 13.4 proves arrow (b). It lifts a transcendence basis of the residue field (Lemma 13.4.1), changes the ground field (Lemma 13.4.2 and Lemma 13.4.3, which is Volume 5, Lemma 1.4.2), computes the invariants over the new field (Proposition 13.4.4), and proves Lemma 3.43.4 (Corollary 13.4.6). It ends with the case of transcendence degree 4 (Corollary 13.4.7) and three examples.

Section 13.5 proves arrow (a). It proves the gluing lemma (Lemma 13.5.2, which is Lemma 3.43.5): if a local ring $R$ at the center of $\nu$ is regular at the center of the coarsening and modulo it, then one blowup makes $R$ regular. It then proves Proposition 3.43.8 (Proposition 13.5.5), Theorem 3.43.9 (Theorem 13.5.6) and Corollaries 3.43.10 and 3.43.11, and it compares them with [NS14, Theorem 1.1] and [Tem23, Theorem 2.3.1].

Section 13.6 proves $\mathrm{LU}(p, 0)$ and $\mathrm{LU}(p, 1)$, and it deduces $\mathrm{LU}(p, 2)$ and $\mathrm{LU}(p, 3)$ from the theorems of Lipman [Lip78] and of Cossart and Piltant [CP19] (Theorems 13.6.5 and 13.6.6). It says which form of each input the two arrows need over a field that is not perfect (Proposition 13.6.8).

Section 13.7 proves the Abhyankar cell $(n, 0)$ over an algebraically closed field: $F$ lies in the henselization of a monomial subfield $k(x)$. It cites [KK05] and [Cut20] over other fields.

Section 13.8 proves Proposition 2.7.9, states [KK09, Theorem 1.5], and settles the complete parts of the cells $(2, 2)$ and $(1, 3)$.

Section 13.9 treats the cell $(3, 1)$. It proves that a torsion free group of rational rank $r$ is finitely generated only if it is $\mathbb{Z}^r$ (Lemma 13.9.1), and it splits the cell into three parts: the group $\mathbb{Z}^3$, a tame part and a wild part (Lemma 13.9.3). The first part is Theorem 4.1.1 (Corollary 13.9.5). The other two parts are kernel K2 (Conjecture 13.9.6). The section says which claims of Chapters 5 and 7 reach them (Theorems 13.9.7 and 13.9.8), and it reduces K2 to Targets T2 and T3 (Proposition 13.9.9).

Section 13.10 lists all invariants of a valuation in transcendence degree 4 (Lemma 13.10.1), gives the table of the cells with the status and the source of each row, and proves Theorem 13.1.7 from the table (Theorem 13.10.2). It separates the part of the table that needs no open hypothesis (Corollary 13.10.3), and it states the result over each field with the step $\mathrm{G}(p)$ from algebraically closed fields as one more hypothesis (Corollary 13.10.6).

Section 13.11 states the four open statements precisely: kernel K2, kernel K3, the step $\mathrm{G}(p)$ and the patching of Layer II (Conjectures 13.11.2, 13.11.4, 13.11.7 and 13.11.11). It proves that the first three are exactly the open part of Layer I (Proposition 13.11.1), splits K3 into three parts (Proposition 13.11.5), and lists for each statement the point where each known method stops.

Section 13.12 is not written yet. Its title and its content can change. The plan in Section 13.1 lists it: the formal proof.

Each section has examples and exercises with hints. Each section ends with a list of what it does not prove, its status and its references.
