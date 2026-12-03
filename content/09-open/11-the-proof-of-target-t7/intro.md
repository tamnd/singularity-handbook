# The proof of Target T7

This chapter starts the study of Target T7 as one text for students. Let $k$ be an algebraically closed field of characteristic $p > 0$, let $K/k$ be a function field of transcendence degree $n$, and let $\nu$ be a valuation of $K/k$ of rank one with residue field $k$. Assume that $\nu$ has local uniformization. Let $a \in K$ be an element that is not a $p$-th power, and let $K' = K(a^{1/p})$. Target T7 asks that the unique extension of $\nu$ to $K'$ has local uniformization. This is one step of degree $p$ of the tower of Section 2.8. Its statement in Lean is the proposition `Singularity.LocalUniformizationPthRootStep p n` (tamnd/singularity-lean#685). It is stated, and it is not proved.

Section 2.8 is a research record. It gives each arrow of the chain from the theorem of Temkin to local uniformization a mark, and it cites the proofs of Volume 5, Chapter 4. This chapter writes the same chain again for students, with full proofs. It proves each fact on value groups, residue fields and towers that the chain uses. It quotes the theorem of Temkin [Tem13, Theorem 1.3.2] and a short list of standard facts: the dimension formula, the structure of finitely generated abelian groups, the theorem of Hölder, and the facts on completions and henselizations of fields of rank one. Each section names the facts that it quotes.

### What the chapter proves, and what it does not prove

The chapter proves the bookkeeping around one step. It splits the class of the valuations of Target T7 into five cells by the transcendence degree $n$, the transcendence defect $s = n - \operatorname{rr}\Gamma_K$ and the value group. It proves that a step $K \subseteq K(a^{1/p})$ does not leave its cell (Corollary 11.2.7). It proves that local uniformization in dimension $n$ for the valuations of one cell is equivalent to the form of the step with one regular center below (Theorem 11.1.8). It proves Target T7 in the cell $s = 1$ with a finitely generated value group, from Target T1 (Theorem 11.2.10). It proves in full that one step is either ramified of index $p$ or immediate, and that the immediate case is the case of defect (Theorem 11.3.6 and Lemma 11.3.7).

The chapter does not prove Target T7 in general. For $n = 4$ Target T7 is open. Its form with one regular center below is equivalent to local uniformization in dimension 4 for these valuations, and Target T7 itself follows from local uniformization. So Target T7 for $n = 4$ in all cells is as hard as local uniformization in dimension 4 for these valuations, and both are open. The chapter does not prove that Target T7, with its hypothesis of local uniformization below, gives local uniformization above the tower. Remark 11.1.9 explains why the tower does not give this. The chapter does not treat the open cells: the wild part of the cell $s = 1$ and the cells with $s \ge 2$. It does not prove the open problem $\mathrm{Res}(p, 4)$ of this volume.

Theorem 11.2.10 is not yet in Lean. Its input, Target T1, is proved in Lean (`Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds`). Part 1 of Theorem 11.3.6 is in Lean. The other statements of the chapter are not in Lean, or they are in Lean only in a more general or a more elementary form, as each statement says.

### The sections

Section 11.1 states Target T7 and its form with a regular center, Target T7$^{\mathrm{rc}}$. It gives the five cells with their status, the Frobenius descent, the tower and the roots with full proofs, and the reduction of local uniformization to Target T7$^{\mathrm{rc}}$, cell by cell (Theorem 11.1.8). Remark 11.1.9 says what separates Target T7 from Target T7$^{\mathrm{rc}}$.

Section 11.2 proves that the class of Target T7 is closed under finite extensions and under subfields of finite index. It proves the facts on transcendence bases, on the inequality $ef \le [L : K]$, on groups of finite index and on residue fields that this needs, and it restates Lemma 2.8.2 and Proposition 2.8.4 with full proofs. It ends with Target T7 in the cell $s = 1$ with a finitely generated value group.

Section 11.3 treats one step. It defines the set $A(a)$, the number $\delta(a)$, case R and case D. It proves Theorem 2.8.6 with self-contained proofs of Volume 5, Theorem 4.6.6 and Corollary 4.6.7, and it proves Lemma 2.8.7 on the henselization.

Each section has worked examples and exercises with hints. Each section ends with a list of what it does not prove, its status and its references.
