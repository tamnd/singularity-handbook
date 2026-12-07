---
title: The main theorem and its status
nodes: [SG0V10010F, SG0V10010G, SG0V10010H, SG0V10010J, SG0V10010K, SG0V10010M, SG0V10010N, SG0V10010P]
sources: [Mat, Har, EGA4, RegSm, KK05, Kat94, Niz06]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The main theorem and its status

This section states what the book proves, and on what it depends. The main theorem is an implication: three local statements about valuations, called Statements M, F and C, imply resolution in every dimension by one blowup, provided that they give a local property of the normalized link, property (R), at each of its valuative points. Whether they do is Question 8.4.3, which the book does not answer, and the main theorem assumes a positive answer. The rest of the implication, from property (R) to one blowup, is proved in the book under one more hypothesis, Statement P (Section 11.2), which collects the inputs of the triple induction of Chapter 11 that the book does not prove; the main theorem assumes it too. The three Statements are not proved in general, and so resolution in dimension $n \ge 4$ in characteristic $p$ is not proved here either. We first fix the ground fields.

### Ground fields

**Definition 1.6.1 (F-finite field).** A field $k$ of characteristic $p > 0$ is *F-finite* if $[k : k^p] < \infty$.

Node: SG0V10010F · Lean: none

Every perfect field is F-finite, with $[k : k^p] = 1$. The field $\mathbb F_p(t_1, \dots, t_r)$ is F-finite with $[k : k^p] = p^r$, and a finitely generated extension of an F-finite field is F-finite (Section 3.4). The field $\mathbb F_p(t_1, t_2, \dots)$ in infinitely many variables is not F-finite (Exercise 1.9.10). F-finiteness is the finiteness condition under which the method works: over an F-finite field the absolute derivations of a function field form a finite-dimensional vector space (Chapter 3), and F-finite Noetherian rings are excellent (Section 3.4), so normalization is finite and singular loci are closed.

**Definition 1.6.2 (class (FU)).** A field $K$ of characteristic $p > 0$ is in *class (FU)* if every finite subset of $K$ lies in an F-finite subfield $K_0 \subseteq K$ such that the extension $K/K_0$ is separable.

Node: SG0V10010G · Lean: none

Every F-finite field is in class (FU): take $K_0 = K$. Section 23.2 shows that every separably generated extension of an F-finite field, and every algebraic extension of an F-finite field, is in class (FU); the proof of the second uses Mac Lane's criterion for separability (Theorem 3.2.7). A field outside class (FU) is $\mathbb F_p(t_1, t_2, \dots)((s))$; Section 23.3 proves this.

**Example 1.6.3 (three fields).** We check the examples above by hand.

1. *The field $k = \mathbb F_3(t)$ of Example 1.1.7.* Here $k^3 = \mathbb F_3(t^3)$ and $k = k^3(t)$. The element $t$ is a root of $X^3 - t^3$ over $k^3$, and $t \notin k^3$, since every nonconstant element of $\mathbb F_3(t^3)$ has degree divisible by $3$ as a rational function of $t$. In characteristic $3$ the polynomial $X^3 - t^3 = (X - t)^3$ has $t$ as its only root, so it has no root in $k^3$; being of degree $3$, it is irreducible. Hence $[k : k^3] = 3$, with basis $1, t, t^2$, and $k$ is F-finite. In the language of Chapter 3, $\{t\}$ is a $p$-basis of $k$.
2. *The field $k = \mathbb F_p((t))$.* Since Frobenius is a ring homomorphism and fixes $\mathbb F_p$, $(\sum_i a_i t^i)^p = \sum_i a_i t^{ip}$, so $k^p = \mathbb F_p((t^p))$. Every $f = \sum_i a_i t^i \in k$ can be written uniquely as $f = \sum_{j=0}^{p-1} t^j f_j$ with $f_j \in \mathbb F_p((t^p))$, by sorting the exponents $i$ by their residue $j$ modulo $p$. So $k = \bigoplus_{j < p} t^j k^p$, and $[k : k^p] = p$.
3. *The field $K = \mathbb F_p(t_1, t_2, \dots)$.* It is not F-finite (Exercise 1.9.10), but it is in class (FU). A finite subset $S \subseteq K$ involves only finitely many variables, so $S \subseteq K_0 = \mathbb F_p(t_1, \dots, t_m)$ for some $m$. The field $K_0$ is F-finite with $[K_0 : K_0^p] = p^m$, and $K = K_0(t_{m+1}, t_{m+2}, \dots)$ is purely transcendental over $K_0$, hence separable over $K_0$.

