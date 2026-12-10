---
title: Temkin's inseparable local uniformization
nodes: [SG0000001G, SG0000001E]
sources: [Tem13, KK05, KK09, Cut20, NS14, Zar40]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Temkin's inseparable local uniformization

Local uniformization is resolution along one valuation (Definition 1.5.8). In characteristic zero Zariski proved it for every valuation of every function field [Zar40]. In characteristic $p$ it is open for function fields of transcendence degree at least $4$, and the strongest general results are of two kinds: local uniformization of every valuation after a purely inseparable extension of the function field, due to Temkin, and local uniformization of Abhyankar valuations without any extension, due to Knaf and Kuhlmann. This section states both, computes one valuation that is uniformized after a purely inseparable extension and then on the function field itself, and compares the two theorems with Statement M.

### Extensions of a valuation along a purely inseparable extension

A purely inseparable extension does not split a valuation, so the valuation upstairs is determined by the one downstairs. Let $K$ be a field of characteristic $p$, $L/K$ a finite purely inseparable extension and $q = p^e$ with $L^q \subseteq K$. If $V$ is a valuation ring of $K$, then
$$V_L = \{a \in L : a^q \in V\}$$
is the unique valuation ring of $L$ with $V_L \cap K = V$. Indeed, let $W$ be any valuation ring of $L$ with $W \cap K = V$. For $a \in L$ we have $a^q \in K$; if $a \in W$ then $a^q \in W \cap K = V$, and if $a^q \in V \subseteq W$ then $a$ is integral over $W$, hence $a \in W$ because a valuation ring is integrally closed. So $W = V_L$. Such a $W$ exists by Chevalley's extension theorem (Theorem 4.1.5), so $V_L$ is a valuation ring. Its value group lies between that of $V$ and the group of $q$-th roots of its elements, and its residue field is purely inseparable over that of $V$. We call $V_L$ the extension of $V$ to $L$.

### The two theorems

**Theorem 24.6.1 (Temkin [Tem13]).** Let $k$ be a field of characteristic $p$, $K/k$ a function field, $V$ a valuation ring of $K$ with $k \subseteq V$, and $S \subseteq V$ a finite set. There are a finite purely inseparable extension $L/K$ and a finitely generated $k$-subalgebra $B$ of $V_L$ with fraction field $L$ and $S \subseteq B$ such that the local ring of $B$ at the centre $\mathfrak m_{V_L} \cap B$ is regular.

Node: SG0000001G · Lean: `Singularity.localUniformization_inseparable`

