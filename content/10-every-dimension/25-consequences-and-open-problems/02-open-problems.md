---
title: Open problems
nodes: [SG0V102503, SG0V102504, SG0V102505, SG0V102506, SG0V102507, SG0V102508, SG0V102509, SG0V10250A, SG0V10250B, SG0V10250C]
sources: [Hir64, Kol07, Abh66, Cut09, RG71, Har, CJS20, Lip78, CP19, Tem08, FV00]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Open problems

This section lists the open problems in the order of the book. Each is a Statement of the book, a Question stated earlier and given here by its number, or a Question stated here for the first time. Each of them is asked as a question: the book takes no view on the answer, and a negative answer to any of them would be as informative as a positive one. A solution of any problem of the first two kinds changes a row of Table 25.1.1. One question about the separable hull of a particular power series, whether it is F-finite, has a negative answer, which we prove (Proposition 25.2.5). Question 25.2.2, whether Statement F implies Statement T over a perfect field, has a positive answer, proved in Lean (Section 19.3).

### The Statements of the method

The three local Statements of Section 8.3 are hypotheses of the main theorem, and each is open in general. We list each once, with what is known about it.

Statement M (Section 8.3 and Statement 13.1.2) is proved for Abhyankar valuations over perfect fields (Theorems 13.4.5 and 13.1.11), [and in transcendence degree at most $2$ over every F-finite field (Propositions 22.3.1 and 22.3.2)]{.unproved latex-cmd="hbwarn"}. Over perfect fields, and over fields finitely generated over a perfect field, it follows from Statements X and T (Theorem 17.5.1, Theorem 17.6.3 and Corollary 17.6.4). Over the other F-finite fields it is Question 25.2.4.

Statement F (Section 8.3 and Chapter 19) is proved in transcendence degree $1$ over every F-finite field (Proposition 19.2.1), at valuations with a discrete value group (Proposition 19.2.2) and at points with a tame coordinate (Theorem 19.2.6). The form over perfect fields, $\mathrm F^{\mathrm{perf}}_n$, follows from Statement F (Proposition 19.1.2) and gives $\mathrm F_m(k)$ for fields $k$ finitely generated of transcendence degree $n - m$ over a perfect field (Theorem 19.2.5); whether it gives Statement F over every F-finite field is not known (Remark 19.1.3). Section 19.3 proves several pieces of a general argument and isolates the missing steps in three narrower Questions: [whether a separating transcendence basis can be chosen with its last member at positive distance from the closure of the algebraic closure of the others]{.unproved latex-cmd="hbwarn"} (Question 19.3.4), [whether every approximate additive flow over a perfect field is overconvergent]{.unproved latex-cmd="hbwarn"} (Question 19.3.5), and [whether a thick valuation of corank $0$ admits no approximate additive flow]{.unproved latex-cmd="hbwarn"} (Question 19.3.6).

Statement C (Section 8.3 and Chapter 21) is proved for torus flows without translations (Proposition 21.2.1). Section 21.3 describes the intended proof in layers and says which steps are missing; three of them are stated as Questions: positive radii of coordinate translations (Question 21.3.1), now answered in Lean; [the passage from the perfect form of Statement C to the F-finite form]{.unproved latex-cmd="hbwarn"} (Question 21.3.2); and [stable refinements at points of corank $0$]{.unproved latex-cmd="hbwarn"} (Question 21.3.3).

