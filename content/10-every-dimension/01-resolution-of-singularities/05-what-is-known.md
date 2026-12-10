---
title: What is known
nodes: [SG0000001A, SG0000001B, SG0000001D, SG0000001K, SG0000001M, SG0000001N, SG0V10010Q, SG0V10010E]
sources: [Abh56s, Lip78, CJS20, Abh66, Cut09, CP08, CP09, CP19, dJ96, ILO14, Tem17, Zar40, KK05, Cut20, KK09, Tem13, NS14, Cut15, Cut24, Har, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## What is known

This section surveys the known results in characteristic $p$, so that the reader can see where the book stands. The results differ in their hypotheses on the ground field and in the form of resolution they give, and we state both each time. Apart from the case of curves (Theorem 1.5.1), none of them is proved in this book; the proofs are long and use methods different from ours. In summary: [resolution is known in dimension at most $3$; in every dimension, a regular scheme can be reached by a proper surjective map of finite degree, but not in general by a birational one; and the local form of the problem, local uniformization, is known in special cases and in general after a finite extension of the function field]{.unproved latex-cmd="hbwarn"}.

### Curves, surfaces and threefolds

**Theorem 1.5.1 (curves).** Every reduced excellent Noetherian scheme of dimension at most $1$, in particular every reduced scheme of finite type and dimension at most $1$ over a field, has a resolution, namely its normalization.

Node: SG0000001A · Lean: `Singularity.Curves.resolutionInDim_one`

*Proof.* This is Theorem 1.1.6. $\square$

**Theorem 1.5.2 (surfaces; Abhyankar, Lipman).** Every reduced excellent Noetherian scheme of dimension at most $2$ has a resolution [Lip78]. For surfaces over an algebraically closed field of characteristic $p$ this was first proved by Abhyankar [Abh56s]. Cossart, Jannsen and Saito construct a canonical resolution and a canonical embedded resolution for excellent schemes of dimension at most $2$ [CJS20].

Node: SG0000001B · Lean: `Singularity.ResolutionInDim`

Lipman's proof alternates two operations: normalize, then blow up the finitely many singular points, and repeat. The difficult part is to show that the process stops. On the simplest singular surface one step suffices, in every characteristic, and the computation shows the one blowup form at work.

**Example 1.5.3 (the surface $z^2 = xy$ in characteristic $2$).** Let $k$ have characteristic $2$, $X = \operatorname{Spec} A$ with $A = k[x, y, z]/(z^2 + xy)$, and $J = (x, y, z)A$. The partial derivatives of $z^2 + xy$ are $y$, $x$ and $0$; they vanish together with $z^2 + xy$ only at the origin, so $X$ is smooth over $k$, hence regular, away from the origin. At the origin $X$ is not regular, since $z^2 + xy \in \mathfrak m^2$ and the embedding dimension is $3$. So $\operatorname{Sing} X = \{0\} = V(J)$. The ring $A$ is a domain, and $X$ is normal: it is a hypersurface, hence Cohen-Macaulay, and it is regular in codimension one, so Serre's criterion applies [Mat, Theorem 23.8]. So normalization does nothing here, and we blow up. We compute the three charts of $W = \operatorname{Bl}_J X$, using that $A$ is a domain, so each $A[J/g]$ is a subring of the fraction field.

- *The chart $A[J/x]$.* Put $y_1 = y/x$ and $z_1 = z/x$. Dividing $z^2 = xy$ by $x^2$ gives $z_1^2 = y_1$. So $y = x z_1^2$, $z = x z_1$, and $A[J/x] = k[x, z_1]$, a polynomial ring ($x$ and $z_1$ are algebraically independent, since $A$ has transcendence degree $2$). On this chart $J\mathcal O_W = (x)$, and the exceptional set is the line $V(x)$.
- *The chart $A[J/y]$.* By symmetry $A[J/y] = k[y, z_2]$ with $z_2 = z/y$, and $J\mathcal O_W = (y)$.
- *The chart $A[J/z]$.* Put $x_3 = x/z$ and $y_3 = y/z$. Dividing $z^2 = xy$ by $z^2$ gives $x_3 y_3 = 1$. So $A[J/z] = k[z, x_3, x_3^{-1}]$, which is regular, and $J\mathcal O_W = (z)$. This chart does meet the exceptional set: $V(z)$ is the curve $\{x_3 y_3 = 1\}$, a copy of $\mathbb G_m$, and $z$ is a member of the regular system of parameters $(z, x_3 - c)$ at each of its points.

So $W$ is regular, and $\pi^{-1}(V(J))$ is a curve $E$ that is regular in each chart and is cut out by one parameter. As a curve in the exceptional plane $\mathbb P^2_k$ of the blowup of $\mathbb A^3_k$, $E$ is the conic $Z^2 + XY = 0$. Its partial derivatives $Y, X, 0$ vanish together only where $X = Y = 0$, and then $Z = 0$, which is not a point of $\mathbb P^2$. So $E$ is a smooth conic, irreducible and regular, and $\pi^{-1}(V(J))$ is an snc divisor. Hence $J = (x, y, z)$ is a strong resolution of $X$ (Definition 1.2.5). The computation is the same in every characteristic; in characteristic $2$ the derivative in $z$ vanishes, but the blowup does not use it. This is running example E2 with $p = 2$ and $a = b = 1$.

**Theorem 1.5.4 (threefolds; Abhyankar, Cossart-Piltant).** Every reduced separated scheme of finite type and of dimension at most $3$ over a field of characteristic $p > 0$ has a resolution. Abhyankar proved this for $k$ algebraically closed and $p > 5$ [Abh66]; Cutkosky gave a shorter proof of that case [Cut09]. Cossart and Piltant proved it for every $p$ over fields $k$ with $[k : k^p] < \infty$ [CP08], [CP09], and then over every field, together with resolution of reduced quasi-excellent schemes of dimension $3$, including the arithmetic case [CP19].

Node: SG0000001D · Lean: `Singularity.ResolutionInDim`

The proofs of Abhyankar and of Cossart and Piltant go through local uniformization (Definition 1.5.8) and a patching argument of Zariski, and they use the low dimension at many places. No proof of resolution in dimension $4$ or more is known in characteristic $p$.

### Alterations

If one allows the resolving map to have finite degree, there is a theorem in every dimension.

**Theorem 1.5.5 (de Jong [dJ96, Theorem 4.1]).** Let $X$ be an integral separated scheme of finite type over a field $k$. Then there are a regular integral scheme $Y$ and a proper surjective morphism $Y \to X$ that is generically finite, that is, an *alteration*. One can take $Y$ to be an open subscheme of a regular projective variety $\bar Y$ whose complement is an snc divisor.

Node: SG0000001K · Lean: `Singularity.deJongAlteration`

**Theorem 1.5.6 (Gabber [ILO14]).** Let $X$ be an integral separated scheme of finite type over a field of characteristic $p$, and $\ell \ne p$ a prime. Then $X$ has an alteration $Y \to X$ with $Y$ regular whose generic degree $[K(Y) : K(X)]$ is prime to $\ell$.

Node: SG0000001M · Lean: `Singularity.exists_regular_alteration_coprime`

**Theorem 1.5.7 (Temkin [Tem17]).** Let $X$ be an integral separated scheme of finite type over a perfect field of characteristic $p$. Then $X$ has an alteration $Y \to X$ with $Y$ regular whose generic degree is a power of $p$.

Node: SG0000001N · Lean: `Singularity.exists_regular_p_alteration`

Temkin's theorem is proved in greater generality in [Tem17]; we state only the form we compare with. Gabber's and Temkin's theorems together say that [the obstruction to resolution in characteristic $p$, whatever it is, is concentrated in degree a power of $p$ and is invisible to $\ell$-adic cohomology for $\ell \ne p$]{.unproved latex-cmd="hbwarn"}. They do not give a resolution: an alteration of degree $p$ changes the function field, and no theorem descends regularity along it. For example the morphism $\mathbb A^n_k \to \mathbb A^n_k$ that raises each coordinate to its $p$th power is an alteration of degree $p^n$ that is not birational; alterations of this inseparable kind are allowed in Theorem 1.5.7, and an alteration of a singular $X$ by a regular $Y$ says nothing about a regular model of $K(X)$ itself.

### Local uniformization

Zariski's approach to resolution splits it into a local problem and a patching problem. The local problem asks for one valuation at a time to have a regular centre on some model.

**Definition 1.5.8 (local uniformization).** Let $K/k$ be a function field, that is, a finitely generated field extension, and $V$ a valuation ring of $K$ with $k \subseteq V$. Then $V$ *admits local uniformization* if for every finite subset $S \subseteq V$ there is a finitely generated $k$-subalgebra $A \subseteq V$ with fraction field $K$ and $S \subseteq A$ such that the local ring $A_{\mathfrak m_V \cap A}$ of $A$ at the centre of $V$ is regular.

Node: SG0V10010Q · Lean: none

Resolution implies local uniformization: given $S$, take any affine model $A_0 \subseteq V$ containing $S$, resolve $\operatorname{Spec} A_0$ by a proper birational $\pi \colon Y \to \operatorname{Spec} A_0$ with $Y$ integral and regular, lift the centre of $V$ to $Y$ by the valuative criterion of properness [Har, Theorem II.4.7], and take for $A$ the coordinate ring of an affine neighbourhood of the lifted centre. For example, the valuation of $k(x, y)$ given by the order of vanishing at the origin of $\mathbb A^2$ has centre $(x, y)$ on $A = k[x, y]$, where it is already regular; on the cusp model $k[t^2, t^3]$ of $k(t)$, the $t$-adic valuation has a singular centre, and $A = k[t]$ uniformizes it. Local uniformization is not resolution: it gives a regular model for one valuation and one finite set at a time, and the regular models for different valuations need not glue. Part III of this book treats the patching problem in a new way, and [solves it under Statement P]{.unproved latex-cmd="hbwarn"} (Section 11.2).

**Theorem 1.5.9 (known cases of local uniformization).** Let $K/k$ be a function field and $V$ a valuation ring of $K$ with $k \subseteq V$. Then:

1. if $\operatorname{char} k = 0$, $V$ admits local uniformization (Zariski [Zar40]);
2. if $V$ is an Abhyankar valuation ring, that is, if the rational rank of its value group plus the transcendence degree of its residue field over $k$ equals $\operatorname{trdeg}_k K$, then $V$ admits local uniformization, in every characteristic (Knaf-Kuhlmann [KK05] when $\kappa_V$ is separably generated over $k$, and Cutkosky [Cut20] in general);
3. there are a finite extension $L/K$ and a valuation ring $V_L$ of $L$ over $V$ such that $V_L$ admits local uniformization (Knaf-Kuhlmann [KK09]);
4. for every finite subset of $V$, local uniformization of that subset holds after replacing $K$ by a suitable finite purely inseparable extension and $V$ by its unique extension (Temkin [Tem13]).

Node: SG0V10010E · Lean: none

Lean: part 2 with $\kappa_V$ separably generated over $k$, the hypothesis of [KK05] and of Theorem 4.3.3, is proved in every characteristic, `Singularity.localUniformization_abhyankar_holds`; part 2 without that hypothesis, the form of [Cut20], is not in Lean, and neither are parts 1, 3 and 4. Earlier special cases of part 2: if the residue extension over the monomial subfield is separable of full degree, `Singularity.hasLocalUniformization_of_isAbhyankarValuation_of_finrank_residueField_eq`. For rank $1$ and $k$ algebraically closed, `Singularity.T6AbhyankarCell.hasLocalUniformization_abhyankar_algClosed` and `Singularity.localUniformizationCellAlgClosed_abhyankar_holds`.

**Remark 1.5.10 (reduction to rank one, and what is open).** Novacoski and Spivakovsky showed that, [to prove local uniformization in characteristic $p$, it is enough to treat valuations of rank one]{.unproved latex-cmd="hbwarn"}, and they studied the obstruction in terms of key polynomials and defect [NS14]. Local uniformization of all valuations of function fields of transcendence degree $n \ge 4$ in characteristic $p$ is open. Statement M of Section 1.6 is a statement of this kind for valuations of rank one, in a stronger, monomial form: it asks that finitely many given elements become monomials in a regular system of parameters at the centre, not only that the centre be regular.

**Remark 1.5.11 (counterexamples to local monomialization of morphisms).** Cutkosky has shown that [local monomialization of a morphism can fail in characteristic $p$]{.unproved latex-cmd="hbwarn"}. Given a finite extension of function fields $K \subseteq L$ and a valuation $v$ of $L$, one asks for regular local rings $R \subseteq S$ of $K$ and $L$, both dominated by $v$, such that the map $R \to S$ is monomial in suitable regular systems of parameters. [In characteristic zero this holds; in characteristic $p$ it can fail for extensions with defect]{.unproved latex-cmd="hbwarn"} [Cut15], and [a stronger form fails already in a tower of two independent Artin-Schreier defect extensions]{.unproved latex-cmd="hbwarn"} [Cut24]. These results concern maps between two function fields. Statement M concerns one function field: it asks that finitely many elements of $K$ become monomials at the centre of one regular local ring of $K$. Cutkosky's examples are not counterexamples to Statement M, and they show why the book does not try to monomialize morphisms.