So the field over which the curve $y^2 = x^3 + t$ of Example 1.1.7 is regular and not smooth is covered by the main theorem, and so are the local fields of positive characteristic.

### The three local statements

The method of the book, outlined in Chapter 2, works on a compact space of rank one valuations, the normalized link of Chapter 7, and asks for three properties at each of its points. We call them *Statements* rather than conjectures. They are stated precisely in Section 8.3; the book proves them in some cases and uses them as hypotheses in the main theorem. Here we state Statement M in full and Statements F and C in words. Each depends on an F-finite field $k$ of characteristic $p$ and an integer $n \ge 0$, and we write $\mathrm M_n(k)$, $\mathrm F_n(k)$ and $\mathrm C_n(k)$. The *rational rank* $\operatorname{rr}(v)$ of a valuation $v$ is the dimension of $\Gamma_v \otimes \mathbb Q$ over $\mathbb Q$, where $\Gamma_v$ is the value group, and $\kappa_v$ is its residue field (Chapter 4).

**Statement M (monomialization of rank one valuations).** For every function field $K/k$ with $\operatorname{trdeg}_k K \le n$, every valuation ring $V$ of $K$ of rank one with $k \subseteq V$, every finitely generated $k$-subalgebra $A \subseteq V$ with fraction field $K$ and every finite set $\Psi \subseteq K^\times$, there are a finitely generated $A$-subalgebra $B \subseteq V$ and a regular system of parameters $x_1, \dots, x_d$ of the regular local ring $R = B_{\mathfrak m_V \cap B}$ such that every $\psi \in \Psi$ is a unit of $R$ times a Laurent monomial in $x_1, \dots, x_r$, where $r = \operatorname{rr}(V)$.

Node: SG0V10010H · Lean: none

With $\Psi = \emptyset$, Statement M asserts that $V$ admits local uniformization (Definition 1.5.8): given a finite set $S \subseteq V$, choose $A$ containing $S$. The finite set $\Psi$ makes the statement stronger, and the strength is what the patching needs. A small case shows the shape of the conclusion. Let $v$ be the order of vanishing at the origin on $K = k(x, y)$, so $v(f)$ is the least degree of a monomial of $f \in k[x, y]$; it has rank one and $r = 1$. Take $A = k[x, y]$ and $\Psi = \{y\}$. At the centre $(x, y)$ of $v$ on $A$, the element $y$ is not a unit times a power of one parameter. Put $B = A[y/x] = k[x, y_1]$ with $y_1 = y/x$. Then $v(y_1) = 0$ and the residue of $y_1$ is transcendental over $k$, so the centre of $v$ on $B$ is the prime $(x)$, the local ring $R = k[x, y_1]_{(x)}$ is a discrete valuation ring with parameter $x_1 = x$, and $y = x_1 \cdot y_1$ with $y_1$ a unit of $R$. Here $d = 1$, although $K$ has transcendence degree $2$: the centre need not be a closed point. When $v$ is an Abhyankar valuation, Statement M is proved in Chapter 13, with the theorem of Knaf and Kuhlmann [KK05] as a model; Example 2.3.2 works one such case by hand.