**Problem 25.2.1 (Statements O, X and T).** Part IV bases Statement M over perfect fields on three further Statements. Statement O (Statement 16.5.6) is the outside case of the wild one variable step: it asks for a resolving chart when a minimal power approximation is available. Statement O is now proved over perfect fields of characteristic $p$, in Lean (Section 16.5), so it is no longer part of the problem. Statement X (Statement 16.6.4) is the inside case of the same step, at a Krasner pair. Statement X is now proved over perfect fields of characteristic $p$ as well, in Lean (Section 16.6), so it is no longer part of the problem either. Both hold in transcendence degree $d$ if every function field of transcendence degree $d + 1$ has LM, local monomialization in the sense of Definition 13.1.7 (Corollary 17.3.5), but inside the induction of Chapter 14 this is circular (Remark 17.3.6). For $d = 1$ the resolution of surfaces gives LM in transcendence degree $2$ (Proposition 22.3.4), [so Statement X holds in transcendence degree $1$ (Corollary 22.3.5)]{.unproved latex-cmd="hbwarn"}, by a route that does not use Section 16.6. Statement T (Statement 17.2.9) [asks that a function field of positive corank with bounded derivations have a terminal pair]{.unproved latex-cmd="hbwarn"}. [It holds in transcendence degree at most $2$, and in transcendence degree $3$ citing resolution of threefolds, because a monomial chart gives a terminal pair (Corollary 17.2.14)]{.unproved latex-cmd="hbwarn"}; it is open from transcendence degree $4$ on, where that argument is circular (Remark 17.2.15), and over a perfect field it follows from Statement F (Question 25.2.2). A narrower Question of Part IV belongs here: Question 16.4.9, [whether the distance to $l^p$ is bounded by the derivations of a monomial chart without the hypothesis of thickness]{.unproved latex-cmd="hbwarn"}. Question 17.2.11, whether Statement T holds in transcendence degree $2$ and corank $1$ by an argument that does not use Statement F, has a positive answer by Corollary 17.2.14(a).

**Question 25.2.2 (from flows to Statement T).** Let $k$ be a perfect field of characteristic $p$ and $n \ge 1$. Does $\mathrm F_n(k)$ imply Statement $\mathrm T_n$, that is, Statement 17.2.9 for function fields in $\Omega$ (Definition 13.1.1) of transcendence degree at most $n$?

Node: SG0V102503 · Lean: `Singularity.QuestionFToT`, `Singularity.questionFToT`