This is part 4 of Theorem 1.5.9. The extension $L$ depends on $S$. So the theorem does not say that $V_L$ admits local uniformization for one fixed $L$: Definition 1.5.8 for $V_L$ would ask for a regular centre containing any given finite subset of $V_L$, and elements of $L$ outside $K$ are not covered by the theorem. Taking for $S$ a set of generators of an affine model $A \subseteq V$ of $K$, we have $A \subseteq B$, and $\operatorname{Spec}B \to \operatorname{Spec}A$ is dominant and generically finite of degree $[L : K]$, a power of $p$. In the language of Section 24.5, [every valuation acquires a regular centre on a purely inseparable alteration of any given model, chosen depending on the valuation and the model; in Temkin's words, every valuation can be uniformized by a purely inseparable alteration]{.unproved latex-cmd="hbwarn"}. In characteristic zero the only purely inseparable extension is $L = K$, and the statement is Zariski's theorem.

The second theorem needs no extension, but it applies only to a special class of valuations. Recall from Section 4.3 that Abhyankar's inequality $\operatorname{rr}(V) + \operatorname{trdeg}_k \kappa_V \le \operatorname{trdeg}_k K$ holds for every valuation ring $V$ of a function field $K/k$ with $k \subseteq V$, where $\operatorname{rr}(V)$ is the rational rank of the value group of $V$ and $\kappa_V$ is the residue field, and that $V$ is an Abhyankar valuation ring if equality holds (Definition 4.3.1).

**Theorem 24.6.2 (Knaf and Kuhlmann [KK05]).** Let $K/k$ be a function field over a field of any characteristic, and $V$ an Abhyankar valuation ring of $K$ with $k \subseteq V$ whose residue field $\kappa_V$ is separably generated over $k$. Then $V$ admits local uniformization.

Node: SG0000001E · Lean: `Singularity.localUniformization_abhyankar_holds`

Lean: proved in every characteristic, `Singularity.localUniformization_abhyankar_holds`, the statement `Singularity.localUniformization_abhyankar` with the hypothesis that $\kappa_V$ is separably generated over $k$.

This is Theorem 4.3.3. Knaf and Kuhlmann also obtain [a centre at which the model is smooth over $k$]{.unproved latex-cmd="hbwarn"}. Cutkosky removed the separability condition on the residue field [Cut20, Theorem 1.3], so [every Abhyankar valuation ring of a function field admits local uniformization]{.unproved latex-cmd="hbwarn"}; this is part 2 of Theorem 1.5.9. Chapter 13 proves a monomial form for Abhyankar valuations, with toric and étale charts and the algebraic maximality of the henselization of a monomial field (Theorem 13.4.3). Abhyankar valuations are easier because they have no defect: their value group is finitely generated and their residue field is finitely generated over $k$, and after a choice of elements with independent values and of a transcendence basis of the residue field, $K$ is a finite extension of a field on which the valuation is monomial. A valuation with defect has no such description, and Chapter 16 is about the defect that the method of this book meets in its one variable step.

For the remaining valuations two further results reduce the problem without solving it. Knaf and Kuhlmann proved that [every valuation of a function field admits local uniformization in a suitable finite extension of the function field]{.unproved latex-cmd="hbwarn"} [KK09]; this is part 3 of Theorem 1.5.9. [The extension can be chosen Galois after a finite purely inseparable extension of the ground field, or chosen so that the residue field extension is purely inseparable and every element of the new value group has a multiple by a power of $p$ in the old one.]{.unproved latex-cmd="hbwarn"} Novacoski and Spivakovsky showed that local uniformization of all valuations of function fields follows from local uniformization of the valuations of rank one [NS14] (Remark 1.5.10). This is Theorem 13.5.2(a), which Lean proves (`Singularity.Monomialization.hasLocalUniformization_of_rankOne`), and Corollary 17.5.2 uses it.

### A valuation uniformized upstairs and downstairs

The running example E2 gives a purely inseparable extension of degree $p$ in which every step can be computed. We use the notation of Worked examples 24.3.2 and 24.5.5.

**Worked example 24.6.3 (a valuation uniformized upstairs and downstairs).** Let $k$ be a field of characteristic $p$, $X = V(z^p - xy) \subseteq \mathbb A^3_k$ with function field $K = k(x, y, z)$, and identify $K$ with the subfield $k(u^p, v^p, uv)$ of $L = k(u, v)$ through $x = u^p$, $y = v^p$, $z = uv$, as in Worked example 24.5.5. Then $L = K(u)$ is purely inseparable of degree $p$ over $K$. Let $v_0$ be the monomial valuation of $L$ with weights $v_0(u) = 1$ and $v_0(v) = \sqrt2$:
$$v_0\Big(\sum c_{ab}u^av^b\Big) = \min\{a + b\sqrt2 : c_{ab} \ne 0\}$$
on polynomials, extended to $L$ by $v_0(f/g) = v_0(f) - v_0(g)$. This is E4 of Example 4.1.6 in the variables $u, v$. Since $1$ and $\sqrt2$ are linearly independent over $\mathbb Q$, distinct monomials have distinct values, and this is what makes $v_0$ a valuation.

*Step 1: upstairs.* The centre of $v_0$ on $\mathbb A^2_k = \operatorname{Spec}k[u, v]$ is the origin, since $v_0(u), v_0(v) > 0$. It is a regular point, $u$ and $v$ are a regular system of parameters there, and $v_0$ is monomial in them. So $v_0$ is uniformized on $L$ without any blowup.

*Step 2: downstairs.* On $K$ we have
$$v_0(x) = p, \qquad v_0(y) = p\sqrt2, \qquad v_0(z) = 1 + \sqrt2.$$
All three are positive, so the centre of $v_0|_K$ on $X$ is the origin, the singular point of $X$. The ring $A = k[x, y, z]/(z^p - xy)$ is spanned by the monomials $u^av^b$ with $a \equiv b \bmod p$ (Worked example 24.3.2, Step 1), and $v_0$ of an element of $A$ is the least value of its monomials. Hence the value group of $v_0|_K$ is $\{a + b\sqrt2 : a, b \in \mathbb Z,\ a \equiv b \bmod p\}$, of index $p$ in the value group $\mathbb Z + \mathbb Z\sqrt2$ of $v_0$. Both residue fields are $k$, since a quotient of two elements of the same value is a quotient of two monomials of the same value up to terms of higher value, and two distinct monomials never have the same value. So the extension $L/K$ has ramification index $p$ equal to its degree, residue degree $1$, and no defect.

*Step 3: the chart.* In the coordinates of Worked example 24.3.2 the weight vector of $v_0|_K$ is $(v_0(x), v_0(y)) = (p, p\sqrt2)$ in $N_{\mathbb R}$. The cone $\sigma_i = \langle\rho_i, \rho_{i+1}\rangle$ contains it in its interior exactly when it is positive on the dual basis $m_1, m_2$, that is, when the coordinates
$$s_i = \frac{z^{i+1}}y = u^{i+1}v^{i+1-p}, \qquad t_i = \frac y{z^i} = u^{-i}v^{p-i}$$
of the chart $U_i$ have positive values:
$$v_0(s_i) = (i + 1) - (p - i - 1)\sqrt2 > 0, \qquad v_0(t_i) = (p - i)\sqrt2 - i > 0.$$
Since $\sqrt2/(1 + \sqrt2) = 2 - \sqrt2$, the two conditions say $i < p(2 - \sqrt2) < i + 1$. The number $p(2 - \sqrt2)$ is irrational and lies strictly between $0$ and $p$, so exactly one $i \in \{0, \dots, p - 1\}$ satisfies them, namely
$$i = \lfloor p(2 - \sqrt2)\rfloor.$$
In the picture of Worked example 24.3.2, the ray of $(p, p\sqrt2)$ meets the segment through the $\rho_j = (p - j, j)$ at the point $p(\sqrt2 - 1, 2 - \sqrt2)$, whose second coordinate $p(2 - \sqrt2) \approx 0.586p$ lies strictly between $i$ and $i + 1$. For $p = 2$ we get $i = 1$, $s_1 = x$ and $t_1 = y/z$, with values $2$ and $\sqrt2 - 1$; Exercise 24.9.11 treats $p = 3$.

*Step 4: the valuation is uniformized on $K$.* The centre of $v_0|_K$ on the toric resolution $X_{\Sigma'}$ lies in $U_i = \operatorname{Spec}k[s_i, t_i]$, because $s_i$ and $t_i$ have nonnegative values, and it is the origin of $U_i$, because both values are positive. This point is regular. The values $v_0(s_i)$ and $v_0(t_i)$ are linearly independent over $\mathbb Q$, since the matrix $\begin{pmatrix} i + 1 & i + 1 - p \\ -i & p - i\end{pmatrix}$ of their exponents in $u, v$ has determinant $p \ne 0$. A polynomial in $s_i, t_i$ is a sum of distinct Laurent monomials in $u, v$, so its value is the least value of its terms: $v_0|_K$ is the monomial valuation in the regular system of parameters $s_i, t_i$ with weights $v_0(s_i), v_0(t_i)$, and $x = s_i^{p-i}t_i^{p-i-1}$, $y = s_i^it_i^{i+1}$, $z = s_it_i$ are monomials in them. So $v_0|_K$ is uniformized, and even monomialized, on the resolution of $X$ itself, at the point where the curves of $\rho_i$ and $\rho_{i+1}$ meet.

In this example the passage from $L$ to $K$ is a toric computation, because $v_0|_K$ is an Abhyankar valuation: its rational rank $2$ equals the transcendence degree of $K$, and Theorem 24.6.2 applies to it directly. The extension $L/K$ has no defect, by Step 2. For a valuation whose extension to a purely inseparable $L$ has defect, no general method is known to bring a regular centre on $L$ down to $K$.

### Comparison with Statement M

Statement M asks for more than local uniformization, and for less. It concerns valuations of rank one only, but it asks for a regular local ring at the centre on which finitely many given elements of $K^\times$ are monomials times units in a regular system of parameters, and it allows no extension of the function field. The monomial form is what Chapter 8 needs to read off property (R). Temkin's theorem gives a regular centre, not a monomial form, and only after an extension that depends on the given finite set. Theorem 17.5.1 obtains Statement M over perfect fields from Statements O, X and T, and its conclusion is about the function field itself.

The idea behind inseparable uniformization can be stated in a few lines, and we state it only as an idea. Let $k$ be perfect and $L/K$ purely inseparable with $L^q \subseteq K \subseteq L$. The map $a \mapsto a^q$ is an isomorphism of $L$ onto $L^q$ that fixes $k$ as a set, and it carries a regular affine model $B$ of $L$ to the regular affine model $B^q$ of $L^q$, with the centres of corresponding valuations. So a regular centre on $L$ gives one on the subfield $L^q$ of $K$, and $K$ is sandwiched between $L^q$ and $L$. What remains is to climb from $L^q$ to $K$, a tower of purely inseparable steps of degree $p$, and this is where the difficulty lies; the theorem above does not provide it, and Worked example 24.6.3 shows a case where the climb is a toric computation because there is no defect. The book does not use this idea.

[Local uniformization is thus known after a purely inseparable extension of the function field for every valuation, and without extension for Abhyankar valuations]{.unproved latex-cmd="hbwarn"}. Statement M, the monomialization of every rank one valuation of the function field itself, is stronger, and the book proves it only under Statements O, X and T (Theorem 17.5.1).
