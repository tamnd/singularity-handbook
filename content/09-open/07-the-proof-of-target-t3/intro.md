# The proof of Target T3

This chapter gives the main line of the proof of Target T3, as one text for students. Target T3 is Problem 6.1.2, the wild case of corank one. Let $k$ be an algebraically closed field of characteristic $p > 0$, and let $(F, \nu)$ be a valued function field over $k$ of transcendence degree $m + 1$. The valuation has rank one, the residue field is $k$, and the value group $\Gamma_F$ has the rational rank $m$. Put $s = \dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F$. The wild case is $s < m$. Target T3 asks for the property M of $F$ (Definition 3.45.3) and for local uniformization of $\nu$ on $F$ in this case.

Chapter 6 is a research record. It has thirty-two sections, many of them long case studies, and the main line of the proof is hard to find in it. This chapter takes the results of Chapter 6 that the main line needs, and it writes them again with complete proofs, with examples and with exercises. Where a proof of Chapter 6 has a gap, this chapter closes it and says so in a remark.

### What the chapter proves, and what it does not prove

The main theorem of the chapter is Theorem 7.1.3. It is a conditional theorem. It has four parts.

1. If $[\hat F : \hat F^p] \le p^m$, then $F$ satisfies HR($F$): $F$ lies in the henselization of a subfield $k(x, t)$ with $x_1, \dots, x_m$ of independent values. This part has no open hypothesis.
2. If the step by a $p$-th root (UP) holds for the rational rank $m$, then HR($F$) holds for each field $F$ of the Setting with this $m$.
3. HR($F$) gives M($F$) and local uniformization.
4. Conversely, if HR($F$) holds for each field of the Setting with the rational rank $m$, then (UP) holds for this $m$.

So for each $m$, Target T3 follows from (UP) and from the results that the chapter quotes (Corollary 7.1.5). The quoted results are claims of this project with written proofs, and some of them have cited input from the literature. Section 7.1 lists each input with its status.

(UP) is open for each $m \ge 3$ (Problem 6.11.13). So Target T3 is open for each $m \ge 3$. This chapter does not prove it. For $m \le 2$ the field $F$ has the transcendence degree at most 3, and M($F$) follows from Theorem 3.48.7, which rests on the work of Cossart and Piltant and of Cossart, Jannsen and Saito. Target T3 is not new for these $m$. The chapter does not prove local uniformization in characteristic $p$ in dimension 4 or more, and it does not prove the open problem $\mathrm{Res}(p, 4)$ of this volume.

Nothing in this chapter is in Lean. The Lean statement of Target T3 is the open proposition `Singularity.LocalUniformizationWildCorankOne`, and the Lean statement of (UP) is the open proposition `Singularity.StepByPthRootProblem`. Neither has a proof. The Lean work for this chapter is tamnd/singularity-lean#673.

### The sections

Section 7.1 states the setting, the invariants $s$ and $d$, the properties HR and M, Target T3 and (UP). It states the main conditional theorem (Theorem 7.1.3) and its converse (Corollary 7.1.5), and it gives a table of each input with its source and its status. It ends with the plan of the proof: HR gives M, and M gives local uniformization; the case $d \le m$ is proved; the case $d = m + 1$ goes up a tower of steps of degree $p$, and each step needs (UP).

Section 7.2 treats the completion $\hat F$ and its $p$-degree $[\hat F : \hat F^p] = p^d$. It proves the bounds $s \le d \le m + 1$ (Lemma 7.2.3). It proves that $d \le m$ when $F$ lies in the closure of the algebraic closure of a subfield $k(z)$ with $m$ generators, through a form in characteristic $p$ of the theorem of Ax, Sen and Tate (Proposition 7.2.11 and Corollary 7.2.13). It proves that $d = m + 1$ exactly when the generators of $F^h$ are analytically bounded (Theorem 7.2.15), and it gives five equivalent forms of $d \le m$ (Corollary 7.2.18). It closes three gaps in the proofs of Chapter 6 (Remarks 7.2.17 and 7.2.19 and the proof of Proposition 7.2.11). It computes $s$ and $d$ for the examples of Section 6.10 with $m = 1$, and it ends with exercises.

Section 7.3 proves part 1 of Theorem 7.1.3, the case $d \le m$. It restates the results of Sections 6.6 and 6.8 with complete proofs. It finds $x$ with $F$ in the closure $C_x$, it lets a compact group act on $C_x$ to get a dense subfield $k(x, t')$, and it ends with the Krasner step. The main result is Theorem 7.3.12: if $d \le m$, then HR($F$) holds, with no open hypothesis. Corollary 7.3.14 gives M($F$) in this case. The section gives examples with $m = 1$, it lists the steps that it adds to the proofs of Chapter 6 (Remark 7.3.16), and it ends with exercises.

Section 7.4 proves parts 2 and 4 of Theorem 7.1.3. It restates Sections 6.9 and 6.11 with complete proofs: HR($F$) depends only on the completion $\hat F$ (Theorem 7.4.9), HR holds after a purely inseparable change of the base (Theorem 7.4.19), and (UP$_m$) is equivalent to HR for all fields of the Setting with the rational rank $m$ (Theorem 7.4.27). It proves a new result, Proposition 7.4.30: each link of the tower $E_j = F^{p^j}(x)$ is exactly one instance of (UP$_m$), and each instance arises as the top link of a tower whose next level is a rational function field. It closes one gap in the proofs of Chapter 6 (Remark 7.4.34). It does not prove (UP$_m$) for any $m \ge 3$.

Section 7.5 proves part 3 of Theorem 7.1.3 again, with complete proofs. It defines states, moves and the property M, and it shows that M gives local uniformization (Lemma 7.5.3) and that M goes up inside the henselization (Lemma 7.5.5). It writes the key polynomial machinery of Section 3.46 again: admissible sequences, the elementary chain and the absence of a limit step. It proves that a value group that is not finitely generated gives an infinite chain (Proposition 7.5.22), and that the base field of a wild field has this property (Corollary 7.5.23). It builds the toric chart of Theorem 3.47.2 in case (a) (Theorem 7.5.30), with Lemma 5.5.7 in the place of a toric subdivision. It proves that M, good rings and HR are equivalent (Theorem 7.5.36). It gives a direct route from HR to local uniformization through the étale lift, without M (Corollary 7.5.39). It is item C7 of tamnd/singularity-handbook#715, and Remark 7.5.42 lists each step that it checked and seven gaps that it repaired. It does not prove (UP$_m$) or Target T3 for any $m \ge 3$.