The answer is yes, and it is proved in Lean: `Singularity.questionFToT`, through `Singularity.Monomialization.statementT_of_approximateAdditiveFlowOver` (tamnd/singularity-lean#3308). The Lean statement has the hypotheses of the Question, and it proves $\mathrm T_n$ for every choice of the field $\kappa$ of Definition 13.1.1. Section 19.3 outlines the proof.

[For $n \le 3$ the answer is yes, because $\mathrm T_n$ holds by Corollary 17.2.14]{.unproved latex-cmd="hbwarn"}, without Statement F; for $n \ge 4$ the answer needs the proof in Lean. By Remark 17.2.10, Statement T does not follow from Statements O and X, and for $n \ge 4$ the only approach to it that the book knows, without presupposing resolution in dimension $n$, goes through Statement F: an overconvergent flow is made a convergent stable family, a Weierstrass divisor $W$ of it gives the last coordinate of a terminal pair, and a coefficient field of its slice gives the subfield. Section 19.3 outlines this proof. The positive answer removes Statement T from the hypotheses of Theorems 22.1.3 and 22.1.4 in every dimension, so Theorem 22.1.3, which does not assume Statement X since Statement X is proved in Lean over perfect fields, rests on Statements F, C and P and Question 8.4.3. [In dimension at most $3$, Corollary 17.2.14 removes it even without Statement F.]{.unproved latex-cmd="hbwarn"}

**Problem 25.2.3 (Statement P and Question 8.4.3).** The main theorem has two hypotheses on the patching, and both are open.

*Statement P* (Section 11.2) collects the inputs of the triple induction of Chapter 11. It has seven parts, of which the first is proved and the other six are open:

1. the base change axiom (V5) of Definition 10.1.2 for the patching system of every link frame, which is proved in Section 11.3, and in Lean (`Singularity.LinkFrame.frameVis_res_of_isFFiniteField`);
2. [gluing, the axiom P1 for the patching system of a link frame]{.unproved latex-cmd="hbwarn"} (Question 11.3.4);
3. [slice gluing, the axiom P2]{.unproved latex-cmd="hbwarn"} (Question 11.3.5);
4. [the axioms P4 and P8 at the points of the link that are not valuative]{.unproved latex-cmd="hbwarn"} (Question 11.4.2);
5. [the axioms P5 and P7 for round frames]{.unproved latex-cmd="hbwarn"} (Question 11.4.6);
6. [the same axioms in codimension zero]{.unproved latex-cmd="hbwarn"} (Question 11.4.7);
7. [the axiom P6 from closure frames]{.unproved latex-cmd="hbwarn"} (Question 11.4.9).

Statement P enters through Theorem 11.2.4 and then Theorem 8.5.1; it is not needed for Theorem 12.3.1, which passes from global property (R) to one blowup with no hypothesis. A related question about the abstract theorem is open as well: it is not known whether any one of the hypotheses P2 to P7 of Theorem 10.2.1 can be dropped when the others are kept (Remark 10.5.4).

*Question 8.4.3* asks whether [Statements $\mathrm M_n(k)$, $\mathrm F_n(k)$ and $\mathrm C_n(k)$ give property (R) at every valuative point of the link of every link frame $A$ with $n(A) \le n$]{.unproved latex-cmd="hbwarn"}. Section 8.4 describes an intended argument in five steps. The first two, the reduction to the torus (Lemma 8.4.4) and the embedding into the Hahn field, are proved. The third, clause (R3), is open at the points of positive codimension, where the flows given by the local Statements must also be compatible with the frame. The last two need a dictionary between monomial charts of subfields of the Hahn field and stable ideals on normalized blowups of the scheme, which is not available.

**Question 25.2.4 (Statement M over F-finite fields).** Let $k$ be an F-finite field of characteristic $p$ that is not finitely generated over any perfect subfield, for instance $k = \mathbb F_p((s))$, and let $n \ge 3$. Does $\mathrm M_n(k)$ hold?

Node: SG0V102504 · Lean: `Singularity.QuestionMonomializationFFinite`

Lean: `Singularity.QuestionMonomializationFFinite`, open. For $n \le 2$ it is `Singularity.questionMonomializationFFinite_of_le_two`, from Proposition 22.3.2, with the hypothesis `Singularity.LocalUniformizationTrdegTwo` in place of A.7.1. With Statements X and T over every perfect field, a positive answer gives Statement M over every F-finite field (Remark 17.6.5).

[For $n \le 2$ the answer is yes (Propositions 22.3.1 and 22.3.2).]{.unproved latex-cmd="hbwarn"} Over such a field neither Theorem 17.6.3 nor Theorem 19.2.5 applies, and Remark 17.6.5 says what a direct proof of Statement M would need. The question is open even under Statements X and T.

### Fields outside class (FU)

Chapter 23 reduces resolution over every field to resolution over F-finite fields and over own-hull fields (Definition 23.3.1) of infinite $p$-degree (Theorem 23.3.7), and Question 23.3.8 asks whether the second kind of field admits resolution. Theorem 23.3.3 constructs such a field as the hull of $\{s, a_0\}$ in $\mathbb F_p(t_1, t_2, \dots)((s))$. A simpler power series gives another. We use the notation of Section 23.1: $C_K(S)$ is the separable hull of $S$ in $K$ (Definition 23.1.6), and $K_{B_0} = \bigcap_e K^{p^e}(B_0)$ (Definition 23.2.3). A finite subset $S$ of a field of characteristic $p$ is $p$-independent exactly when $[K^p(S) : K^p] = p^{|S|}$, since the $p$-monomials in $S$ span $K^p(S)$ over $K^p$ (Definition 3.2.1).

**Proposition 25.2.5 (the hull of a power series).** Let $L = \mathbb F_p(t_1, t_2, \dots)$, $K = L((s))$ and
$$y = \sum_{n \ge 1} t_n^{p^n} s^n \in L[[s]].$$
Every subfield $E \subseteq K$ with $K/E$ separable and $s, y \in E$ has $[E : E^p] = \infty$. In particular $C_K(\{s, y\})$ is an own-hull field of infinite $p$-degree, and $\{s, y\}$ lies in no $K_{B_0}$ with $B_0 \subseteq K$ finite and $p$-independent.

Node: SG0V102505 · Lean: in parts, below

Lean: every such $E$ has infinite $p$-degree, `Singularity.InfLaurent.not_isFFiniteField_of_isSeparablyPlaced_hull`. The hull $C_K(\{s, y\})$ is an own-hull field, `Singularity.InfLaurent.isOwnHull_sepHull_hull`, of infinite $p$-degree, `Singularity.InfLaurent.not_isFFiniteField_sepHull_hull`, and $\{s, y\}$ lies in no $K_{B_0}$, `Singularity.InfLaurent.not_subset_pClosure_hull`. So the question whether $C_K(\{s, y\})$ is F-finite, `Singularity.QuestionHullExample`, has the negative answer `Singularity.not_questionHullExample`.

*Idea of the proof.* Sorting the terms of $y$ by the residue of $n$ modulo $p$ writes $y = \sum_{i < p} s^i c_i^p$ with series $c_i$ that again have the same shape, and Lemma 23.1.2(c) puts every $c_i$ in $E$. Repeating this along the residues of $p^m$ modulo $p, p^2, \dots, p^{p^m}$ ends at a series whose constant term is $t_{p^m}$ and whose other terms are $p$-th powers times powers of $s$. These series, one for each $m$, are $p$-independent.

*Proof.* Step 1 (the pieces of $y$). Call a pair $(e, j)$ of integers with $e \ge 0$ and $0 \le j < p^e$ *admissible* if $j = 0$ or $j \ge e$. For admissible $(e, j)$ put
$$y_{e, j} = \sum_{n \ge 1,\ n \equiv j \bmod p^e} t_n^{p^{n - e}}\, s^{(n - j)/p^e} \in L[[s]].$$
This makes sense: every $n$ in the sum satisfies $n \ge e$, since $n \ge j \ge e$ if $j \ge 1$, and $n$ is a positive multiple of $p^e$, so $n \ge p^e > e$, if $j = 0$. The exponents $(n - j)/p^e$ are nonnegative integers. For $e = 0$ the only pair is $(0, 0)$, and $y_{0, 0} = y$.

Step 2 (the recursion). Let $e \ge 1$ and $0 \le r < p^{e-1}$, and assume that $(e - 1, r)$ and all the pairs $(e, r + ip^{e-1})$ with $0 \le i < p$ are admissible. Then
$$y_{e-1, r} = \sum_{i=0}^{p-1} s^i\, y_{e,\, r + ip^{e-1}}^p.$$
Indeed, an integer $n \equiv r \bmod p^{e-1}$ satisfies $n \equiv j \bmod p^e$ for exactly one $j = r + ip^{e-1}$ with $0 \le i < p$, and then $(n - r)/p^{e-1} = i + p(n - j)/p^e$, so that
$$t_n^{p^{n-e+1}}\, s^{(n-r)/p^{e-1}} = s^i\big(t_n^{p^{n-e}}\, s^{(n-j)/p^e}\big)^p.$$
Summing over $n$ gives the formula, since the Frobenius of $L[[s]]$ is additive and commutes with $s$-adically convergent sums.

Step 3 (descent along a path). Let $E$ be as in the proposition. The set $\{s\}$ is $p$-independent in $K$ (Worked example 23.2.8(i), with $N = 0$). Fix $m \ge 0$, put $N = p^m$, and for $0 \le e \le N$ let $j_e$ be the remainder of $N$ modulo $p^e$, so $j_0 = 0$ and $j_N = N$ because $p^N > N$. We show by induction on $e$ that $(e, j_e)$ is admissible and $y_{e, j_e} \in E$. For $e = 0$ this is $y \in E$. Let $1 \le e \le N$ and put $r = j_{e-1}$; then $j_e = r + i_0p^{e-1}$ for some $0 \le i_0 < p$. All pairs $(e, r + ip^{e-1})$ with $0 \le i < p$ are admissible. If $p^{e-1} \le N$, then $p^{e-1}$ divides $N = p^m$, so $r = 0$, and $r + ip^{e-1}$ is either $0$ or at least $p^{e-1} \ge e$. If $p^{e-1} > N$, then $r = N \ge e$, and $r + ip^{e-1} \ge e$. So Step 2 applies:
$$y_{e-1, r} = \sum_{i=0}^{p-1} s^i\, y_{e,\, r + ip^{e-1}}^p,$$
with $y_{e-1, r} \in E$ by induction, and with coefficients $y_{e, r+ip^{e-1}} \in L[[s]] \subseteq K$. By Lemma 23.1.2(c), applied with $B_0 = \{s\}$, every $y_{e, r+ip^{e-1}}$ lies in $E$, in particular $y_{e, j_e}$.

For $e = N$ we get $w_m = y_{N, N} \in E$. The integers $n \ge 1$ with $n \equiv N \bmod p^N$ are $n = N + qp^N$ with $q \ge 0$, so
$$w_m = t_{p^m} + \sum_{q \ge 1} t_{p^m + qp^{N}}^{\,p^{qp^N}}\, s^q.$$

Step 4 (independence). Put $u_m = w_m - t_{p^m} = \sum_{q \ge 1} c_qs^q$, where $c_q = t_{p^m + qp^N}^{p^{qp^N}}$ lies in $L^p$ because $qp^N \ge 1$. Sorting $q$ by its residue modulo $p$ gives $u_m = \sum_{i < p} s^ig_i$ with $g_i = \sum_{q \equiv i \bmod p} c_qs^{q - i} \in L^p((s^p)) = K^p$. So $u_m \in K^p[s]$, and for every $M \ge 0$
$$K^p(s, w_0, w_1, \dots, w_M) = K^p(s, t_1, t_p, \dots, t_{p^M}).$$
The set $\{s, t_1, t_p, \dots, t_{p^M}\}$ is a subset of $\{s, t_1, \dots, t_{p^M}\}$, which is $p$-independent in $K$ by Worked example 23.2.8(i), so the field above has degree $p^{M+2}$ over $K^p$, and $\{s, w_0, \dots, w_M\}$, which has $M + 2$ elements, is $p$-independent in $K$. Since $E^p \subseteq K^p$, a family in $E$ that is linearly independent over $K^p$ is linearly independent over $E^p$; so $\{s, w_0, \dots, w_M\}$ is $p$-independent in $E$, and $[E : E^p] \ge p^{M+2}$. As $M$ is arbitrary, $[E : E^p] = \infty$.

Step 5 (the consequences). The hull $C_K(\{s, y\})$ is separably placed in $K$ and contains $s$ and $y$ (Proposition 23.1.7(a)), so it has infinite $p$-degree, and it is an own-hull field by Proposition 23.3.2(a). If $\{s, y\} \subseteq K_{B_0}$ for a finite $p$-independent $B_0$, then by Corollary 23.2.5 the set $\{s, y\}$ lies in an F-finite subfield $K_0$ with $K/K_0$ separable, which contradicts what we have proved. $\square$

The proposition gives a second own-hull field of infinite $p$-degree, $C_K(\{s, y\})$, and so a second test case for Question 23.3.8, which remains the open problem about fields outside class (FU): whether $\mathrm{Res}_n$ holds over own-hull fields of infinite $p$-degree for $n \ge 2$. Unlike the proof of Theorem 23.3.3(b), the proof above does not show that $E$ contains the variables $t_n$; it finds instead the elements $w_m$, which differ from $t_{p^m}$ by elements of $K^p[s]$.

### Embedded resolution, functoriality and centres

**Question 25.2.6 (embedded resolution by one blowup).** Let $k$ be an F-finite field of characteristic $p$ and $n \ge 0$, and assume Statements $\mathrm M_n(k)$, $\mathrm F_n(k)$, $\mathrm C_n(k)$ and $\mathrm P_n(k)$ and a positive answer to Question 8.4.3 for $k$ and $n$. Let $M$ be a regular separated scheme of finite type over $k$ with $\dim M \le n$, and $X \subseteq M$ a reduced closed subscheme. Is there a coherent ideal $J \subseteq \mathcal O_M$ such that the blowup $\operatorname{Bl}_J M \to M$ is an embedded resolution of $X \subseteq M$ in the sense of Definition 1.2.3?

Node: SG0V102506 · Lean: `Singularity.QuestionEmbedded`

Remark 22.2.4 explains why the main theorem does not answer this by a short argument, with the example of a line in $\mathbb A^3$, whose strict transform is removed by the principalization of its ideal. It also describes two steps that would suffice: an ideal containing the ideal of $X$, built from absolute differentials, that agrees with the ideal of $X$ exactly where $X$ is regular and has normal crossings with the boundary; and a separation step that moves the strict transform of $X$ off the exceptional locus. Neither is proved. Since a sequence of blowups is one blowup (Corollary 6.1.8), asking for one blowup of $M$ is no restriction compared with asking for a sequence of blowups.

**Question 25.2.7 (functoriality).** Let $n \ge 3$. Is there a rule that assigns to every reduced separated scheme $X$ of finite type over a field of characteristic $p$, with $\dim X \le n$, a resolution $\pi_X \colon Y_X \to X$, such that for every étale morphism $f \colon X' \to X$ the resolution $\pi_{X'}$ is the base change of $\pi_X$ along $f$?

