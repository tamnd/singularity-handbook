---
title: The theorem and the plan
nodes: []
sources: [KK09, KK05, Kap42, Kuh10, Kuh10b, Kuh-book, Ful93, Har, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The theorem and the plan

This section states the main theorem of the chapter, Theorem 5.1.1. It gives a criterion for its hypothesis on the value group (Lemma 5.1.2), the place of the theorem in the handbook, the setting and the notation of the chapter, the plan of the proof, and the list of the input that the chapter quotes. The proof of Theorem 5.1.1 is at the end of Section 5.5.

### The theorem

**Theorem 5.1.1 (the tame case of corank one).** Let $k$ be an algebraically closed field of characteristic $p > 0$, and let $m \ge 1$. Let $(F, \nu)$ be a valued function field over $k$ with $\operatorname{trdeg}_kF = m + 1$, with a valuation of rank one and the residue field $k$. Let $G = \Gamma_F$ be its value group, and assume that $G$ has the rational rank $m$ and that $\dim_{\mathbb{F}_p}G/pG = m$. Then M($F$) holds (Definition 3.45.3), and $\nu$ has local uniformization on $F$.

Status: a result of this project, with cited input (Proposition 3.55.19 and, through it, [Kuh10b, Proposition 2.8]; Proposition 3.50.7 and, through it, Theorem 3.47.2; [Kuh10, Theorem 1.1]; [Kap42, Theorem 3]; [Har, Chapter I, Theorem 1.8A]; the quoted results of Section 4.2). When $G$ is not finitely generated, the proof gets M($F$) from Proposition 5.5.8. That proposition builds the infinite chain of key polynomials directly (Lemma 5.5.6) and replaces [Ful93, Section 2.6] by Lemma 5.5.7, so it uses neither Theorem 3.46.15 nor [Ful93]. It still uses the toric chart of Propositions 3.47.5 and 3.47.7 for an infinite chain. The project knows no literature support for this chart. It had one line by line check inside the project and no outside reading. HR($F$) does not use Section 3.47. The proof of Theorem 5.1.1 is new, and it is not yet in a journal. Reading status: see the list in the section "Status" below. The reader must treat Theorem 5.1.1 as a claim with a written proof and not as an accepted theorem.

This statement is not in Lean.

*Proof.* The proof is at the end of Section 5.5. It uses Lemma 5.1.2, Propositions 5.4.10 and 5.4.12, Theorem 5.5.3, Lemma 5.5.6 and Proposition 5.5.8. $\square$

The hypotheses are those of the tame case of Section 3.55: the Setting of Section 3.50, with $s = \dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F$ equal to $m$. Section 3.55 treats this case only when an element $t$ of a $p$-basis $(x, t)$ lies in the closure $C$ of the field $K_\infty$ (Proposition 3.55.19). Its section "What this section does not prove" says: "The finite distance over $K_\infty$ is not treated. Example 3.55.21 shows that it occurs already for $m = 1$". Theorem 5.1.1 has no hypothesis on $C$. Its case of an infinite distance is Proposition 3.55.19. Its case of a finite distance is new in the handbook, and the rest of the chapter treats it.

Three remarks place the theorem.

1. Let $G$ be finitely generated. Then $G \cong \mathbb{Z}^m$ (Lemma 3.55.6, part 4), so $G/pG \cong (\mathbb{Z}/p)^m$, and the hypotheses of Theorem 5.1.1 hold. So Theorem 5.1.1 gives Theorem 4.1.3 again, and through Lemma 4.1.4 it gives Theorem 4.1.1 again. The new proof covers $m = 1$, and it does not use Lemma 3.52.12 or Theorem 3.52.13. It still uses Theorem 3.47.2, in case (b) at the level $0$, through Proposition 3.50.7. For this, step (i) of the proof chooses the values of $x_1, \dots, x_m$ as a basis of $G$.
2. For $m = 1$ the case of a finite distance occurs. Example 3.46.17 and the third part of Example 3.55.21 give the group $\mathbb{Z}[1/\ell]$ with a prime $\ell \ne p$ and the element $s = \sum_{n \ge 1}u^{1 - \ell^{-n}}$, whose distance to the base is $1$. Remark 4.6.7 and Volume 5, Lemma 4.7.1, exclude $m = 1$ only over the base $k(x)$, whose value group is discrete. Section 5.6 gives instances (Examples 5.6.2 to 5.6.4).
3. Let $m = 3$. Then $\operatorname{trdeg}_kF = 4$, and $(F, \nu)$ lies in the cell $(3, 1)$ of the table of Section 2.7. If $G \cong \mathbb{Z}^3$ and the distance is finite, this is kernel K1 (Conjecture 2.7.10). Chapter 4 gives a written proof for this kernel, and it has had no outside reading. If $G$ is not finitely generated, this is kernel K2 (Conjecture 2.7.11). Theorem 5.1.1 is a claim on the part of K2 with $\dim_{\mathbb{F}_p}G/pG = 3$, the tame part, and again a claim on K1. The rest of K2, the kernel K3 (Conjecture 2.7.12) and the patching statement of Section 2.9 are not treated here. The status of Conjectures 2.7.10 and 2.7.11 in Section 2.7 does not change, because the proof has had no outside reading.

**Lemma 5.1.2 (the choice of the monomials).** Let $G \subset \mathbb{R}$ be a group of rational rank $m$. Then $\dim_{\mathbb{F}_p}G/pG = m$ if and only if there are $\gamma_1, \dots, \gamma_m \in G$, linearly independent over $\mathbb{Q}$, such that each element of $G/\Gamma_0$ has a finite order prime to $p$, where $\Gamma_0 = \sum_i\mathbb{Z}\gamma_i$. In this case the $\gamma_i$ can be chosen positive, and $\Gamma_0 \cap pG = p\Gamma_0$.

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

*Proof.* Let $\dim_{\mathbb{F}_p}G/pG = m$, and let $\gamma_1, \dots, \gamma_m \in G$ have classes that form a basis of $G/pG$. By Lemma 3.55.6, parts 1 and 2, with $\ell = p$, the $\gamma_i$ are linearly independent over $\mathbb{Z}$, so over $\mathbb{Q}$, and each element of $G/\Gamma_0$ has a finite order prime to $p$. We may replace $\gamma_i$ by $-\gamma_i$, and this does not change $\Gamma_0$ or the property of the classes, so we may take $\gamma_i > 0$. Conversely, let $\gamma_1, \dots, \gamma_m$ be as in the statement. We do not know that $\Gamma \subseteq \Gamma_0$, so $(G, \Gamma_0)$ need not be a union base pair, and we argue directly. First, $G = \Gamma_0 + pG$. Let $g \in G$. Take $d \ge 1$ prime to $p$ with $dg \in \Gamma_0$, and integers $a, b$ with $ad + bp = 1$. Then $g = a(dg) + p(bg)$, with $a(dg) \in \Gamma_0$ and $bg \in G$. Next, $\Gamma_0 \cap pG = p\Gamma_0$. The inclusion $p\Gamma_0 \subseteq \Gamma_0 \cap pG$ is clear. Let $\gamma = ph \in \Gamma_0$ with $h \in G$. Take $d \ge 1$ prime to $p$ with $dh \in \Gamma_0$. Write $\gamma = \sum_in_i\gamma_i$ and $dh = \sum_ih_i\gamma_i$ with integers $n_i, h_i$. Then $d\gamma = p(dh)$ gives $dn_i = ph_i$ for each $i$, because the $\gamma_i$ are linearly independent. Since $d$ is prime to $p$, $p$ divides each $n_i$, so $\gamma \in p\Gamma_0$. These two facts show that the inclusion $\Gamma_0 \to G$ induces an isomorphism $\Gamma_0/p\Gamma_0 \to G/pG$: it is onto by the first fact, and its kernel $(\Gamma_0 \cap pG)/p\Gamma_0$ is $0$ by the second. Since $\Gamma_0 \cong \mathbb{Z}^m$, $G/pG \cong (\mathbb{Z}/p)^m$. The last claim of the statement is the second fact, and in the first direction it holds by the same argument. This is the argument of Lemma 5.2.2, part 1, with $E = 1$, and it does not use $\Gamma \subseteq \Gamma_0$. $\square$

### Setting and notation

Each symbol below is defined here once, or in the statement that the list names. The chapter uses Chapter 4 through the numbered statements that it cites. Some letters of Chapter 4 have another meaning here, and the list says which.

- $k$ is an algebraically closed field of characteristic $p > 0$. For $n \ge 1$, $\mu_n \subset k$ is the group of the $n$-th roots of unity. $\wp(X) = X^p - X$.
- $m \ge 1$, $x = (x_1, \dots, x_m)$, and the values $\nu(x_1), \dots, \nu(x_m)$ are positive real numbers that are linearly independent over $\mathbb{Q}$. $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i)$ and $K = k(x)$, with the monomial valuation.
- In Sections 5.2 and 5.3, as in Section 4.2, $x^g$ for $g \in \mathbb{Q}\Gamma$ is the monomial with rational exponents in the field $H_{\mathbb{Q}\Gamma} = k((x^{\mathbb{Q}\Gamma}))$ of the Hahn series with exponents in $\mathbb{Q}\Gamma$. In Sections 5.4 and 5.5, $x^g$ is an element of $F^h$ or of $\Omega$, defined by a homomorphism $\varphi$ (see below), and $X^g$ is the monomial of a Hahn field.
- A *union base pair* $(G_0, \Gamma_0)$, its *levels*, and the *union base* $K_{G_0} = k(x^{G_0})$ are defined in Definition 5.2.1. $H_{G_0} = k((x^{G_0}))$ is the field of the Hahn series with exponents in $G_0$. $K_{G_0}^h$ is the henselization of $K_{G_0}$ in the field that the context fixes (Lemma 5.2.4, part 3).
- $G \subset \mathbb{R}$ is a group such that $(G, \Gamma)$ is a union base pair. In Theorem 5.1.1 and in Sections 5.4 and 5.5, $G = \Gamma_F$, and the $x_i$ are elements of $F$ chosen in the proof of Theorem 5.1.1. In Chapter 4 the letter $G$ is a group of degrees or a Galois group. Here it is always a value group.
- $\operatorname{dist}(w, L)$, $\operatorname{acc}(w)$, admissible pairs, $\beta_j(h)$, $M(h)$, $J(h)$, defect steps and representatives are as in Definitions 4.2.2 to 4.2.4, with the monomial base replaced by a union base. An element $w \in H_{G_0}$ is *odd* if $\operatorname{supp}(w) \cap pG_0 = \emptyset$.
- In Sections 5.2 and 5.3, $\Omega_H$ is an algebraic closure of $H_G$, with the unique extension of $\nu$. The element $t \in H_G$ has $\lambda = \operatorname{dist}(t, K_G) < \infty$, and $N = K_G(t)^h$. A defect step over $N$ is written $N(\theta)$, with $\wp(\theta) = g \in N$. Chapter 4 calls this field $F^h$, and here $F^h$ is kept for the henselization of $F$. For $\lambda \in \mathbb{Q}\Gamma$, $G_\lambda = G + \mathbb{Z}\lambda$. For $E \ge 1$, $K_{G,E} = K_{p^{-E}G}$, $y = (y_1, \dots, y_m)$ with $y_i = x_i^{1/p^E}$, and $D_E = p^{-E}G/G$.
- In Sections 5.4 and 5.5, $(F, \nu)$ and $t \in F$ are as in Proposition 5.4.10, $\Omega$ is an algebraic closure of $F^h$ with the unique extension of $\nu$, and $E^h$ is the henselization of a subfield $E \subseteq \Omega$ inside $\Omega$ (Lemma 3.52.1). $\varphi \colon G \to (F^h)^\times$ is the homomorphism of Lemma 3.55.11, $x^g = \varphi(g)$, $K_G = k(x^G) \subseteq F^h$ and $B = K_G^h$. The field $B$ is the field $K_\infty$ of Section 3.55.
- A *coordinate of $L$ over $B_0$*, for a henselian field $B_0 \subseteq \Omega$ and a field $L \subseteq \Omega$, is an element $W \in L$ that is transcendental over $B_0$, with $L = B_0(W)^h$, $L | B_0$ immediate and $\operatorname{dist}(W, B_0) < \infty$. This is the definition of Section 4.5 with a union base in place of a henselian monomial base. $\beta_i(f)$, $M_W(f)$ and $J_W(f)$ for $f \in B_0[X]$ are as in Section 4.5.
- $n_0 \ge 1$ is an integer prime to $p$, $G' = n_0^{-1}G$, $A = G'/G$, and $\tilde a \in G'$ is a fixed representative of $a \in A$, with $\tilde 0 = 0$. $\varphi' \colon G' \to \Omega^\times$ is a homomorphism that extends $\varphi$, and $x^{g'} = \varphi'(g')$. $K' = K_G^h(x^{G'})$, $\Pi = \operatorname{Gal}(K' | K_G^h)$, and $\chi_a(\sigma) = \sigma(x^{\tilde a})/x^{\tilde a}$ for $\sigma \in \Pi$. In Chapter 4 the Galois group is called $G$. Here it is called $\Pi$.
- $V$ and $\lambda_V = \operatorname{dist}(V, B)$ are as in Proposition 5.4.12. $S(W)$ and $G_W$ are defined before Lemma 5.5.2.
- HR($F$) is statement 3 of Proposition 3.50.7. M($F$) is the property of Definition 3.45.3.

### The plan

The proof has five steps.

1. The union base. For a union base pair $(G_0, \Gamma_0)$, the field $K_{G_0}^h$ is defectless, and so algebraically maximal (Theorem 5.2.6). The proof works at the levels, where [Kuh10, Theorem 1.1] applies, and it uses that each element of $G_0/\Gamma_0$ has an order prime to $p$. Example 5.2.7 shows that this hypothesis is needed.
2. The dominant index theorem over a union base (Theorem 5.3.8). Sections 4.2 to 4.4 hold over $K_G$ with a short list of changed lines. The ties give $\beta_J \in pG$ and not $\beta_J \in p\Gamma$ (Theorem 5.3.7).
3. The chain (Proposition 5.4.10). The Kummer extension of the base is $F^h(x^{G'})$ with $G' = n_0^{-1}G$, of degree $|G/n_0G|$ (Lemma 5.4.5). Lemma 4.5.4 is false over a union base (Example 5.4.6).
4. The tame descent (Proposition 5.4.12). It gives a coordinate $V$ of $F^h$ over $B$. The perturbation lemma over $B$ (Lemma 5.4.3) is the proof of Lemma 4.5.18 over $B$. It does not use Lemma 3.52.12, and it needs no condition $m \ge 2$.
5. The rational subfield with the full value group (Theorem 5.5.3). The value group of $k(x, W)$ for a coordinate $W$ is $\Gamma + \mathbb{Z}S(W)$ (Lemma 5.5.2). A change of $V$ by a finite sum of monomials of $K_G$ and a perturbation give $V'' \in F$ with $\Gamma_{k(x, V'')} = G$. Then HR($F$) holds. If $G$ is finitely generated, Proposition 3.50.7 gives M($F$). Otherwise the norms of the truncations of $V''$ form an infinite chain of key polynomials (Lemma 5.5.6), and Proposition 5.5.8 with Lemma 3.45.8 gives M($F$).

### The dependence of the parts

Section 5.2 uses Section 3.55, Lemma 3.55.6 and Theorem 4.2.5 with its source. Section 5.3 uses Section 5.2 and Sections 4.2 to 4.4. Section 5.4 uses Sections 5.2 and 5.3 and Sections 4.5 and 4.6. Section 5.5 uses Sections 5.2 to 5.4, Section 3.55, Lemma 3.46.9 and Propositions 3.47.5 and 3.47.7. Section 5.6 uses the whole chapter. The chapter does not use Theorem 3.52.13, Lemma 3.52.12, Theorem 3.52.6 or Proposition 4.6.4.

### The quoted input of the chapter

1. [Kuh10, Theorem 1.1] and Theorems 2.3 and 5.1 of F.-V. Kuhlmann, The defect, in Commutative Algebra, Springer, 2011, 277-318, arXiv 1004.2135, in the form of Theorem 4.2.5. The chapter uses them at each level of a union base (Lemma 5.2.5). Compared with the source (the arXiv texts), as stated in Section 4.1.
2. Kaplansky [Kap42, Theorem 3], in the form of Theorem 4.2.6 (Lemmas 5.4.2 and 5.5.2, and the lemmas of Section 4.2 that use it). Not compared with the source. It was checked only through secondary sources.
3. The theorem of Krull that a Hahn field is maximal: not compared. The chapter uses only that a Hahn field with exponents in a subgroup of $\mathbb{R}$ is henselian, and Section 3.55 notes that the proof of Lemma 3.54.1 gives this.
4. Hensel's lemma, Krasner's lemma, the fundamental inequality, henselizations, the theorem of Lucas, and the standard facts (St1) to (St6) of Section 4.5: standard. The section numbers in the textbooks were not compared.
5. Facts (a), (b) and (c) of Section 3.45 (fact (c) is Krasner's lemma), through Lemma 4.5.18, in Lemma 5.4.3. These are standard. An earlier version of the chapter used Theorem 10.7 of the paper of F.-V. Kuhlmann and I. Vlahu on the relative approximation degree (Math. Z. 276 (2014)) in Lemma 5.4.3. The present text does not use that paper.
6. Proposition 3.55.19, and through it Theorem 3.55.13, which is [Kuh10b, Proposition 2.8]: the form was not compared with the source. The lemmas of Section 3.55 that the chapter uses: Lemmas 3.55.4 to 3.55.6, 3.55.10, 3.55.11, 3.55.14 and 3.55.15 and Proposition 3.55.7. These are results of this project.
7. Section 3.47 and Lemmas 3.45.6 and 3.45.8. When $G$ is not finitely generated, the proof uses the toric chart of Propositions 3.47.5 and 3.47.7 for the chain of Lemma 5.5.6, through Proposition 5.5.8, with [Har, Chapter I, Theorem 1.8A]. It does not use Theorem 3.46.15 or [Ful93] for this. The project knows no literature support for this chart. It had one line by line check inside the project, with no gap found, and no outside reading. When $G$ is finitely generated, the proof chooses the values of $x_1, \dots, x_m$ as a basis of $G$, and it uses Theorem 3.47.2, part 3, in case (b) at the level $0$, through Proposition 3.50.7, as the first route of Chapter 4 does.
8. [KK09, Theorem 1.5] (Theorem 2.7.7): compared with the source. The chapter does not use it. For a finitely generated $G$ it gives local uniformization in the case of an infinite distance, as Section 4.1 says. [KK05, Theorem 1.1] (Theorem 2.7.6) is about the Abhyankar case. The chapter does not use it.

### What this section does not prove

- Local uniformization in characteristic $p$ in dimension 4 or more is open in general. This section does not prove it, and the chapter does not solve the open problem $\mathrm{Res}(p, 4)$.
- The chapter does not treat the wild case $\dim_{\mathbb{F}_p}G/pG < m$, a residue field other than $k$, a rational rank less than $\operatorname{trdeg}_kF - 1$, or a valuation of rank two or more.
- Local uniformization does not give resolution of singularities (Section 2.9). The chapter proves nothing on resolution.
- The chapter does not prove Theorem 3.47.2. When $G$ is not finitely generated, the proof of Theorem 5.1.1 uses its toric chart in case (a) (Propositions 3.47.5 and 3.47.7) through Proposition 5.5.8, and the project knows no literature support for this chart.
- This section proves only Lemma 5.1.2. The proof of Theorem 5.1.1 is in Sections 5.2 to 5.5.

### Status

- Theorem 5.1.1 is a result of this project. The proof is new, and it is not yet in a journal. The open problem is not solved. Theorem 5.1.1 is a claim with a written proof.
- These parts of the proof had one line by line check by a reader of the project who did not write them, and no false step was found: an earlier proof of the algebraic maximality of the union base (Theorem 5.2.6, part 2), the changed Kummer lemma (Lemma 5.4.5), the changed lines of the chain and of the tame descent (Propositions 5.4.10 and 5.4.12), the exact value group (Lemma 5.5.2), and the last theorem (Theorem 5.5.3 and the proof of Theorem 5.1.1).
- In a second check, a reader of the project who did not write them compared the ported proofs of Sections 5.3 and 5.4 line by line with Sections 4.2 to 4.6 (Lemmas 4.2.12 to 4.2.32, Theorems 4.4.2 and 4.4.4, Lemmas 4.5.6 to 4.5.11), and no false step was found. That check also covered Lemmas 5.4.1, 5.4.2 and 5.5.1. Parts 4 and 5 of Example 5.6.1 had no check by a second person.
- No outside expert has read the proof, and it is not in a journal.
- When $G$ is not finitely generated, the proof depends on Propositions 3.47.5 and 3.47.7, the toric chart of case (a), through Proposition 5.5.8. The project knows no literature support for this chart, and it had one check inside the project. The chain comes from Lemma 5.5.6, and the cone from Lemma 5.5.7. The present proofs of Theorem 5.2.6, Lemma 5.4.3, Lemmas 5.5.6 and 5.5.7 and Proposition 5.5.8 follow a referee audit inside the project, and they had no check by a reader of the project who did not write them.
- The proof also depends on Proposition 3.55.19 (and through it on [Kuh10b, Proposition 2.8], which is Theorem 3.55.13), on the lemmas of Section 3.55, on [Kuh10, Theorem 1.1], on [Kap42, Theorem 3], on Lemma 4.5.18 and on [Har, Chapter I, Theorem 1.8A].
- Lemma 5.1.2 is elementary.
- Nothing in this section is in Lean. The map has no nodes for these statements yet.

### Notes and references

The tame case and the field $K_\infty$ are from Section 3.55. The method of the chapter is the method of Chapter 4, moved to a base that is a union of monomial fields. The step that is new in Section 5.5 is the change of the coordinate by an element of the base with a value below the distance. Lemma 3.55.18 uses the same idea in the complete case.

- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: Theorem 1.1 at each level of a union base (Lemma 5.2.5), and through Theorem 3.47.2.
- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010), arXiv 1003.5639. Used: Proposition 2.8 (Theorem 3.55.13), through Proposition 3.55.19 and Lemma 3.55.14. The form was not compared with the source in this chapter.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Theorem 3, in the form of Theorem 4.2.6.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: Theorem 1.5 (Theorem 2.7.7), for comparison only.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. (4) 38 (2005), 833-846. Used: Theorem 1.1 (Theorem 2.7.6), for comparison only.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: henselizations, the defect and the fundamental equality, through Section 3.55.
- [Mat] H. Matsumura, Commutative Ring Theory. Used: Section 26 ($p$-bases), through Lemma 3.55.5.
- [Ful93] W. Fulton, Introduction to Toric Varieties. Used: Section 2.6, inside the proof of Theorem 3.47.2 in case (b), when $G$ is finitely generated. When $G$ is not finitely generated, Lemma 5.5.7 replaces it.
- [Har] R. Hartshorne, Algebraic Geometry. Used: Chapter I, Theorem 4.8A, and Chapter II, Theorem 8.6A, through Lemma 3.55.5, and Chapter I, Theorem 1.8A, inside Proposition 3.47.5.