**Statement F (approximate additive flows).** Let $K/k$ be a function field with $\operatorname{trdeg}_k K = m \le n$, and $v$ a valuation of $K$ of rank one, trivial on $k$, such that $\operatorname{rr}(v) + \operatorname{trdeg}_k \kappa_v < m$ (so $v$ is not an Abhyankar valuation) and $v$ is *absolutely thick*: for every additive derivation $D$ of $K$ there is a constant $C$ with $|Dg|_v \le C |g|_v$ for all $g \in K$. Then there is an *approximate additive flow* at $v$ with a positive radius: a ring homomorphism $\theta \colon K \to K[[T]]$ with constant term the identity that moves $v$ in a controlled way for $|T|$ below a radius $\Lambda > 0$.

Node: SG0V10010J · Lean: none

The precise conditions on $\theta$ are in Section 8.3 and Chapter 18. In characteristic zero a derivation $D$ gives such a map directly, the exponential $\exp(TD) = \sum_{i \ge 0} T^i D^i / i!$, which is a ring homomorphism $K \to K[[T]]$ by the Leibniz rule. In characteristic $p$ the factorials $i!$ vanish for $i \ge p$, the exponential does not exist, and Statement F asks for an approximate replacement where it is needed.

**Statement C (stable charts).** Let $L$ be a subfield of transcendence degree at most $n$ over $k$ of a Hahn field $\kappa((t^{\mathbb R}))$ containing $k$ (Chapter 5). Suppose given generic flows with group laws over a Gauss extension of $L$, at whose embeddings Statement M holds. Then, after a further Gauss extension by a generic point of a polydisc, there is a monomial chart that monomializes a given finite set of elements and at which the flows are stable.

Node: SG0V10010K · Lean: none

In words: Statement M gives, at one valuation, a chart in which given elements are monomials; Statement C asks that such a chart can be chosen so that it keeps working at all nearby valuations reached by the flows of Statement F. Over an imperfect field $k$, stability means stability under flows that are near the identity on $k$ (Definition 20.3.6). The Hahn field model and the exact form are in Chapter 20 and Section 8.3.

### The main theorem

Recall from Remark 1.2.9 that a *pair* $(X, B)$ over $k$ is a reduced separated scheme $X$ of finite type over $k$ with a closed nowhere dense subset $B \supseteq \operatorname{Sing} X$, and that a strong resolution of the pair by one blowup is a coherent ideal $J$ with $V(J) \subseteq B$, $W = \operatorname{Bl}_J X$ regular and $\pi^{-1}(B)$ an snc divisor on $W$ (Definition 8.1.3).

**Theorem 1.6.4 (main theorem, conditional form).** Let $k$ be an F-finite field of characteristic $p > 0$ and $n \ge 0$, and assume $\mathrm M_n(k)$, $\mathrm F_n(k)$ and $\mathrm C_n(k)$, Statement $\mathrm P_n(k)$ of Section 11.2, and that Question 8.4.3 has a positive answer for $k$ and $n$. Then:

1. every pair $(X, B)$ over $k$ with $\dim X \le n$ has a strong resolution by one blowup;
2. every reduced separated scheme $X$ of finite type over $k$ with $\dim X \le n$ has a strong resolution $\pi \colon \operatorname{Bl}_J X \to X$ (Definition 1.2.5), and hence a log resolution and a resolution (Proposition 1.2.8);
3. in (1), for a given coherent ideal $\mathcal I \subseteq \mathcal O_X$ with $V(\mathcal I) \subseteq B$, the ideal $J$ can be chosen so that $\mathcal I \mathcal O_W$ is locally a monomial in local equations of the components of $\pi^{-1}(B)$.

Node: SG0V10010M · Lean: none

$$\mathrm M_n(k) \wedge \mathrm F_n(k) \wedge \mathrm C_n(k) \wedge \mathrm P_n(k) \wedge \text{(a positive answer to Question 8.4.3)} \Longrightarrow \text{every reduced separated } X \text{ of finite type over } k \text{ with } \dim X \le n \text{ has a strong resolution } \operatorname{Bl}_J X \to X.$$