Node: SG0V102507 · Lean: none

[In characteristic zero such a rule exists in every dimension, and even for smooth morphisms $f$]{.unproved latex-cmd="hbwarn"}; see [Kol07]. [In dimension at most $2$ it exists for excellent schemes in every characteristic: Cossart, Jannsen and Saito construct a resolution that is canonical and functorial for automorphisms and for étale and Zariski localizations]{.unproved latex-cmd="hbwarn"} [CJS20]. The one blowup of the book is not of this kind. The ideal $J$ of Theorem 22.1.1 is produced by an existence proof, through the compactness of the link and the patching of Chapters 10 to 12, and it depends on choices; nothing in the proof makes it compatible with étale morphisms.

**Question 25.2.8 (blowups in smooth centres).** Let $k$ be a perfect field of characteristic $p$ and $n \ge 3$. Let $X$ be a smooth scheme of finite type over $k$ of dimension $n$ and $q \colon X' \to X$ a proper birational morphism. Is there a sequence of blowups $X_m \to X_{m-1} \to \dots \to X_1 = X$, each along a closed subscheme smooth over $k$, such that the composite $X_m \to X$ factors through $q$?

Node: SG0V102508 · Lean: none

This is not the main theorem. The one blowup $\operatorname{Bl}_J X \to X$ of the book has a centre $V(J)$ that is in general singular, and a blowup in a singular centre is not a sequence of blowups in smooth centres. The question is the second condition of the hypothesis of Friedlander and Voevodsky described in Section 25.1 [FV00, Definition 3.4], for birational morphisms. The known cases come from principalization. By the flattening theorem of Raynaud and Gruson [RG71], $q$ is dominated by the blowup $\operatorname{Bl}_I X \to X$ of a coherent ideal $I$; and by the universal property of blowing up [Har, Proposition II.7.14], any $X_m \to X$ on which $I\mathcal O_{X_m}$ is invertible factors through $\operatorname{Bl}_I X$, hence through $q$. So the answer is yes whenever ideals on smooth schemes of dimension $n$ over $k$ can be principalized by blowups in smooth centres. [In characteristic zero this is Hironaka's theorem]{.unproved latex-cmd="hbwarn"} [Hir64]. [For $n = 3$ and $k$ algebraically closed it follows from Cutkosky's principalization of ideals on nonsingular threefolds by blowups of points and nonsingular curves]{.unproved latex-cmd="hbwarn"} [Cut09, Theorem 1.3]. The question assumes $n \ge 3$ because [the same question for $n \le 2$ has a positive answer, at least for $k$ algebraically closed]{.unproved latex-cmd="hbwarn"}: after a resolution of $X'$ [Lip78], a birational morphism of smooth surfaces is a sequence of blowups of points [Har, Section V.5]. For $n = 3$ over perfect fields that are not algebraically closed, and for $n \ge 4$, the question is open.

