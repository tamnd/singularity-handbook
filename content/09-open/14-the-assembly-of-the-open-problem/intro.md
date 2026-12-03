# The assembly of the open problem

This chapter treats Target T0 as one text for students. Target T0 is $\mathrm{Res}(p, 4)$: each variety of dimension at most 4 over each field of characteristic $p$ has a resolution. It is Conjecture 2.1.1, and it is open for each prime $p$. Targets T1 to T9 of this volume each treat one part of it. This chapter puts the parts together. It proves $\mathrm{Res}(p, 4)$ from a list of named statements, and it gives the full proof of each step that connects the statements of the list.

The list has three kinds of statements. The first kind are theorems of the literature, which we cite: the theorem of Lipman in dimension 2, the theorem of Cossart and Piltant in dimension 3, the theorem of Knaf and Kuhlmann on Abhyankar valuations [KK05], their theorem on the complete case [KK09, Theorem 1.5], and the reduction to rank one [NS14]. The second kind are results of this project: the two arrows of Chapter 13 and Target T1 (Theorem 4.1.1). The third kind are four open statements: the kernels K2 and K3 of Section 2.7, the step $\mathrm{G}(p)$ from algebraically closed fields to all fields, and the patching statement $\mathrm{P}(p)$ of Layer II. The other targets do not enter the list as hypotheses. They are routes toward the open statements, and the chapter says for each target which open statement it serves.

### What the chapter proves, and what it does not prove

The chapter does not prove $\mathrm{Res}(p, 4)$. Its main theorem, Theorem 14.1.3, assumes the four open statements K2, K3, $\mathrm{G}(p)$ and $\mathrm{P}(p)$, and each of them is open for each prime $p$. Proposition 14.1.4 proves that the four statements follow from $\mathrm{Res}(p, 4)$. So the list is not stronger than the problem, and the problem is exactly as hard as the four open statements together, given the cited theorems and the results of this project.

The steps that connect the list are proved in full. Section 14.2 proves the reductions from varieties to local uniformization and patching. Section 14.3 proves local uniformization in each dimension $m \le n$ from the cells by strong induction on $m$. Section 14.4 proves that, over an algebraically closed field, local uniformization in transcendence degree 4 is equivalent to the kernels K2 and K3, and it gives one explicit valuation in each cell of dimension 4.

Lean: the Lean form of the main theorem is in progress (tamnd/singularity-lean#702). Its planned name is `Singularity.T0Assembly.resolutionDimFourCharP_of_kernels`, with the structure `Singularity.T0KernelsFour` of the named statements. The Lean statements of the problem, of the two layers and of the cells are on main, and each section names them. The step of Layer I over an algebraically closed field is `Singularity.localUniformizationAlgClosedFour_of_cellTable_of_arrows`, and it is proved, with the open statements as named hypotheses.

### The sections

Section 14.1 states Target T0, the two layers and the list of named statements. It states the main theorem, Theorem 14.1.3, and its converse, Proposition 14.1.4, and it gives the plan of the chapter.

Section 14.2 proves the reductions from varieties to local uniformization and patching. It reduces a variety to its irreducible components (Proposition 14.2.2), proves that a resolution of an integral variety is a regular modification (Lemma 14.2.3), and proves that resolution in dimension $n$ gives local uniformization in each transcendence degree $m \le n$ (Proposition 14.2.4). It proves that $\mathrm{Res}(p, n)$ is equivalent to the two layers together (Proposition 14.2.5), and it compares Target T8 with the patching statement $\mathrm{P}(p)$ (Proposition 14.2.7).

Section 14.3 proves local uniformization in each dimension by induction. It recalls the two arrows, proves the reduction to the cells for one field at a time (Theorem 14.3.6), and proves by strong induction on $m$ that the cells $(r, s)$ with $r + s \le n$ give $\mathrm{LU}(p, m)$ for each $m \le n$ (Theorem 14.3.7).

Section 14.4 treats the four cells of dimension 4. The cell $(4, 0)$ is cited. In the cell $(3, 1)$ the finitely generated part is Target T1, and the other part is kernel K2, with Targets T2 and T3. In the cells $(2, 2)$ and $(1, 3)$ the complete case is cited, and the other part is kernel K3, with Targets T4, T5, T7 and T9. The section proves that Layer I over an algebraically closed field is equivalent to K2 and K3 (Theorem 14.4.8 and Proposition 14.4.9), and it builds one explicit valuation in each cell (Lemma 14.4.10).

Section 14.5 treats the ground field. It splits the step $\mathrm{G}(p)$ from algebraically closed fields to all fields into two layers (Definition 14.5.2), proves the easy directions (Lemma 14.5.3), proves that the cell of a valuation does not change over $\bar k$ (Corollary 14.5.10), moves a uniformizing model from $\bar k$ to a finite extension of $k$ (Proposition 14.5.12), and isolates the open descent along that extension (Definition 14.5.13 and Proposition 14.5.14).

Section 14.6 gives the proof of the main theorem with all references, as Theorem 14.6.2, case by case. It derives the regular alterations in dimension 4 (Corollary 14.6.5) and the core problem P1 in dimension 4 (Corollary 14.6.7) from the four open statements, and it proves the form over an algebraically closed field without $\mathrm{G}(p)$ (Theorem 14.6.10).

Section 14.7 runs the assembly in each dimension $n \ge 4$ (Theorem 14.7.5). Target T1 gives the finitely generated part of each cell $(m - 1, 1)$, and the section names the open kernels of each dimension $m$ (Definition 14.7.1) and the literature that holds in each dimension.

Section 14.8 is the ledger: one table of every named statement with its source, its state on paper, its state in Lean and its target. It proves that the table is complete for Theorem 14.6.2 (Proposition 14.8.2), and it describes the Lean form in progress.