This is Theorem 22.1.1. Part (2) follows from part (1) for the pair $(X, \operatorname{Sing} X)$, which is a pair because $\operatorname{Sing} X$ is closed (Section 3.4) and contains no generic point of $X$ (Remark 1.2.6). Indeed, if $J$ is a strong resolution of this pair, then $V(J) \subseteq \operatorname{Sing} X$, and $X \setminus V(J)$ is isomorphic to an open subscheme of the regular scheme $W$, so $\operatorname{Sing} X \subseteq V(J)$; hence $\pi^{-1}(V(J)) = \pi^{-1}(\operatorname{Sing} X)$ is an snc divisor. Part (3) applied to a regular $X$ and $B = V(\mathcal I)$ gives a principalization of $\mathcal I$ by one blowup (Section 8.1). The word "separated" is a hypothesis of the proof: the method works with valuations and their centres, and a valuation has at most one centre on a separated scheme, by the valuative criterion of separatedness [Har, Theorem II.4.3]. Remark 22.1.2 discusses where the hypothesis enters. A reader who wants the proof needs Part II, Part III and Chapter 22: a positive answer to Question 8.4.3 says that Statements M, F and C give property (R) at every valuative point of the link, and Theorem 8.5.1, proved in Chapter 12 from Chapters 9 to 11 under Statement P, shows that property (R) at every valuative point gives one blowup that resolves.

**Corollary 1.6.5 (perfect fields).** Let $k$ be a perfect field of characteristic $p > 0$ and $n \ge 0$, and assume $\mathrm M_n(k)$, $\mathrm F_n(k)$, $\mathrm C_n(k)$ and $\mathrm P_n(k)$, and that Question 8.4.3 has a positive answer for $k$ and $n$. Then the conclusions of Theorem 1.6.4 hold over $k$, and the scheme $W$ of a strong resolution is smooth over $k$.

Node: SG0V10010N · Lean: none

*Proof.* A perfect field is F-finite, so Theorem 1.6.4 applies. The scheme $W = \operatorname{Bl}_J X$ is projective over $X$, hence of finite type over $k$, and it is regular. A regular scheme of finite type over a perfect field is smooth over it [RegSm]. $\square$

This is Corollary 22.2.3. Over the imperfect field $\mathbb F_3(t)$ the last assertion fails already for curves: the curve of Example 1.1.7 is regular, is its own strong resolution (Remark 1.2.6), and is not smooth over $k$.

**Theorem 1.6.6 (fields of class (FU)).** Let $K$ be a field of characteristic $p > 0$ in class (FU) and $n \ge 0$. Assume $\mathrm M_n(k)$, $\mathrm F_n(k)$, $\mathrm C_n(k)$ and $\mathrm P_n(k)$, and a positive answer to Question 8.4.3 for $k$ and $n$, for every F-finite subfield $k \subseteq K$ such that $K/k$ is separable. Then every reduced separated scheme of finite type over $K$ of dimension at most $n$ has a strong resolution by one blowup.

Node: SG0V10010P · Lean: none

This is Theorem 23.2.2, and its proof needs Chapter 23 and Section 3.2 in addition to Theorem 1.6.4. The idea is short. A scheme $X$ of finite type over $K$ is defined by finitely many equations, so it comes by base change from a scheme $X_0$ over a subfield generated by finitely many elements [EGA4, Section 8]; by the definition of class (FU) we may take this subfield to be an F-finite $k$ with $K/k$ separable. Theorem 1.6.4 gives a strong resolution $J_0$ of $X_0$, and one shows that $J = J_0 \mathcal O_X$ is a strong resolution of $X$. Blowing up commutes with the flat base change $k \to K$, and since $K/k$ is separable, regularity, the singular locus and the snc condition are preserved by it [EGA4, Section 6]. Separability cannot be dropped: Example 1.1.7 shows that regularity is lost under an inseparable extension of the ground field. Chapter 23 makes this argument precise, with care about the field of definition.