**Question 25.2.9 (large characteristic).** Let $n \ge 4$. Is there an integer $p_0(n)$ such that every reduced separated scheme of finite type and of dimension at most $n$ over a perfect field of characteristic $p \ge p_0(n)$ has a resolution?

Node: SG0V102509 · Lean: none

Abhyankar's resolution of threefolds first needed $p > 5$ [Abh66], a restriction that was later removed. Section 24.3 explains why a bound on $p$ in terms of the dimension alone does not keep the orders of the ideals met in the induction of characteristic zero below $p$. For $n \ge 4$ no proof of resolution is known under any bound of this kind. The method of the book does not distinguish large primes: its Statements are asked for every $p$, and a proof of them for one $k$ would not depend on the size of $p$.

### Other ground schemes, and an algorithm

**Question 25.2.10 (quasi-excellent schemes).** Let $n \ge 4$. Does every reduced quasi-excellent Noetherian scheme of dimension at most $n$ have a resolution in the sense of Definition 1.1.3?

Node: SG0V10250A · Lean: none

[The answer is yes in dimension at most $2$ for excellent schemes]{.unproved latex-cmd="hbwarn"} [Lip78], [CJS20], [in dimension $3$ for quasi-excellent schemes, including schemes of mixed characteristic]{.unproved latex-cmd="hbwarn"} [CP19], [and in every dimension for quasi-excellent schemes over $\mathbb Q$]{.unproved latex-cmd="hbwarn"} [Tem08]. The method of the book needs a ground field: the link is defined for pairs of finite type over $k$ (Chapter 7), and the local Statements and the patching use an F-finite $k$ (Chapter 8). Its extension to F-finite excellent schemes of characteristic $p$ that are not of finite type over a field, such as spectra of complete local rings, would be a first step, and it is a separate problem from the case of mixed characteristic.

**Question 25.2.11 (non-separated schemes).** Let $k$ be an F-finite field of characteristic $p$ and $n \ge 0$, and assume the hypotheses of Theorem 22.1.1. Let $X$ be a reduced scheme of finite type over $k$ with $\dim X \le n$, not necessarily separated. Is there a coherent ideal $J \subseteq \mathcal O_X$ with $V(J) = \operatorname{Sing} X$ such that $W = \operatorname{Bl}_J X$ is regular and the preimage of $\operatorname{Sing} X$ in $W$ is an snc divisor?

Node: SG0V10250B · Lean: `Singularity.QuestionNonSeparated`

Remark 22.1.2 explains where the proof of Theorem 22.1.1 uses separatedness and why the one blowups of an affine cover need not glue. Since the blowup of a coherent ideal is local on $X$, a functorial answer to Question 25.2.7 for open immersions would settle this question, but the book gives no such answer.

**Question 25.2.12 (bounds).** Let $n, N, d \ge 1$. Is there an integer $D = D(n, N, d)$ with the following property: for every F-finite field $k$ of characteristic $p$ and every reduced closed subscheme $X \subseteq \mathbb A^N_k$ of dimension at most $n$ cut out by polynomials of degree at most $d$, there is a coherent ideal $J$ of $X$ generated by the images of polynomials of degree at most $D$, with $V(J) = \operatorname{Sing} X$, such that $\operatorname{Bl}_J X$ is regular and the preimage of $\operatorname{Sing} X$ is an snc divisor?