**Remark 1.6.7 (what Statement M rests on).** Part IV proves Statement M over perfect fields from three further statements: Statements O and X, the two wild cases of the one variable step (Chapter 16), and Statement T on terminal pairs under bounded derivations (Statement 17.2.9). This is Theorem 17.5.1. So over a perfect field the main theorem holds under Statements O, X, T, F, C and P and a positive answer to Question 8.4.3 (Theorem 22.1.3). Statement T is expected to follow from Statement F, and Chapter 19 outlines how the method would obtain it (Question 25.2.2); this is not proved. Over fields finitely generated over a perfect field, Theorem 17.6.3 proves Statement M from the same three statements. Over the other F-finite fields, such as $\mathbb F_p((s))$, Statement M is open (Question 25.2.4).

**Remark 1.6.8 (what is not claimed).** The book does not claim embedded resolution. A strong resolution of the pair $(M, X)$ for a hypersurface $X$ in a regular $M$ makes the total transform of $X$ an snc divisor, but the one blowup form does not by a short argument give a blowup that is an isomorphism over the regular part of $X$ and makes the strict transform regular (Remark 1.2.9). Remark 8.1.9 says what is missing, and Section 22.2 states the question (Remark 22.2.4, Question 25.2.6). The book also does not claim resolution over every field. A field outside class (FU) has infinite $p$-degree, and for such fields resolution is open even under Statements M, F and C (Section 23.3).

### Status

We say plainly what is proved. The main theorem rests on Statements M, F and C, on Statement P, and on a positive answer to Question 8.4.3, which asks whether the three Statements give property (R) at every valuative point of the link. Statement P (Section 11.2) collects the inputs of the triple induction of Chapter 11 that the book does not prove: positive answers to Questions 11.3.4, 11.3.5, 11.4.2, 11.4.6, 11.4.7 and 11.4.9, and the base change axiom (V5). Section 8.4 describes the intended argument and says which of its steps are proved; the main missing piece is a dictionary between monomial charts over the Hahn field and ideals on blowups of the scheme. Over perfect fields Statement M rests in turn on Statements O, X and T, and Statement T is expected from Statement F but not proved. Statements F and C are open in general: Chapters 19 and 21 state them, prove the cases that are known (for Statement F these include transcendence degree one and discrete value groups), and explain what a general proof must do.

The one blowup step, Theorem 12.3.1, holds over every F-finite field, and so does Theorem 8.5.1 under Statement P; neither uses that $k$ is perfect. The field enters only through Chapters 9 to 11, where log Taylor maps, control, the step and global property (R) are built from $p$-bases of $k$ and of residue fields, and these chapters work over every F-finite field. So over an imperfect F-finite field the step rests on the same things as over a perfect one: its hypothesis, property (R) at every valuative point, Statement P and the results of Chapters 9 to 11. The other inputs of Chapter 12 are standard results that need no condition on the field: finiteness of normalization and of integral closure for schemes of finite type over a field, factoriality of regular local rings, and the theorems of Kato [Kat94] and Nizioł [Niz06] on log regular schemes and their resolution by log blowups. Log regularity is Kato's absolute condition on local rings, not log smoothness over $k$, and these theorems hold for log regular schemes with no ground field at all. The scheme produced is regular; over an imperfect field it need not be smooth over $k$, as the curve over $\mathbb F_3(t)$ after Corollary 1.6.5 shows.

What is unconditional today is the following. Theorem 12.3.1, the passage from global property (R) of the trivial frames of a pair to one blowup, is a theorem over every F-finite field. So is Theorem 17.5.1, which reduces Statement M to Statements O, X and T over perfect fields. The known cases of the three Statements are theorems, among them Statement M for Abhyankar valuations (Chapter 13). In dimension at most $3$, resolution in characteristic $p$ is a theorem by the results of Section 1.5, which do not use this book; Section 22.3 compares them with what the method gives there. Theorem 8.5.1, which passes from property (R) at every valuative point to one blowup, needs Statement P in addition, through Theorem 11.2.4. Statement P and Question 8.4.3 are open. In dimension $n \ge 4$, resolution in characteristic $p$ is open.