Node: SG0V10250C · Lean: none

The question is the effective form of the main theorem. Over a field in which one can compute, such as $\mathbb F_p(t_1, \dots, t_r)$, regularity of a given blowup can be decided with the absolute Jacobian criterion (Theorem 3.3.6), so once a strong resolution is known to exist, one can be found by search through the ideals of increasing degree; the content of the question is a bound that does not depend on the coefficients of the equations or on the field. The proof of the book gives no bound: it uses the compactness of the normalized link (Chapter 7), a finite subcover chosen without control (Chapter 10), and the existence of flows and stable charts, which are not constructed.

### Which problems belong to the method

The problems fall into two groups. The first group is tied to the method of the book: Statements M, F and C, Problems 25.2.1 and 25.2.3, Questions 25.2.2 and 25.2.4, Question 23.3.8 with Proposition 25.2.5 as a test case, and Questions 25.2.6 and 25.2.11. If Statements M, F, C and P and Question 8.4.3 were settled positively over every perfect field and in every dimension, resolution in the form of Theorem 22.1.1 would hold over every perfect field, and Question 25.2.9 would have a positive answer with $p_0(n) = 2$; Questions 25.2.6 and 25.2.11 would then ask how far the same method goes. The second group is independent of the Statements: Questions 25.2.7, 25.2.8, 25.2.10 and 25.2.12, and Conjecture 24.7.4 on patching local uniformizations in dimension $4$. A proof of the Statements would not answer them, and a solution of one of them would not prove the Statements.
