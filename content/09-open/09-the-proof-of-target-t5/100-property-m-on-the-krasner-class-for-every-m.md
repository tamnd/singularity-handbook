---
title: "Property M on the Krasner class for every m"
nodes: []
sources: [Mat, EP, Stacks]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Property M on the Krasner class for every m

Section 9.96 proves M($F$) when $t_1$ has a rational Krasner tower over $U = K_0(t_2)$ (Theorem 9.96.14). Rationality enters its proof in one place only. A level $V_n = K_0(z_n)$ has the chart of Section 3.58, and this chart gives a state of $V_n$ with a system of parameters in $U$ and with monomial parameters in $K_0$. Remark 9.96.25 reduced CP2' to two routes. Route (A) asks for rational towers in a relative form. Route (B) drops rationality, and it was conditional on two inputs: a later state of $V_n$ with a system of parameters in $U$, and a strictification theorem for the chart parameters. This section proves route (B) with input from the handbook only. The second route of Chapter 4 gives the needed state of $V_n$ directly, and its monomial parameters are Laurent monomials in $x$, so they lie in $K_0 \subseteq F$ and no strictification is needed. Then we show that a tower of the needed kind exists on each field where $t_1$ is Krasner approximable over $L_{t_2}$. So M holds on the whole Krasner class $\mathcal K_i$ for every $m \ge 2$, and CP2', (N1-K) and (N2-K) hold.

We prove these things.

- A Krasner tower is a sequence of approximants $b_n \in F^h$ of $t_1$ with the conditions (R2), (R3) and (R4) of Definition 9.96.1, but with no rationality condition (Definition 9.100.1). The lemmas of Part A of Section 9.96 hold for it (Lemma 9.100.2).
- The proofs of Lemma 4.6.14 and Proposition 4.6.13 allow more choices than their statements name. We state these proof forms as lemmas (Lemmas 9.100.3 and 9.100.4).
- Lemma QF. Let $V$ be a finite separable immediate extension of $U$. For each finite $\Sigma_V \subseteq V^\times$, $V$ has a state in which $\Sigma_V$ is monomial and totally ordered, whose monomial parameters $u_1, \dots, u_m$ are Laurent monomials in $x$, and which has a system of parameters $(u_1, \dots, u_m, \eta)$ with $\eta \in U$ (Lemma 9.100.5). It needs only $\operatorname{dist}(t_2, K_0) < \infty$. It gives the later states of route (B) (Corollary 9.100.9).
- Theorem A. Assume Setting (H) and $\operatorname{dist}(t_2, K_0) < \infty$. If $t_1$ has a Krasner tower over $U$, then M($F$) holds (Theorem 9.100.10).
- Theorem B. If $\Omega$ is complete of rank one and $t_1$ is Krasner approximable over the closure $L$ of $U$, then $t_1$ has a Krasner tower over $U$ (Theorem 9.100.12). So a Krasner tower exists if and only if $t_1$ is Krasner approximable over $L$ (Proposition 9.100.14).
- M holds on each field of the data of Target T5 with $m \ge 2$ in which $t_1$ is Krasner approximable over $L_{t_2}$, or $t_2$ is Krasner approximable over $L_{t_1}$ (Corollary 9.100.15). So M holds on $\mathcal K_i$ and on its mirror class, and CP2', (N1-K) and (N2-K) hold for every $m \ge 2$ (Corollary 9.100.17).

The idea of Lemma QF is short. Section 9.96 takes a chart of $V_n$ and then needs to find a parameter in $U$. Here we build the chart around $t_2$. Chapter 4 gives an element $V_0 \in V$ such that $V$ lies between $E = K_0(V_0)$ and its henselization. We pass from $E$ to $V$ through $E_1 = E(t_2)$, and we take $t_2$ as the primitive element of the étale lift from $E$ to $E_1$. A rational approximation $a = P(V_0)/Q(V_0)$ of $t_2$ then enters the rational chart of $E$, and a scaling of $t_2 - P(c)/Q(c)$ has a nonconstant image in the residue ring of the chart. This image is the parameter $\eta$.

### Setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$. We keep Setting (H) of Section 9.96 and its notation. So $m \ge 2$, $K_0 = k(x_1, \dots, x_m)$ has the monomial valuation with values linearly independent over $\mathbb{Q}$, $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i)$ is dense in $\mathbb{R}$, $F = K_0(t_1, t_2)$ is immediate over $K_0$ with residue field $k$ and a valuation of rank one, $U = K_0(t_2)$, and $t_1$ is transcendental over $U$. The field $\Omega$ is algebraically closed, it contains $F^h$, and it has a valuation $\bar\nu$ that extends the valuation of $F^h$. We write $h(E)$ for the henselization of a subfield $E \subseteq \Omega$ inside $\Omega$, $N(U) = h(U)$, and $U^{ac}$ for the algebraic closure of $U$ in $\Omega$. We use the states of Definition 3.45.2 with the rules (U), (C) and (D), facts (a) and (b) of Section 3.45, the problems of the Setting of Section 9.86, the set $\operatorname{Ext}(F)$ and the statement SD, as in the Setting of Section 9.96. Each field between $K_0$ and $F^h$ has value group $\Gamma$ and residue field $k$.

The complete case. In Parts D and E we assume in addition that $\Omega$ is complete with respect to $\bar\nu$, and that $\bar\nu$ has rank one. For the data of T5-R we take $\Omega = \mathbb{M}$, the big field of Section 9.8, as in Part H of Section 9.96. Then $F^h \subseteq \hat F \subseteq \mathbb{M}$. Let $L$ be the closure of $U$ in $\Omega$. It is complete of rank one, so it is henselian by fact (b). It contains $U$, so $N(U) \subseteq L$ by Lemma 3.52.1, part 1. For a henselian field $K \subseteq \Omega$ we use $\kappa_K(a)$ and "Krasner approximable over $K$" as in the Setting of Section 9.58, with $\Omega$ in place of $\mathbb{M}$. So the approximants are separable algebraic over $K$. We use Fact B of Section 9.16 (continuity of roots), Krasner's lemma (Theorem 4.2.9) and Theorem 4.2.11, part 4.

Letters from Chapter 4. Part B uses Chapter 4, and some of its letters have another meaning here. We rename them. The field $F$ of Lemma 4.6.14 is $E'$ here, and the number $\eta$ of its proof is $\eta_f$. The Laurent monomial $b$ of Step 2 of the proof of Proposition 4.6.13 is $\ell$. The element $V$ of Proposition 4.6.2 is $V_*$. Chapter 4 writes $K = k(x)$, which is $K_0$ here, and $K^h = h(K_0)$.

### Part A. Krasner towers

A rational Krasner tower asks for two things that the proof of Theorem 9.96.14 needs for different reasons. Conditions (R2) to (R4) control the conjugates of $b_n$. Conditions (R0) and (R1) give the chart of Section 3.58. We keep the first group only.

**Definition 9.100.1 (Krasner tower).** Assume Setting (H). A *Krasner tower* (KT) for $t_1$ over $U$ is a sequence $(b_n)_{n \ge 1}$ of elements of $F^h$, each separable algebraic over $U$, such that the conditions (R2), (R3) and (R4) of Definition 9.96.1 hold for $V_n = U(b_n)$. Here $\kappa_n$ is the largest value $\bar\nu(b_n - \sigma(b_n))$ over the $U$-embeddings $\sigma \ne \mathrm{id}$ of $V_n$ into $\Omega$, and $\kappa_n = -\infty$ if $V_n = U$. Conditions (R0) and (R1) are not asked.

Status: a definition of this project from the cp2m3 research notes, checked by the referee report on them.

This statement is not in Lean.

The field $V_n$ is finite over $U$, because $b_n$ is algebraic over $U$, and $V_n \subseteq F^h$. An RKT $(z_n, b_n)$ gives a KT $(b_n)$: we have $b_n \in V_n \subseteq F^h$ by (R0) and (R1), and $b_n$ is separable over $U$ by Lemma 9.96.3, part 2.

**Lemma 9.100.2 (the lemmas of Part A of Section 9.96 without rationality).** Assume Setting (H). Let $b \in F^h$ be separable algebraic over $U$. Put $V = U(b)$, let $\Phi \in U[X]$ be the minimal polynomial of $b$ over $U$, of degree $N = [V : U]$, and put $G = V(t_1)$.

1. The conclusions of Lemma 9.96.3, parts 1 to 4, hold.
2. The valuation $\nu|_U$ has exactly one extension to $V$ if and only if $\Phi$ is irreducible over $h(U)$, as in Lemma 9.96.4.
3. If $\nu|_U$ has exactly one extension to $V$, and $\kappa$ is the largest value $\bar\nu(b - \sigma(b))$ over the $U$-embeddings $\sigma \ne \mathrm{id}$ of $V$ into $\Omega$, then the conclusions of Lemma 9.96.6, parts 1 to 3, hold.

In particular these conclusions hold for each index $n$ of a KT, with $b = b_n$.

Status: a result of this project from the cp2m3 research notes, checked by the referee report on them, which checked each use of (R0) and (R1) in Section 9.96.

This statement is not in Lean.

*Proof.* Lemmas 9.96.3, 9.96.4 and 9.96.6 assume (R0) and (R1). We check that their proofs use (R0) and (R1) only through three facts: $V = U(b) = U[b]$, $V \subseteq F^h$, and $\Phi$ is the minimal polynomial of $b$ over $U$, of degree $N = [V : U]$. All three hold here, because $b \in F^h$ is algebraic over $U$.

Lemma 9.96.3. Part 1 uses that $U$ is algebraically closed in $F = U(t_1)$ and that $\Phi$ is irreducible over $U$. Part 2 uses $b \in F^h$ and fact (a). Part 3 uses $V \subseteq F^h$ and $t_1 \in F$. Part 4 uses $V = U(b)$, $G = F(b)$ and part 1.

Lemma 9.96.4. The first half uses the embeddings $\sigma_\beta$ of Lemma 9.96.3, part 4, the uniqueness of the extension, fact (a), Lemma 3.52.1, part 1, and Lemma 9.96.3, part 2. The second half uses the irreducibility of $\Phi$ over $h(U)$, [EP, Theorem 3.2.15], fact (b) and $V = U[b]$.

Lemma 9.96.6. Part 1 uses the uniqueness of the extension. Part 2 uses Lemma 9.96.4 and fact (b). Part 3 uses $\Phi' \in U[X]$ and part 1.

None of these steps uses the element $z_n$ or the rationality of $V$. $\square$

### Part B. The chart with a parameter in $U$

Lemma QF needs the étale lift of Lemma 4.6.14 with a primitive element that we choose, and the rational chart of Proposition 4.6.13 with more polynomials and more elements than the statement names. The proofs in Chapter 4 allow both. We state these proof forms as lemmas.

**Lemma 9.100.3 (the étale lift with a chosen primitive element).** Let $(E, \nu)$ be a valued function field over $k$ whose valuation has real values and is not trivial. Let $E'$ be a finite extension of $E$ with $E \subseteq E' \subseteq E^h$ in the sense of Section 3.50, and let $\Sigma = \{s_1, \dots, s_q\} \subseteq E'^\times$. Let $\alpha$ be any primitive element of $E'$ over $E$, with minimal polynomial $f \in E[X]$ of degree $n$. Put $\eta_f = \nu(f'(\alpha))$, write $s_i = Q_i(\alpha)$ with $Q_i \in E[X]$, and let $\mu$ be a real number as in Step 2 of the proof of Lemma 4.6.14 for $f$ and the $Q_i$. Let $d \in E^\times$ and $a \in E$ satisfy these bounds.

- (D) $\nu(d) > 0$, $\nu(d) > \eta_f - \mu$, and $\nu(d) > \nu(s_i) - \mu$ for each $i$.
- (A) $\nu(\alpha - a) \ge 0$, $\nu(\alpha - a) > \nu(d)$, $\nu(\alpha - a) > \nu(d) + \eta_f - \mu$, and $\nu(\alpha - a) > \nu(s_i) - \mu$ for each $i$.

Put $Z = (\alpha - a)/d$, $H(T) = f(a + dT)/(d\,f'(a)) = \sum_jh_jT^j$ and $Q_i(a + dT)/Q_i(a) = 1 + \sum_{j \ge 1}g_{i,j}T^j$. Let $\Sigma_E$ be the set of the element $1$, the $Q_i(a)$, the nonzero $h_j$ with $j \ne 1$, and the nonzero $g_{i,j}$.

1. $f'(a) \ne 0$ and $Q_i(a) \ne 0$, and $\Sigma_E$, $Z$ and $H$ have the property of Lemma 4.6.14. That is, $E' = E(Z)$, $\nu(Z) > 0$, $H(Z) = 0$, $h_1 = 1$, $\nu(h_j) > 0$ for each $j \ne 1$ with $h_j \ne 0$, and for each state $(S, D)$ of $E$ in which each element of $\Sigma_E$ is a monomial and $\Sigma_E$ is totally ordered by divisibility, $H \in S[T]$, and $T \mapsto Z$ gives an isomorphism of $S[T]_{(\mathfrak{m}_S, T)}/(H)$ onto a ring $R \subseteq E'$ with parts 1 to 4 of Lemma 4.6.14.
2. Let $E_0 \subseteq E$ be a subfield whose value group is not $0$, and let $D_0$ be a real number. Then there is $d \in E_0^\times$ with (D) and $\nu(d) > D_0$.
3. For each $d \in E^\times$ there is $a \in E$ with (A).

Status: a result of this project from the cp2m3 research notes, checked by the referee report on them. The report asks that this proof form be stated as a lemma.

This statement is not in Lean.

*Proof.* 1. We read the proof of Lemma 4.6.14. Step 1 says "let $\alpha$ be a primitive element", and no later step depends on which primitive element it is. Step 2 defines $\mu$ from $f$, the $Q_i$ and $\alpha$ only. Step 3 asks of $d$ only the three bounds (D), and of $a$ only the four bounds (A). From these bounds and the estimates of Step 2 it derives $\nu(f'(a)) = \eta_f$, $\nu(f(a)) > \nu(d) + \eta_f$ and $\nu(Q_i(a)) = \nu(s_i)$. In particular $f'(a) \ne 0$ and $Q_i(a) \ne 0$. Steps 4 to 7 use only these three consequences and the estimates of Step 2. So Steps 4 to 7 prove part 1 for our $\alpha$, $d$ and $a$. Here $Q_i(a)$ is the element $e_i$ of Step 4.

2. The value group of $E_0$ is a nonzero subgroup of $\mathbb{R}$, so it has no upper bound. Take $d \in E_0^\times$ with $\nu(d)$ above $0$, $\eta_f - \mu$, each $\nu(s_i) - \mu$ and $D_0$.

3. The valuation has rank one, so $E$ is dense in $E^h$, as in Step 1 of the proof of Lemma 4.6.14. Since $\alpha \in E' \subseteq E^h$, there is $a \in E$ with $\nu(\alpha - a)$ above the four bounds. $\square$

**Lemma 9.100.4 (the rational chart with more polynomials and more elements).** Use the setting of Section 4.5: $B = k(z)^h$ is a henselian monomial base, $W$ is a coordinate of a field $L \subseteq \Omega$ over $B$, and $E = k(z, W)$. Let $\Sigma \subseteq E^\times$ be finite, and let $\mathcal P_+ \subseteq k(z)[X]$ be a finite set of nonconstant polynomials. Then there are $c \in k(z)$, a Laurent monomial $\ell$ in $z$, $c_0 \in k^\times$ and $w \in E$ with $\nu(w) > 0$ and $W = c + \ell(c_0 + w)$, with these properties.

1. For each $P \in \mathcal P_+$ we have $P(c) \ne 0$, $\nu(P(c)) = \nu(P(W))$, and $P(W) = P(c)\,\varepsilon_P$ with
$$\varepsilon_P = 1 + \sum_{j \ge 1}c_{P,j}(c_0 + w)^j, \qquad c_{P,j} = \frac{P^{[j]}(c)\,\ell^j}{P(c)} \in k(z),$$
and $\nu(c_{P,j}) > 0$ when $c_{P,j} \ne 0$.
2. Let $\Sigma_+ \subseteq k(z)^\times$ be a finite set, which may depend on $c$, $\ell$, $c_0$ and $w$. Then there are Laurent monomials $u_1, \dots, u_m$ in $z$ as in Lemma 4.6.10, parts 1 and 2, with the following properties, where $R_0 = k[u]_{(u)}$ and $S = k[u, w]_{(u, w)}$.
   - (a) The conclusions of Proposition 4.6.13, part 2, hold for $\Sigma$ with these $u$, $w$ and $S$.
   - (b) $c_{P,j} \in (u)R_0$ for each $P \in \mathcal P_+$ and each $j$. So $\varepsilon_P \in 1 + (u)S$.
   - (c) Each element of $\Sigma_+$ is $v\,u^a$ with $v \in R_0^\times$ and $a \in \mathbb{Z}^m$, and $\Sigma_+ \cup \{1\}$ is totally ordered by divisibility in $R_0$.
   - (d) Each element of $\Sigma_+$ of value at least $0$ lies in $R_0$, and each element of $\Sigma_+$ of positive value lies in $(u)R_0$.

Status: a result of this project from the cp2m3 research notes, checked by the referee report on them. The report asks that this proof form be stated as a lemma, and that the elements $c_{P,j}$ of the extra polynomials go into the set $\Sigma_0$.

This statement is not in Lean.

*Proof.* We run the proof of Proposition 4.6.13, part 2, with two changes. In Step 1 we replace the set $\mathcal P$ by $\mathcal P \cup \mathcal P_+$. In Step 4 we replace the set $\Sigma_0$ by
$$\Sigma_0 = \{1\} \cup \{c_{P,j} \ne 0 : P \in \mathcal P \cup \mathcal P_+\} \cup \{r_s : s \in \Sigma\} \cup \Sigma_+.$$
Lemma 4.6.12 holds for each finite set of nonconstant polynomials in $k(z)[X]$. So Step 1 gives $c$ with the properties 1 and 2 of that lemma for each $P \in \mathcal P \cup \mathcal P_+$. Step 2 is unchanged, and it gives $\ell$, $c_0$ and $w$. Step 3 defines $c_{P,j}$ and $\varepsilon_P$ for each $P \in \mathcal P \cup \mathcal P_+$, and it shows $P(c) \ne 0$ and $\nu(c_{P,j}) > 0$ for $c_{P,j} \ne 0$. With Lemma 4.6.12, part 1, this is part 1.

The set $\Sigma_0$ is formed in Step 4, after $c$, $\ell$, $c_0$ and $w$ are fixed, so $\Sigma_+$ may depend on them. Lemma 4.6.10 holds for each finite subset of $k(z)^\times$. Steps 4 and 5 use only that $1$, the nonzero $c_{P,j}$ with $P \in \mathcal P$ and the $r_s$ lie in $\Sigma_0$. So they give (a). The argument of Step 4 for the $c_{P,j}$ with $P \in \mathcal P$ works for each $P \in \mathcal P_+$ too: $c_{P,j}$ has positive value and is comparable with $1$, so $c_{P,j} \in R_0$ by Lemma 4.6.10, part 3, and $c_{P,j} \in \mathfrak{m}_{R_0} = (u)R_0$, because $R_0$ is dominated by $\nu$. So $\varepsilon_P - 1 \in (u)R_0[w] \subseteq (u)S$. This is (b). Part (c) is Lemma 4.6.10, part 3, for $\Sigma_0 \supseteq \Sigma_+ \cup \{1\}$. For (d), let $s \in \Sigma_+$ with $\nu(s) \ge 0 = \nu(1)$. Then $s = s/1 \in R_0$ by Lemma 4.6.10, part 3. If $\nu(s) > 0$, then $s \in \mathfrak{m}_{R_0} = (u)R_0$, since $R_0$ is dominated by $\nu$. $\square$

Now we state Lemma QF. Its hypotheses are data on $U$ and $V$ only. It does not use $t_1$, and it does not use Setting (H) beyond these data.

**Lemma 9.100.5 (QF: a chart with a system of parameters in $U$).** Let $m \ge 2$, and let $K_0 = k(x_1, \dots, x_m)$ have the monomial valuation with values $\nu(x_1), \dots, \nu(x_m)$ that are real and linearly independent over $\mathbb{Q}$. Let $t_2$ be transcendental over $K_0$, and let $U = K_0(t_2)$ have a valuation that extends the valuation of $K_0$, such that $U/K_0$ is immediate and $\operatorname{dist}(t_2, K_0) < \infty$. Let $V$ be a finite separable extension of $U$ with an extension of $\nu$ such that $V/U$ is immediate, and let $\Sigma_V \subseteq V^\times$ be finite. Then there are Laurent monomials $u_1, \dots, u_m$ in $x$, an element $w \in V$, a ring $R_V \subseteq V$ and an element $\eta \in U$ with these properties.

1. $R_V$ is a regular local ring of dimension $m + 1$, essentially of finite type over $k$, with fraction field $V$ and residue field $k$, dominated by $\nu$. It has the regular system of parameters $(u_1, \dots, u_m, w)$.
2. $(R_V, \{u_1, \dots, u_m\})$ is a state of $V$. Each element of $\Sigma_V$ is a monomial of this state, and $\Sigma_V$ is totally ordered by divisibility in $R_V$.
3. $\eta \in \mathfrak{m}_{R_V}$. The ring $\bar R = R_V/(u_1, \dots, u_m)R_V$ is a discrete valuation ring with uniformizer the image $\bar w$ of $w$, and $R_V/(u_1, \dots, u_m, \eta)R_V \cong \bar R/(\bar w^e)$ for some $e \ge 1$. So $(u_1, \dots, u_m, \eta)$ is a system of parameters of $R_V$, and all its members lie in $U \cap R_V$. Also $\eta = \varrho t_2 + \varrho'$ with $\varrho \in K_0^\times$ and $\varrho' \in K_0$, so $K_0(\eta) = U$.

Status: a result of this project from the cp2m3 research notes, checked by the referee report on them. The hypothesis on the data on $U$ alone is the weaker form that the report proposes. The element $V_0$ of the proof comes from Theorem 4.6.15, part 1, so the lemma has the reading status of the second route of Chapter 4: line by line checks inside the project, and no outside reading (Remark 4.6.17).

This statement is not in Lean.

Under Setting (H), every field $V$ with $U \subseteq V \subseteq F^h$ and $[V : U] < \infty$ satisfies the hypotheses, if $\operatorname{dist}(t_2, K_0) < \infty$. Indeed $V/U$ is separable, because $F^h/F$ is separable (fact (a)), and $V/U$ is immediate, because $F^h/K_0$ is immediate. The field $V$ need not lie in $h(U)$, and it need not be rational over a subfield of $U$.

*Proof.* Step 1 (the coordinate $V_0$). We check the hypotheses of Theorem 4.1.2 for $x$, $t = t_2$ and the field $V$. We have $m \ge 2$, and the values $\nu(x_i)$ are real and linearly independent over $\mathbb{Q}$. By the text after Theorem 4.1.2, $t_2$ is transcendental over $K^h$ and $K^h(t_2)/K^h$ is immediate, because $t_2$ is transcendental over $K_0$ and $U/K_0$ is immediate. By Lemma 4.5.1, $\operatorname{dist}(t_2, K^h) = \operatorname{dist}(t_2, K_0) < \infty$. The field $V$ is a finite separable extension of $k(x, t_2) = U$, and it is immediate over $U$. So the hypotheses hold. As in the Setting of Section 4.5, the field $\Omega$ of Chapter 4 is an algebraic closure of a henselization $V^h$ of $V$.

We need an element $V_0 \in V$ with three properties: (i) $V_0$ is transcendental over $K_0$; (ii) $V_0$ is a coordinate of $V^h$ over $K^h$; (iii) $h_{V^h}(K_0(V_0)) = V^h$. Theorem 4.6.15, part 1, for the field $V$ gives such an element. The rest of the proof uses only (i), (ii) and (iii). Put $E = K_0(V_0)$. By (iii), $E \subseteq V \subseteq E^h$ in the sense of Section 3.50. The fields $E$ and $V$ have transcendence degree $m + 1$ over $k$, and $V$ is finitely generated over $k$. So $V/E$ is finite, and it is separable, because $E^h/E$ is separable (fact (a)). By (ii) and Proposition 4.6.13, part 1, $E$ is in the Setting of Section 3.50.

Put $E_1 = E(t_2)$. Then $E \subseteq E_1 \subseteq V$, and $E_1$ is a valued function field over $k$. Inside $V^h$, the henselization $h(E_1)$ is henselian and contains $E$, so it contains $h(E) = V^h$ (Lemma 3.52.1, part 1). So $h(E_1) = V^h$. We take $E^h = E_1^h = V^h$. Then $E \subseteq E_1 \subseteq E^h$ and $E_1 \subseteq V \subseteq E_1^h$.

Step 2 (the upper lift). Lemma 4.6.14 for $E_1 \subseteq V \subseteq E_1^h$ and the set $\Sigma_V$ gives a finite set $\Sigma_{E_1} \subseteq E_1^\times$, an element $Z_V$ and a polynomial $H_V$ with the property of that lemma.

Step 3 (the lower lift, with the primitive element $t_2$). We apply Lemma 9.100.3 to $E \subseteq E_1 \subseteq E^h$ and the set $\Sigma_{E_1}$, with the primitive element $\alpha = t_2$. This is allowed, because $E_1 = E(t_2)$. Let $f$, $\eta_f$, the $Q_i$ and $\mu$ be as in that lemma. By its part 2 with $E_0 = K_0$, choose $d \in K_0^\times$ with (D) and with $\nu(d) > \operatorname{dist}(t_2, K_0)$. This is possible, because $\operatorname{dist}(t_2, K_0)$ is a real number. By its part 3, choose $a \in E$ with the four bounds (A) on $\nu(t_2 - a)$:
$$\nu(t_2 - a) \ge 0, \quad \nu(t_2 - a) > \nu(d), \quad \nu(t_2 - a) > \nu(d) + \eta_f - \mu, \quad \nu(t_2 - a) > \nu(s_i) - \mu \text{ for each } i.$$
Lemma 9.100.3, part 1, gives $Z_1 = (t_2 - a)/d$, a polynomial $H_1$ and a finite set $\Sigma_E \subseteq E^\times$ with the property of Lemma 4.6.14. We note two facts.

- (3a) $t_2 = a + dZ_1$, and $\nu(Z_1) > 0$.
- (3b) $\nu(t_2 - a) > \nu(d) > \operatorname{dist}(t_2, K_0)$.

Since $E = K_0(V_0)$ with $V_0$ transcendental over $K_0$, we can write $a = P(V_0)/Q(V_0)$ with $P, Q \in K_0[X]$ and $Q \ne 0$. By (3b), $a \notin K_0$. So $P/Q$ is not constant, and $P$ and $Q$ are not both constant.

Step 4 (the chart of $E$). We apply Lemma 9.100.4 with $B = K^h$, $z = x$, $L = V^h$, $W = V_0$ and $\Sigma = \Sigma_E$. This is allowed by (ii). Let $\mathcal P_+$ be the set of those of $P$ and $Q$ that are not constant. The lemma gives $c \in K_0$, the Laurent monomial $\ell$, $c_0 \in k^\times$ and $w \in E$ with $\nu(w) > 0$ and $V_0 = c + \ell(c_0 + w)$. Before we apply its part 2, we define the extra elements.

- $Q(c) \ne 0$ and $\nu(Q(c)) = \nu(Q(V_0))$. If $Q$ is not constant, this is part 1 of Lemma 9.100.4. If $Q$ is constant, it is clear.
- Put $\alpha_0 = P(c)/Q(c) \in K_0$ and $J(X) = P(X)Q(c) - P(c)Q(X) \in K_0[X]$. Then $J(c) = 0$, and $J \ne 0$, because otherwise $P/Q$ is the constant $\alpha_0$. So $J(c + Y) = \sum_{j \ge 1}J^{[j]}(c)Y^j$ is a nonzero polynomial.
- Choose $j_0 \ge 1$ with $J^{[j_0]}(c) \ne 0$ such that $\nu(J^{[j_0]}(c)\ell^{j_0})$ is the least of the values $\nu(J^{[j]}(c)\ell^j)$ with $J^{[j]}(c) \ne 0$. Put $\varpi_0 = J^{[j_0]}(c)\ell^{j_0} \in K_0^\times$ and $\zeta_j = J^{[j]}(c)\ell^j/\varpi_0 \in K_0$ for $j \ge 1$. Then $\zeta_{j_0} = 1$, and $\nu(\zeta_j) \ge 0$ for each $\zeta_j \ne 0$.
- Put $\theta = d\,Q(c)^2/\varpi_0 \in K_0^\times$.

Claim: $\nu(\theta) > 0$. The Taylor formula and $V_0 - c = \ell(c_0 + w)$ give
$$J(V_0) = \sum_{j \ge 1}J^{[j]}(c)\ell^j(c_0 + w)^j = \varpi_0\sum_{j \ge 1}\zeta_j(c_0 + w)^j.$$
Each term $\zeta_j(c_0 + w)^j$ has value at least $0$, since $\nu(c_0 + w) = 0$. So $\nu(J(V_0)) \ge \nu(\varpi_0)$. Next,
$$a - \alpha_0 = \frac{P(V_0)}{Q(V_0)} - \frac{P(c)}{Q(c)} = \frac{J(V_0)}{Q(V_0)Q(c)},$$
so $\nu(J(V_0)) = \nu(a - \alpha_0) + 2\nu(Q(c))$. Since $\alpha_0 \in K_0$, we have $\nu(t_2 - \alpha_0) \le \operatorname{dist}(t_2, K_0) < \nu(t_2 - a)$, by (3b). So $\nu(a - \alpha_0) = \nu((t_2 - \alpha_0) - (t_2 - a)) = \nu(t_2 - \alpha_0)$. Hence
$$\nu(\theta) = \nu(d) + 2\nu(Q(c)) - \nu(\varpi_0) \ge \nu(d) + 2\nu(Q(c)) - \nu(J(V_0)) = \nu(d) - \nu(t_2 - \alpha_0) \ge \nu(d) - \operatorname{dist}(t_2, K_0) > 0.$$

Now apply Lemma 9.100.4, part 2, with $\Sigma_+ = \{\zeta_j : \zeta_j \ne 0\} \cup \{\theta\}$. These elements depend only on $c$, $\ell$, $P$, $Q$ and $d$, so this is allowed. It gives $u_1, \dots, u_m$, $R_0 = k[u]_{(u)}$ and the good ring $S = k[u, w]_{(u, w)}$ of $E$. Each element of $\Sigma_E$ is a monomial of the state $(S, \{u_1, \dots, u_m\})$, and $\Sigma_E$ is totally ordered by divisibility in $S$. If $Q$ is not constant, then $Q(V_0) = Q(c)\varepsilon_Q$ with $\varepsilon_Q \in 1 + (u)S$. If $Q$ is constant, put $\varepsilon_Q = 1$. By part (d), $\theta \in (u)R_0$, each $\zeta_j \ne 0$ lies in $R_0$, and $\zeta_j \in (u)R_0$ when $\nu(\zeta_j) > 0$. When $\nu(\zeta_j) = 0$, $\zeta_j$ is a unit of $R_0$. Let $\bar\zeta_j \in k$ be the residue of $\zeta_j$, with $\bar\zeta_j = 0$ if $\zeta_j = 0$. Then $\zeta_j - \bar\zeta_j \in (u)R_0$, and $\bar\zeta_{j_0} = 1$.

Step 5 (the lower ring). Lemma 9.100.3, part 1, for the state $(S, \{u_1, \dots, u_m\})$ gives a ring $R_1 \subseteq E_1$ with $S \subseteq R_1$. It is regular local, essentially of finite type over $k$, with fraction field $E_1$, dominated by $\nu$, and $\mathfrak{m}_{R_1} = (u_1, \dots, u_m, w)R_1$. The pair $(R_1, \{u_1, \dots, u_m\})$ is a state of $E_1$, each element of $\Sigma_{E_1}$ is a monomial of it, and $\Sigma_{E_1}$ is totally ordered by divisibility in $R_1$. The element $Z_1$ is the image of $T$, so $Z_1 \in R_1$. Since $\nu(Z_1) > 0$ and $R_1$ is dominated by $\nu$, we have $Z_1 \in \mathfrak{m}_{R_1}$.

Step 6 (the upper ring). Lemma 4.6.14, parts 1 to 3, for $E_1 \subseteq V$, the data of Step 2 and the state $(R_1, \{u_1, \dots, u_m\})$ gives a ring $R_V \subseteq V$ with $R_1 \subseteq R_V$. It is regular local, essentially of finite type over $k$, with fraction field $V$, dominated by $\nu$, and $\mathfrak{m}_{R_V} = (u_1, \dots, u_m, w)R_V$. By part 2 of that lemma, applied twice, $(u_1, \dots, u_m, w)$ is a regular system of parameters of $R_V$. So $\dim R_V = m + 1$. The residue field of $R_V$ lies between $k$ and the residue field $k$ of $V$, so it is $k$. The pair $(R_V, \{u_1, \dots, u_m\})$ is a state of $V$, each element of $\Sigma_V$ is a monomial of it, and $\Sigma_V$ is totally ordered by divisibility in $R_V$. This proves parts 1 and 2.

Step 7 (the parameter $\eta$). Put $\eta_0 = (t_2 - \alpha_0)Q(c)^2/\varpi_0$. It lies in $U$, because $\alpha_0, Q(c), \varpi_0 \in K_0$. By (3a), $t_2 - \alpha_0 = (a - \alpha_0) + dZ_1$. By Step 4, $a - \alpha_0 = \varpi_0\sum_j\zeta_j(c_0 + w)^j/(Q(c)^2\varepsilon_Q)$. So
$$\eta_0 = \varepsilon_Q^{-1}\sum_{j \ge 1}\zeta_j(c_0 + w)^j + \theta Z_1.$$
All terms lie in $R_V$: $\zeta_j, \theta \in R_0 \subseteq R_V$, $w \in R_V$, $\varepsilon_Q \in 1 + (u)S \subseteq R_V^\times$ and $Z_1 \in R_1 \subseteq R_V$. So $\eta_0 \in U \cap R_V$.

Let $\psi(Y) = \sum_{j \ge 1}\bar\zeta_jY^j \in k[Y]$. It is not constant, because $\bar\zeta_{j_0} = 1$ with $j_0 \ge 1$, and $\psi(0) = 0$. Put $\eta = \eta_0 - \psi(c_0)$. Then $\eta \in U$, since $\psi(c_0) \in k$. Let $\rho(Y) = \psi(c_0 + Y) - \psi(c_0) \in k[Y]$. It is not zero, it has degree $\deg\psi \ge 1$, and $\rho(0) = 0$. Let $e$ be the order of $\rho$ at $0$. Then $1 \le e \le \deg\psi \le \deg J$, and $\rho(Y) = Y^e\rho_1(Y)$ with $\rho_1(0) \ne 0$.

Modulo $(u)R_V$ we have $\zeta_j \equiv \bar\zeta_j$, $\varepsilon_Q \equiv 1$ and $\theta \equiv 0$, because $\zeta_j - \bar\zeta_j$, $\varepsilon_Q - 1$ and $\theta$ lie in $(u)R_0$ or in $(u)S$. So
$$\eta \equiv \psi(c_0 + w) - \psi(c_0) = \rho(w) = w^e\rho_1(w) \pmod{(u)R_V}.$$
Here $\rho_1(w) \in S \setminus (u, w)S$, so $\rho_1(w)$ is a unit of $S$, and so of $R_V$. Since $(u_1, \dots, u_m, w)$ is a regular system of parameters of $R_V$, the ring $\bar R = R_V/(u)R_V$ is a regular local ring of dimension $1$ [Mat, Theorem 14.2], that is, a discrete valuation ring, and its maximal ideal is generated by $\bar w$. The image of $\eta$ in $\bar R$ is $\bar w^e$ times a unit. So $\eta \in \mathfrak{m}_{R_V}$, and
$$R_V/(u_1, \dots, u_m, \eta)R_V \cong \bar R/(\bar w^e).$$
This ring is Artinian. So the $m + 1 = \dim R_V$ elements $u_1, \dots, u_m, \eta$ generate an $\mathfrak{m}_{R_V}$-primary ideal. They lie in $U \cap R_V$, because $u_i \in K_0$. Finally $\eta = \varrho t_2 + \varrho'$ with $\varrho = Q(c)^2/\varpi_0 \in K_0^\times$ and $\varrho' = -\alpha_0\varrho - \psi(c_0) \in K_0$. This proves part 3. $\square$

**Remark 9.100.6 (the order of the choices).** In the proof of Lemma 9.100.5 each choice depends only on earlier ones. The element $V_0$ and the fields $E$ and $E_1$ depend only on $V$ (Step 1). The set $\Sigma_{E_1}$ depends on $E_1$, $V$ and $\Sigma_V$ (Step 2). Then come the number $\mu$, the element $d$, the element $a$ and the set $\Sigma_E$ (Step 3). Then $c$, $\ell$, $c_0$, $w$ and the $c_{P,j}$, then $\alpha_0$, $J$, $\varpi_0$, the $\zeta_j$ and $\theta$, and then the $u_i$, $R_0$ and $S$ (Step 4). Then $R_1$ and $R_V$ (Steps 5 and 6), and last $\eta$ (Step 7). The element $\theta$ needs $d$, and $d$ is chosen before $c$. The bound $\nu(\theta) > 0$ needs only (3b) and the choice of $\varpi_0$ as a term of least value, so it holds for each $c$ that Lemma 9.100.4 gives.

Status: a remark of this project from the cp2m3 research notes, checked by the referee report on them.

This statement is not in Lean.

**Remark 9.100.7 (why the parameter exists).** This remark is a heuristic, and no proof uses it. The prime $(u_1, \dots, u_m)R_V$ is the center on $R_V$ of the monomial valuation in $u$ with the weights $\nu(u_i)$. Its residue field is the fraction field $k(\bar w)$ of $\bar R$, of transcendence degree $1$ over $k$. This is the largest value that the fundamental inequality allows for a valuation of $V$ of rational rank $m$. The proof shows that a scaling of $t_2 - \alpha_0$ has a nonconstant image in $k(\bar w)$. This makes the fibre over $(u)$ finite. An approach that starts from an arbitrary chart of $V$ must find a parameter in $U$ after the chart is fixed. Lemma 9.100.5 instead builds the chart around $t_2$: $t_2$ is the primitive element of the lower étale lift, and its rational approximation $a = P(V_0)/Q(V_0)$ enters the rational chart of $E$.

Status: a heuristic remark of this project from the cp2m3 research notes.

This statement is not in Lean.

**Example 9.100.8 (the case $V = U$).** Let $V = U$, and take $V_0 = t_2$. It has the properties (i), (ii) and (iii) of Step 1: $t_2$ is transcendental over $K_0$, and it is a coordinate of $U^h$ over $K^h$, because $U^h = K^h(t_2)^h$, $U^h/K^h$ is immediate and $\operatorname{dist}(t_2, K^h) < \infty$. Then $E = E_1 = U$, the field degree in Step 3 is $n = 1$, and we may take $a = t_2$, so $Z_1 = 0$ and $H_1 = T$. Then $P = X$, $Q = 1$, $J = X - c$, $j_0 = 1$, $\varpi_0 = \ell$ and $\theta = d/\ell$. Here $\nu(\ell) = \nu(t_2 - c) \le \operatorname{dist}(t_2, K_0) < \nu(d)$, so $\nu(\theta) > 0$, as the claim of Step 4 says. Next $\eta_0 = (t_2 - c)/\ell = c_0 + w$, $\psi(Y) = Y$, $\eta = w$ and $e = 1$. Step 6 is the identity, and $R_V = S = k[u, w]_{(u, w)}$. So $(u_1, \dots, u_m, \eta)$ is the regular system of parameters of the rational chart of $U$.

Status: an example written for this section. The same test case is in the referee report on the cp2m3 research notes.

This statement is not in Lean.

**Corollary 9.100.9 (later states with a system of parameters in $U$).** Assume Setting (H) and $\operatorname{dist}(t_2, K_0) < \infty$. Let $V \subseteq F^h$ be a finite extension of $U$. Let $(A_V, D_A)$ be a state of $V$, and let $\Sigma_V \subseteq V^\times$ be finite. Then there is a state $(R_V, D_V)$ of $V$ that is later than $(A_V, D_A)$, in which each element of $\Sigma_V$ is a monomial and $\Sigma_V$ is totally ordered by divisibility, which has a system of parameters in $U \cap R_V$, and with $D_V \subseteq K_0$.

Status: a result of this project from the cp2m3 research notes, checked by the referee reports on them.

This statement is not in Lean.

*Proof.* Write $A_V = C_{\mathfrak q}$ with $C = k[g_1, \dots, g_r]$. Apply Lemma 9.100.5 to the finite set $\Sigma'_V = \Sigma_V \cup \{1\} \cup \{g_i : g_i \ne 0\} \cup D_A$, and put $D_V = \{u_1, \dots, u_m\} \subseteq K_0$. We argue as in the proof of Lemma 4.6.11. Each nonzero $g_i$ has $\nu(g_i) \ge 0$ and is comparable with $1$, so $g_i \in R_V$ by rule (C). The elements of $C \setminus \mathfrak q$ have value $0$, so they are units of $R_V$ by rule (U). So $A_V \subseteq R_V$. The elements of $D_A$ are monomials of $(R_V, D_V)$. So $(R_V, D_V)$ is later than $(A_V, D_A)$ (Definition 3.45.2, item 5). The other properties are Lemma 9.100.5, parts 2 and 3. $\square$

This is the first input of route (B) of Remark 9.96.25. The second input, a strictification of the chart parameters, is not needed, because $D_V \subseteq K_0 \subseteq F$.

### Part C. Theorem A

Theorem A is Theorem 9.96.14 with the rational tower replaced by a Krasner tower. The proof of Section 9.96 runs as it stands, except that Lemma 9.100.5 replaces the chart of Section 3.58.

**Theorem 9.100.10 (Theorem A: Target T* without rationality).** Assume Setting (H) and $\operatorname{dist}(t_2, K_0) < \infty$. Assume that $t_1$ has a Krasner tower over $U$. Then M($F$) holds, and SD($G/F$) holds for every $G \in \operatorname{Ext}(F)$.

Status: a result of this project from the cp2m3 research notes, checked by the referee report on them, relative to Lemma 9.100.5.

This statement is not in Lean.

*Proof.* We run Parts B to D of Section 9.96 with the changes listed in (a) to (g). Each item of those parts that is not listed is used as it stands.

(a) Preliminaries. Lemma 9.100.2 gives the conclusions of Lemmas 9.96.3, 9.96.4 and 9.96.6 for each level of the KT. The first paragraph of the proof of Theorem 9.96.14 gives a state of $F$. It uses M($U$) from Theorem 4.1.1, the claim after Setting 9.85.11 and Lemma 3.45.17, and no tower. Fix a problem $(A_0, D_0, \Sigma)$ of $F$.

(b) Steps 1 to 6 of Construction 9.96.9 are kept. They do not use (R0) or (R1). Step 1 uses only that $t_1$ is transcendental over $U$ with $F = U(t_1)$ and that $\Gamma_U \ne 0$. Step 2 uses (R3) and (R4). Step 3 uses that $\Gamma$ is dense. Step 4 uses $\Gamma_V = \Gamma$, which holds since $V \subseteq F^h$. Step 5 uses Lemma 9.96.3, part 2, and Lemma 9.96.6, parts 2 and 3, which hold by Lemma 9.100.2. Step 6 uses $V = U[b]$. So we get $n$, $b = b_n$, $V = V_n$, $\kappa = \kappa_n$, $N$, $\Phi$, $G = V(t_1)$, a monomial $\pi \in K_0$ with $\max(\lambda, \kappa) \le \nu(\pi) < \nu(t_1 - b)$, $\varpi' \in K_0$, $v = \Phi'(b)/\varpi'$, the set $\Xi \subseteq U$ of elements of value at least $0$, and the set $\Sigma_V$.

(c) Steps 7 to 12 of Construction 9.96.9 are replaced by Lemma 9.100.5 for $V$ and $\Sigma_V$. Its hypotheses hold by the paragraph after it. It gives $u_1, \dots, u_m \in K_0$, $w$, $R_V$ and $\eta$. Put $D_V = \{u_1, \dots, u_m\} \subseteq K_0$.

(d) In place of Proposition 9.96.10, part 1. The pair $(R_V, D_V)$ is a state of $V$ of dimension $m + 1$ with residue field $k$ and regular system of parameters $(u_1, \dots, u_m, w)$. Each element of $\Sigma_V$ is a monomial of it, and $\Sigma_V$ is totally ordered by divisibility in $R_V$ (Lemma 9.100.5, parts 1 and 2). The elements of $\Xi \setminus \{0\}$ and the $c_{P,i}$ lie in $\Sigma_V$, have value at least $0$ (Construction 9.96.9, Steps 3 and 5), and are comparable with $1 \in \Sigma_V$. So they lie in $R_V$ by rule (C). The statement of Proposition 9.96.10, part 1, that the state is later than a given state of $V$ is not used in Parts C and D of Section 9.96.

(e) In place of Proposition 9.96.10, part 4. Put $C_1 = k[u_1, \dots, u_m, \eta, \Xi]$. It is a finitely generated $k$-algebra, and $C_1 \subseteq U \cap R_V$ by (d) and Lemma 9.100.5, part 3. It contains the system of parameters $(u_1, \dots, u_m, \eta)$ of $R_V$. Proposition 9.96.20, part 1, applies, because $V \subseteq F^h$ is finite over $U$ and $R_V$ is a state of $V$. It gives $R_V = (\bar C_1)_{\mathfrak n}$, where $\bar C_1$ is the integral closure of $C_1$ in $V$ and $\mathfrak n = \mathfrak{m}_{R_V} \cap \bar C_1$. Also $\bar C_1 \subseteq R_V$, because $R_V$ is regular, so normal, with fraction field $V$.

(f) Part C of Section 9.96 is used with $w$ in place of $\xi$. Put $\omega = (t_1 - b)/\pi$ and $T = R_V[\omega]_{(\mathfrak{m}_{R_V}, \omega)}$. The element $t_1$ is transcendental over $V$. Lemma 9.85.12 applies by Step 3 of Construction 9.96.9 and by (d). So $(T, D_V)$ is a state of $G$, and $T$ is regular of dimension $m + 2$ with regular system of parameters $(u_1, \dots, u_m, w, \omega)$ and residue field $k$. Proposition 9.96.11 uses only these facts: $\bar\nu(z_\beta^{-1}) \ge 0$ for the roots $\beta \ne b$, which follows from Lemma 9.96.6, part 2, together with $\nu(\pi) \ge \kappa$ from Step 3 of Construction 9.96.9; the polynomials $\Psi$, $\chi_v$ and $\chi_{1/v}$ with coefficients in $\Xi \subseteq C_1$; and $\bar C_1 \subseteq R_V$. Lemma 9.96.12 uses only $V = U[b]$ and the embeddings $\sigma_\beta$. Proposition 9.96.13, part 1, uses only these facts too. Part 2 of Proposition 9.96.13 needs $w = a'/s$ with $a', s \in \bar C_1$ and $s \notin \mathfrak n$. This is possible by (e), since $w \in R_V = (\bar C_1)_{\mathfrak n}$. It gives $g = L(a')/L(s) \in T \cap F$ with $g - w \in \omega T$. Proposition 9.96.11, part 3, gives $f = \Phi(t_1)/(\pi\varpi') \in T \cap F$ with $fT = \omega T$.

(g) The proof of Theorem 9.96.14, Steps 1 to 5, with $D_K$ replaced by $D_V$ and $(y_1, \dots, y_m, \xi)$ replaced by $(u_1, \dots, u_m, w)$.

- Step 1 uses Step 4 of the proof of Theorem 9.85.14 with Lemma 9.85.12 and (d). It gives $s = s_V\,u_{P_s}/u_{Q_s}$ for $s \in \Sigma'$, with $u_{P_s}, u_{Q_s} \in T^\times$ and $s_V = w_s\prod_{d \in D_V}d^{a_{s,d}}$, $w_s \in R_V^\times$. Also $\Sigma'$ is totally ordered by divisibility in $T$, and $A_0 \subseteq T$.
- Step 2. By (f), $\mathfrak{m}_T = (u_1, \dots, u_m, w, \omega)T = (u_1, \dots, u_m, g, f)T$, with $u_i \in K_0 \cap T$ and $g, f \in F \cap T$.
- Step 3. $T$ is a regular local ring of $G$, and $G \in \operatorname{Ext}(F)$ by Lemma 9.96.3, part 3, through Lemma 9.100.2. It is dominated by $\nu'$, has residue field $k$ and dimension $m + 2$, and $T \cap F \supseteq A_0$ has fraction field $F$. By Step 2, $\mathfrak{m}_T$ is generated by elements of $T \cap F$. So Theorem 9.87.5 gives that $T$ is isolated, $S = T \cap F$ is a regular local ring, and $T$ is essentially étale over $S$.
- Step 4 is unchanged. $S$ is a localization of a finitely generated $k$-algebra with $\dim S = m + 2$ (proof of Theorem 9.87.5). Faithful flatness [Mat, Theorems 7.2 and 7.5] gives that $(u_1, \dots, u_m, g, f)$ is a regular system of parameters of $S$. It contains $D_V$. So $(S, D_V)$ is a state of $F$.
- Step 5 is unchanged, because $D_V \subseteq K_0 \subseteq F$. Each $s \in \Sigma'$ is a unit of $S$ times $\prod_{d \in D_V}d^{a_{s,d}}$, $\Sigma'$ is totally ordered by divisibility in $S$, $A_0 \subseteq S$, and $D_0 \subseteq \Sigma'$. So $(S, D_V)$ solves the problem.

This proves M($F$). SD($G/F$) follows from M($F$) as at the end of the proof of Theorem 9.96.14. $\square$

**Remark 9.100.11 (what the proof uses, and a variant).**

1. The proof does not use (R0), (R1), Lemma 9.96.8, Corollary 3.58.15, Theorem 3.47.2, or M($K_n$) for any field $K_n$. It does not use a strictification of the chart parameters, because $D_V \subseteq K_0$.
2. It does not use the degree reduction of Remark 9.86.16. The level $n$ depends on the problem, as in Theorem 9.96.14. So Theorem 9.89.2 is not contradicted.
3. For data with $\operatorname{dist}(t_2, K_0) < \infty$, Theorem 9.100.10 contains Theorem 9.96.14, because an RKT is a KT. It also contains Theorem 9.96.19: there $V_n = U(b_n) \subseteq F^h$ is finite over $U$, $b_n$ is separable over $U$ by Lemma 9.96.3, part 2, and (R2) to (R4) are hypotheses. So it gives a second proof of both, with the second route of Chapter 4 in place of Corollary 3.58.15, and with no hypothesis M($K_n$).
4. Theorem 9.96.18 extends in the same way. Let $(b_n)$ be elements of $F^h$, separable algebraic over $U$, with (R3*), (B) of Theorem 9.96.18 and (R4), and with no (R2). Then M($F$) holds, if $\operatorname{dist}(t_2, K_0) < \infty$. Here is the argument. Lemma 9.100.2, part 1, gives Lemma 9.96.3 without (R2). The $U$-embeddings $\sigma \ne \mathrm{id}$ of $V_n$ send $b_n$ to roots of $\Phi_n$ other than $b_n$, so $\kappa_n \le \kappa^*_n$. In Step 2 of Construction 9.96.9 choose $n$ with $\nu(t_1 - b_n) > \max(\lambda, \gamma_0, \kappa^*_n)$, by (R3*) and (R4). In Step 3 choose $\pi$ with $\max(\lambda, \kappa^*_n) \le \nu(\pi) < \nu(t_1 - b_n)$. Then $\bar\nu(\pi/(\beta - \beta')) \ge \nu(\pi) - \kappa^*_n \ge 0$ for any two distinct roots, and this is what Step 5 takes from Lemma 9.96.6, part 2. Condition (B) gives $\bar\nu(\sigma_\beta(v)) = \bar\nu(\Phi_n'(\beta)) - \nu(\varpi') = 0$, and this is what Step 5 takes from Lemma 9.96.6, part 3. In Part C, $\bar\nu(\beta - b_n) \le \kappa^*_n \le \nu(\pi)$ for each root $\beta \ne b_n$ of $\Phi_n$, since $b_n$ is a root of $\Phi_n$. So $\bar\nu(z_\beta^{-1}) = \nu(\pi) - \bar\nu(\beta - b_n) \ge 0$. Part 1 of Lemma 9.96.6 is used only in Proposition 9.96.17, which the proof does not use. Lemma 9.100.5 does not use the tower. The rest of the proof of Theorem 9.100.10 is unchanged.

Status: items 1 to 3 are a remark of this project from the cp2m3 research notes, checked by the referee report on them. The argument of item 4 is written for this section from the two lines that the report gives. It is checked by the referee report of this project on Section 9.100, and we use the direct bound by $\kappa^*_n$ that this report proposes.

This statement is not in Lean.

### Part D. Theorem B

In this part $\Omega$ is complete of rank one, as in the Setting. The next theorem is the proof of Theorem 9.58.4, (a) implies (c), plus one observation: the approximating polynomial is the minimal polynomial over $L$. We state it in Setting (H), and not for the data of T5-R, so that it applies in both orders of the generators (Remark 9.100.16).

**Theorem 9.100.12 (Theorem B: a Krasner tower from Krasner approximability).** Assume Setting (H), with $\Omega$ complete of rank one, and let $L$ be the closure of $U$ in $\Omega$. Assume that $t_1$ is Krasner approximable over $L$. Then $t_1$ has a Krasner tower $(b_n)$ over $U$. More precisely, for each $n$ the minimal polynomial $\Phi_n$ of $b_n$ over $U$ is irreducible over $L$, and
$$\kappa_n = \kappa_L(b_n) = \kappa_{N(U)}(b_n) < \nu(t_1 - b_n), \qquad \nu(t_1 - b_n) \to \infty.$$

Status: a result of this project from the cp2m3 research notes, checked by the referee report on them. The proof that $b_n \in F^h$ is written out here for Setting (H). It is the argument of the proof of Theorem 9.58.4, part 2.

This statement is not in Lean.

*Proof.* Let $s \in \Omega$ be separable algebraic over $L$ with $\nu(t_1 - s) > \kappa_L(s)$, and let $D$ be a real number. We find $b$, algebraic over $U$, whose minimal polynomial $g$ over $U$ is separable and irreducible over $L$, with

- (B1) $\kappa_L(b) = \kappa_L(s) < \nu(t_1 - b)$, and
- (B2) $\nu(t_1 - b) \ge \min(\nu(t_1 - s), D)$.

Case $s \in L$. The field $U$ is dense in $L$. Choose $b \in U$ with $\nu(s - b) \ge D$. Then $g = X - b$, $\kappa_L(b) = \kappa_L(s) = -\infty$, and $\nu(t_1 - b) \ge \min(\nu(t_1 - s), \nu(s - b))$ gives (B1) and (B2).

Case $s \notin L$. Let $P$ be the minimal polynomial of $s$ over $L$, of degree $d \ge 2$. It is separable, and $\kappa_L(s)$ is a real number. Since $U$ is dense in $L$, Fact B of Section 9.16 gives a monic $g \in U[X]$ of degree $d$, with coefficients so close to those of $P$ that $g$ has a root $b$ with $\nu(s - b) > \max(\kappa_L(s), D)$. This is the choice in the proof of Theorem 9.16.2, part 2. The field $L(b)$ is finite over $L$, so it is henselian (Theorem 4.2.11, part 4). The conjugates of $s$ over $L(b)$ are among its conjugates over $L$. So Krasner's lemma (Theorem 4.2.9) over $L(b)$ gives $s \in L(b)$. Since $[L(b) : L] \le d = [L(s) : L]$, we get $L(b) = L(s)$ and $[L(b) : L] = d$. So $g$ is the minimal polynomial of $b$ over $L$, $g$ is irreducible over $L$, and $b$ is separable over $L$, because $L(b) = L(s)$ is separable over $L$. Hence $g$ is separable. Next, $\kappa_L(b) = \kappa_L(s)$, by the argument in the proof of Theorem 9.58.4. An $L$-embedding $\sigma$ of $L(s)$ into $\Omega$ moves $s$ if and only if it moves $b$, and it preserves $\nu$ (Theorem 4.2.11, part 4). For $\sigma s \ne s$ the identity $b - \sigma b = (b - s) + (s - \sigma s) + (\sigma s - \sigma b)$ gives $\nu(b - \sigma b) = \nu(s - \sigma s)$, because the first and last terms have value $\nu(s - b) > \kappa_L(s) \ge \nu(s - \sigma s)$. Then $\nu(t_1 - b) \ge \min(\nu(t_1 - s), \nu(s - b)) > \kappa_L(s)$, which is (B1), and $\nu(t_1 - b) \ge \min(\nu(t_1 - s), D)$, which is (B2).

In both cases $g \in U[X]$ is irreducible over $L$, so it is irreducible over each field between $U$ and $L$, in particular over $N(U) \subseteq L$ and over $U$. So $g$ is the minimal polynomial of $b$ over $U$, and the $N(U)$-conjugates, the $U$-conjugates and the $L$-conjugates of $b$ are all the roots of $g$. Hence $\kappa_{N(U)}(b) = \kappa_L(b) < \nu(t_1 - b)$.

Next, $b \in F^h$. The field $F^h$ is henselian, and it contains $N(U)$ (Lemma 3.52.1, part 1) and $t_1$. The element $b$ is separable algebraic over $F^h$, and its $F^h$-conjugates are among its $N(U)$-conjugates. So $\kappa_{F^h}(b) \le \kappa_{N(U)}(b) < \nu(t_1 - b)$. Krasner's lemma (Theorem 4.2.9) over $F^h$, with the element $t_1 \in F^h$, gives $b \in F^h$. If $b$ has no conjugate other than itself over $F^h$, then $b \in F^h$ directly.

Now let $(s_n)$ be Krasner approximants of $t_1$ over $L$. Apply the above to $s = s_n$ and $D = n$. This gives $b_n$ with minimal polynomial $\Phi_n = g$ over $U$. We check Definition 9.100.1 with $V_n = U(b_n)$.

- $b_n \in F^h$, and $b_n$ is separable algebraic over $U$, since $\Phi_n$ is separable.
- (R2). $\Phi_n$ is irreducible over $h(U) = N(U)$. By Lemma 9.100.2, part 2, which is the converse half of Lemma 9.96.4, the valuation $\nu|_U$ has exactly one extension to $V_n$.
- (R3). The $U$-embeddings $\sigma \ne \mathrm{id}$ of $V_n$ into $\Omega$ send $b_n$ to the roots of $\Phi_n$ other than $b_n$, which are the $L$-conjugates of $b_n$ other than $b_n$. So $\kappa_n = \kappa_L(b_n) < \nu(t_1 - b_n)$, by (B1).
- (R4). $\nu(t_1 - b_n) \ge \min(\nu(t_1 - s_n), n) \to \infty$, by (B2). $\square$

**Remark 9.100.13 (what is new in Theorem B).** The approximants $b_n$ of Theorem 9.100.12 are the approximants of Theorem 9.58.4, (a) implies (c), from the proof of Theorem 9.16.2, part 2. The only new content of Theorem 9.100.12 over Theorem 9.58.4, part 3, is that the polynomial $g$ is the minimal polynomial of $b_n$ over $U$ and stays irreducible over $L$. This gives (R2), and it makes the three Krasner constants $\kappa_n$, $\kappa_{N(U)}(b_n)$ and $\kappa_L(b_n)$ equal. The theorem does not use that $t_1$ is transcendental over $L$. The field $V_n = U(b_n)$ need not be rational over $K_0$ or over any subfield of $U$.

Status: a remark of this project from the cp2m3 research notes, checked by the referee report on them, with its note on the new content.

This statement is not in Lean.

**Proposition 9.100.14 (Krasner towers and Krasner approximability).** Assume Setting (H), with $\Omega$ complete of rank one, and let $L$ be the closure of $U$ in $\Omega$. Then $t_1$ has a Krasner tower over $U$ if and only if $t_1$ is Krasner approximable over $L$. Take $\Omega = \mathbb{M}$ (Definition 9.8.1), so that $L = L_{t_2}$. Then no field of (O1-W) (Theorem 9.11.17), in the order with $F \subseteq \operatorname{cl}(t_2)$, has a Krasner tower for $t_1$ over $U$.

Status: a result of this project from the cp2m3 research notes, checked by the referee reports on them. The forward direction is the argument of the proof of Proposition 9.96.24. The second sentence has the repair of the referee report of this project on Section 9.100: it needs $\Omega = \mathbb{M}$.

This statement is not in Lean.

*Proof.* Theorem 9.100.12 gives the direction "if". Conversely, let $(b_n)$ be a KT. The element $b_n$ is separable over $U$, so over $L$. The $L$-conjugates of $b_n$ are roots of $\Phi_n$, because the minimal polynomial of $b_n$ over $L$ divides $\Phi_n$. Each root of $\Phi_n$ is $\sigma(b_n)$ for a $U$-embedding $\sigma$ of $V_n$ into $\Omega$ (Lemma 9.100.2, part 1). So $\kappa_L(b_n) \le \kappa_n < \nu(t_1 - b_n)$, by (R3), and $\nu(t_1 - b_n) \to \infty$, by (R4). So $t_1$ is Krasner approximable over $L$. This direction does not use (R2). A field of (O1-W) satisfies Setting (H): its data are data of T5-R, $m \ge 2$ by Theorem 9.2.4, part 2, and Lemma 9.1.2 gives the rest. On (O1-W), with $\Omega = \mathbb{M}$ and in the order with $F \subseteq \operatorname{cl}(t_2)$, $t_1$ is not Krasner approximable over $L = L_{t_2}$, so there is no KT. $\square$

So Theorem 9.100.10 can say nothing on (O1-W). Lemma 9.100.5 holds on (O1-W) too, because it has no Krasner hypothesis, but Theorem A needs the Krasner input as well.

### Part E. M on the Krasner class

We now put Theorems A and B together. We take closures in the big field $\mathbb{M}$ of Section 9.8.

**Corollary 9.100.15 (M from Krasner approximability in either order).** Let $F$ be a field of the data of Target T5 (Definition 9.1.1) with $m \ge 2$. Assume that $t_1$ is Krasner approximable over $L_{t_2}$, or that $t_2$ is Krasner approximable over $L_{t_1}$. Then M($F$) holds, and SD($G/F$) holds for every $G \in \operatorname{Ext}(F)$. In particular M holds on each field of $\mathcal K_i$ and on each field of its mirror class, where the roles of $t_1$ and $t_2$ are exchanged. The transcendence clause of Definition 9.69.1, part 1, is not used. For data of T5 with $\lambda_2 = \infty$, the big field, the closures $L_{t_j}$ and Krasner approximability are taken as in Sections 9.8 and 9.58, with the same definitions.

Status: the first order is a result of this project from the cp2m3 research notes, checked by the referee report on them. The mirror order is suggested by the same report and is written for this section. It is checked by the referee report of this project on Section 9.100, and we apply its repairs: the case $\lambda_2 = \infty$ comes first in the mirror order, and the corollary says nothing for $m = 1$.

This statement is not in Lean.

*Proof.* In each case SD($G/F$) follows from M($F$) as at the end of the proof of Theorem 9.96.14. So we prove M($F$).

First order: $t_1$ is Krasner approximable over $L_{t_2}$. If $\lambda_2 = \infty$, then M($F$) holds by the text after Definition 9.1.4 (Proposition 9.3.2 and Proposition 3.45.10). Let $\lambda_2 < \infty$. By Lemma 9.1.2, parts 1 to 3, $K_0$ has the monomial valuation, $F/K_0$ is immediate with residue field $k$ and rank one, and $\operatorname{trdeg}_kF = m + 2$. The element $t_1$ is transcendental over $U = K_0(t_2)$, because $t_1$ and $t_2$ are algebraically independent over $K_0$. So Setting (H) holds with $U = K_0(t_2)$. We take $\Omega = \mathbb{M}$, which is complete and algebraically closed of rank one and contains $F^h \subseteq \hat F$. Then $L = L_{t_2}$. Also $\operatorname{dist}(t_2, K_0) = \sup\nu(t_2 - K_0) \le \sup\nu(t_2 - K_0(t_1)) = \lambda_2 < \infty$. Theorem 9.100.12 gives a KT for $t_1$ over $U$, and Theorem 9.100.10 gives M($F$).

Mirror order: $t_2$ is Krasner approximable over $L_{t_1}$. If $\lambda_2 = \infty$, then M($F$) holds by the text after Definition 9.1.4. If $\lambda_1 = \infty$, then M($F$) holds by Proposition 9.2.1, part 4. Let $\lambda_1 < \infty$ and $\lambda_2 < \infty$. Setting (H) holds with the generators exchanged: put $U' = K_0(t_1) = E$. Then $t_2$ is transcendental over $E$ (Definition 9.1.1, part 4), $F = E(t_2)$, and the other conditions of Setting (H) do not depend on the order. We take $\Omega = \mathbb{M}$, so the closure of $U'$ is $L_{t_1}$. Also $\operatorname{dist}(t_1, K_0) = \lambda_1 < \infty$. Theorem 9.100.12, with $t_1$ and $t_2$ exchanged, gives a KT for $t_2$ over $U'$, and Theorem 9.100.10, with $t_1$ and $t_2$ exchanged, gives M($F$). $\square$

CP2' does not need the mirror order. Let $F$ be a field of the mirror class of (O1-K). Then $F$ lies in cell 4, so its swapped data are data of T5-R (Theorem 9.11.10, part 1), and $F$ is a field of $\mathcal K_i$ for these data. So the first order covers it. The mirror order adds the fields of the mirror class that are not in cell 4, and it gives part 1 of Corollary 9.98.12 in both orders.

**Remark 9.100.16 (why Theorem B is stated in Setting (H)).** In the mirror order the exchanged data $(x, t_2, t_1)$ are data of Target T5, but they need not be data of T5-R, because $\sup\nu(t_1 - K_0(t_2))$ can be infinite (Exercise 7). Exercise 7 has $\lambda_1 = \infty$, and the proof of Corollary 9.100.15 treats this case by Proposition 9.2.1, part 4. In the branch $\lambda_1 < \infty$, the exchanged data are still not data of T5-R when $t_1$ lies in $L_{t_2}$, because then $\sup\nu(t_1 - K_0(t_2)) = \infty$. Theorem 9.58.4 is stated for the data of T5-R. Theorem 9.100.12 is stated in Setting (H) with $\Omega$ complete, and its proof repeats the step of Theorem 9.58.4, part 2, that it needs. Theorem 9.100.10 needs only $\operatorname{dist}(t_1, K_0) = \lambda_1 < \infty$ in the mirror order.

Status: a remark written for this section, checked by the referee report of this project on Section 9.100.

This statement is not in Lean.

**Corollary 9.100.17 (CP2' for every m).** Let $m \ge 2$.

1. M($F$) holds for each field $F$ of the data of T5-R in which $t_1$ is Krasner approximable over $L_{t_2}$. In particular M holds on each field of $\mathcal K_i$, and the transcendence clause of Definition 9.69.1, part 1, is not used.
2. CP2' holds (Definition 9.69.1, part 3).
3. (N1-K) and (N2-K) hold (Definition 9.69.1, parts 4 and 5). So the data of each field of (O1-K) are bi-closed.
4. A field of the data of T5-R in which $t_1$ is Krasner approximable over $L_{t_2}$ and whose data are not bi-closed does not lie in (O). So it does not lie in (O1-K).
5. Parts 1 to 4 of Corollary 9.98.12 hold for every $m \ge 2$, without Theorems CP and CJS of Section 9.98.

For $m = 1$ the class of T5-R is empty (Theorem 9.2.4, part 2), so CP2' says nothing there.

Status: a result of this project from the cp2m3 research notes, checked by the referee report on them, relative to Lemma 9.100.5. Part 5 is written for this section from the same report. It is checked by the referee report of this project on Section 9.100, and we apply its repair: the claim on (O) and (O1-K) comes from Corollary 9.71.11, part 3.

This statement is not in Lean.

*Proof.* 1. This is Corollary 9.100.15, first order. A field of $\mathcal K_i$ is a field of the data of T5-R in which $t_1$ is Krasner approximable over $L_{t_2}$ (Definition 9.69.1, part 1).

2. Part 1 and Proposition 9.69.2, part 1. This uses only the first order (see the paragraph after Corollary 9.100.15).

3. Part 2 and Proposition 9.69.2, part 2. Bi-closed data are the content of (N1-K) (Definition 9.69.1, part 4).

4. Let $F$ be such a field. M($F$) holds by part 1. If $F$ lay in (O), then Corollary 9.46.3 would make its data bi-closed. So $F$ is not in (O). Each field of (O1-K) lies in (O) (Theorem 9.11.17).

5. Part 1 of Corollary 9.98.12 is Corollary 9.100.15. Parts 2 and 3 are parts 2 and 3 above. Part 4 is M($F_{ex}$) and its consequences. M($F_{ex}$) holds for every $m \ge 2$ by part 1, since the data of $F_{ex}$ are data of T5-R (Theorem 9.71.8, part 4) and $t_1$ is Krasner approximable over $L_{t_2}$ (Theorem 9.71.10). So $F_{ex}$ is not in (O) and not in (O1-K), by Corollary 9.71.11, part 3. Part 4 above, with Theorem 9.71.8, part 7, gives the same conclusion. Corollary 9.96.22, parts 1 and 2, is a second proof. $\square$

Section 9.101 uses part 2: with CP2', it reduces CP3' to (N1) and M on a class of bi-closed fields (Corollary 9.101.27).

### Part F. Examples and the questions left aside

**Example 9.100.18 (two known fields).** Let $F = F_{ex}$ for an admissible choice of Setting 9.71.6 with $m \ge 2$. By Proposition 9.96.21, $t_1$ has an RKT over $U = K_0(t_2)$, so it has a KT. Let $F'$ be the field of Theorem 9.58.7, with $t_1 = g_0$ and $t_2 = \lim a_n$, in the order of Theorem 9.97.2. By Theorem 9.97.2, part 2, it has an RKT, so it has a KT. Both are fields of the data of T5-R (Theorem 9.71.8, part 4, and Theorem 9.97.2, part 1, through Corollary 9.5.49, part 1). So $\operatorname{dist}(t_2, K_0) \le \lambda_2 < \infty$, as in the proof of Corollary 9.100.15, and Theorem 9.100.10 gives M for both again (M($F_{ex}$) is Corollary 9.96.22, part 1, and M($F'$) is Theorem 9.97.2, part 3). By Proposition 9.100.14 with $\Omega = \mathbb{M}$, $t_1$ is Krasner approximable over $L_{t_2}$ in both fields. This is also Theorem 9.71.10 and Theorem 9.58.7, part 3, which are the direct sources. The data of $F_{ex}$ are not bi-closed (Theorem 9.71.8, part 7). So Corollary 9.100.17, part 4, gives that $F_{ex}$ is not in (O). This agrees with Corollary 9.96.22, part 2, and with Corollary 9.46.4, part 2, which says that M fails on each field of (O) whose data are not bi-closed. The data of $F'$ are bi-closed (Theorem 9.58.7, part 2). So part 4 says nothing on $F'$, and whether $F'$ lies in (O) stays open (Section 9.97). If it lies in (O), then M($F'$) is an instance of CP2' and of (N2-K), because then $F'$ lies in (O1-K) and in (O1-bi) (Theorem 9.58.7, part 6).

Status: an example written for this section, checked by the referee report of this project on Section 9.100, with its added citations.

This statement is not in Lean.

**Remark 9.100.19 (questions that CP2' no longer needs).** Several questions of Section 9.96 stay open, but CP2' does not depend on them.

1. Route (A) of Remark 9.96.25: whether every field of $\mathcal K_i$ has a relative RKT with M($K_n$) known. Theorem 9.100.12 gives a KT on every field of $\mathcal K_i$, and Theorem 9.100.10 needs no more. So route (A) is now a question about the shape of presentations. The same holds for item 3 of What stays open of Section 9.96, the property M($K_n$) for general $K_n$.
2. Which fields built from towers of the steps of Lemma 9.5.45 have an RKT (item 5 of What stays open of Section 9.96). Each such field in which $t_1$ is Krasner approximable over $L_{t_2}$ has M by Corollary 9.100.15, with or without an RKT.
3. Whether some field of $\mathcal K_i$ has no RKT and no relative RKT. We know no such field. The construction of Theorem 9.100.12 starts from arbitrary separable approximants over $L$, and nothing in it makes $U(b_n)$ rational over a subfield of $U$. So we expect that such fields exist, but this is a heuristic. For M it no longer matters.
4. The route through captured roots (Sections 9.95 and 9.98). Corollary 9.100.17 covers $m = 2$ as well, with input from the handbook only, so this route is not needed for CP2'. It still gives a second proof for $m = 2$, relative to Theorems CP and CJS.

Theorem 9.100.10 does not use Corollary 9.95.11, the descent of Section 9.95 through an isolated ring for an arbitrary set of monomial parameters.

Status: a remark of this project from the cp2m3 research notes, checked by the referee report on them. Item 3 contains a heuristic.

This statement is not in Lean.

### What stays open

1. CP2, that is, whether (O1-K) is empty (Question 9.11.19). Corollary 9.100.17 gives M and bi-closed data on (O1-K), not its emptiness.
2. The emptiness of (O2), where M fails (Remark 9.19.1).
3. M on (O1-W, disc), which is CP3' (Remark 9.69.11, item 2). Section 9.101 reduces it to (N1) and M on a class of bi-closed fields (Corollary 9.101.27). M on (O1-W, cont) is open too. Status note: (O1-W, cont) is not a separate leaf. After the swap, each of its fields lies in (O1-K) or in (O1-W, disc) (Corollary 9.93.10, part 2), so M on it follows from CP2' and CP3' (Corollary 9.93.10, part 3). Section 9.105 proves (N1) (Corollary 9.105.51, part 4), so CP3' is M on R_bi (Corollary 9.105.53, part 1). Theorem 9.100.10 needs Krasner approximants, so it says nothing on (O1-W) (Proposition 9.100.14).
4. The questions of Remark 9.100.19 as questions about presentations: route (A) of Remark 9.96.25, M($K_n$) for general $K_n$, the RKT question of item 5 of What stays open of Section 9.96, and the existence of a field of $\mathcal K_i$ with no RKT and no relative RKT.
5. An outside reading of Lemma 9.100.5 and of the second route of Chapter 4 on which it rests (Remark 4.6.17).
6. The Lean form of this section.

### Exercises

1. In Lemma 9.100.5, show that $K_0(\eta) = U$ and that $C_1 = k[u_1, \dots, u_m, \eta, \Xi]$ in the proof of Theorem 9.100.10 has fraction field $U$. *Hint:* $\eta = \varrho t_2 + \varrho'$ with $\varrho \in K_0^\times$ and $\varrho' \in K_0$, and $k(u) = K_0$ by Lemma 4.6.10, part 1.
2. Work through Example 9.100.8 with $m = 2$, $\nu(x_1) = 1$, $\nu(x_2) = \sqrt 2$, and $t_2$ with $\operatorname{dist}(t_2, K_0) = \sqrt 2$. Which values of $\nu(d)$ are allowed in Step 3, and what is $\nu(\theta)$ for $c$ with $\nu(t_2 - c) = 1$? *Hint:* $\nu(d)$ must exceed $\sqrt 2$ and the bounds (D); then $\nu(\theta) = \nu(d) - \nu(\ell) = \nu(d) - 1$.
3. Let $u \in \Omega$ and let $K \subseteq \Omega$ be a subfield with $\delta = \operatorname{dist}(u, K) < \infty$. Show that $\nu(u - \alpha) \le \delta$ for each $\alpha \in K$, and that $\nu(a - \alpha) = \nu(u - \alpha)$ for each $a$ with $\nu(u - a) > \delta$. *Hint:* the first claim is the definition of the supremum; for the second write $a - \alpha = (u - \alpha) - (u - a)$ and use that the two values differ.
4. Let $U \subseteq L$ be fields and $g \in U[X]$ irreducible over $L$. Show that $g$ is irreducible over each field $M$ with $U \subseteq M \subseteq L$. Deduce that, in Theorem 9.100.12, $g$ is irreducible over $h(U)$. *Hint:* a factorization over $M$ is a factorization over $L$; and $h(U) \subseteq L$ by Lemma 3.52.1, part 1.
5. In the proof of Theorem 9.100.12, case $s \in L$, show that (B1) and (B2) hold for each $b \in U$ with $\nu(s - b) \ge D$. Why does $\kappa_L(s) = -\infty$ make (B1) automatic? *Hint:* $\nu(t_1 - b) \ge \min(\nu(t_1 - s), \nu(s - b))$, and any real number exceeds $-\infty$.
6. In Step 7 of the proof of Lemma 9.100.5, show that $e \le \deg J$. *Hint:* $\deg\rho = \deg\psi$, and $\bar\zeta_j = 0$ for $j > \deg J$, since then $J^{[j]} = 0$.
7. Let $(x, t_1, t_2)$ be data of Target T5. Show that $(x, t_2, t_1)$ are data of Target T5 too, and give a case in which they are not data of T5-R. *Hint:* $F$ is immediate over $K_0$, so over $K_0(t_2)$; for the second part take $\lambda_1 = \infty$, so that $t_1 \in \bar K_0$ (Proposition 9.2.1, part 1) and $\sup\nu(t_1 - K_0(t_2)) = \infty$.
8. For a KT, show that $\kappa_n \le \kappa^*_n$, where $\kappa^*_n$ is the number of Theorem 9.96.18, and that $\kappa_L(b_n) \le \kappa_n$ when $\Omega$ is complete of rank one. Deduce the direction "only if" of Proposition 9.100.14 without (R2). *Hint:* each $\sigma(b_n)$ with $\sigma \ne \mathrm{id}$ is a root of $\Phi_n$ other than $b_n$, and the minimal polynomial of $b_n$ over $L$ divides $\Phi_n$.

### What this section does not prove

1. It does not prove CP2, that is, it does not decide whether (O1-K) is empty.
2. It does not prove the emptiness of (O2), and it does not prove M on (O1-W, disc) or on (O1-W, cont). So it does not prove T5-R in cell 4.
3. It does not treat the case $\operatorname{dist}(t_2, K_0) = \infty$ in Theorem 9.100.10. This case is not needed for the data of T5-R, where $\operatorname{dist}(t_2, K_0) \le \lambda_2 < \infty$.
4. It does not answer the questions of Remark 9.100.19.
5. It does not formalize any statement in Lean. Status note: later Lean work states Lemma 9.100.5 and proves Corollary 9.100.17, parts 1 to 4, from named inputs (see the Status below).

### The next step

With CP2' proved for every $m \ge 2$, the open part of M on the fields of (O) of deficient $p$-degree is CP3', that is, M on (O1-W, disc). Section 9.101 reduces CP3' to (N1) and M on the class R_bi (Corollary 9.101.27), and its first target is the question KR-MOVE (Question 9.101.26). The other open leaves of T5-R are the emptiness of (O2) and M on (O1-W, cont). Status note: M on (O1-W, cont) follows from CP2' and CP3' (Corollary 9.93.10, parts 2 and 3), and (N1) is proved (Corollary 9.105.51, part 4). So the open leaves of T5-R are now the emptiness of (O2) and M on R_bi (Corollary 9.105.53, parts 1 and 2). In Lean, the first targets are Lemmas 9.100.3 and 9.100.4, which are statements about the existing Lean forms of Lemma 4.6.14 and Proposition 4.6.13, and then the residue computation of Step 7 of Lemma 9.100.5.

### Status

- Definition 9.100.1, Lemma 9.100.2, Remark 9.100.6, Theorem 9.100.10, Remark 9.100.11, items 1 to 3, Theorem 9.100.12, Remark 9.100.13, Proposition 9.100.14 and Corollaries 9.100.9 and 9.100.17 are results of this project from the cp2m3 research notes. Lemma 9.100.5 and Corollary 9.100.9 were checked by the referee report on Lemma QF. The other statements were checked by a second referee report, relative to Lemma QF. Both reports checked the handbook text at commit e1b12c5.
- Lemma 9.100.5 rests on Theorem 4.6.15, part 1, so it has the reading status of the second route of Chapter 4 (Remark 4.6.17): line by line checks inside the project, and no outside reading.
- Status note: Lemma 9.100.5 is proved in this section. When a later section says that a statement is "relative to Lemma 9.100.5", it names only this reading status, not an open step. So CP2' and M on (O1-K) are proved for every $m \ge 2$ (Corollary 9.100.17, parts 1 and 2).
- Lemmas 9.100.3 and 9.100.4 are the proof forms of Lemma 4.6.14 and Proposition 4.6.13 that the first report asks to state as lemmas. They come from its first repair.
- The repairs of the first report that we apply. The proof forms are stated as lemmas, and the $c_{P,j}$ of the extra polynomials go into $\Sigma_0$ (Lemma 9.100.4). Step 3 lists all four bounds on $\nu(t_2 - a)$, including $\nu(t_2 - a) \ge 0$. The hypothesis of Lemma 9.100.5 is weakened to the data on $U$ alone. The reading status of the second route of Chapter 4 is stated.
- The repairs of the second report that we apply. Item (f) of the proof of Theorem 9.100.10 lists $\nu(\pi) \ge \kappa$ next to Lemma 9.96.6, part 2. Remark 9.100.13 states the new content of Theorem 9.100.12 over Theorem 9.58.4, part 3. The citations agree with the handbook text at e1b12c5. Remark 9.100.11, item 4, has a full argument. The dependent text of Sections 9.69, 9.96 and 9.98 is updated.
- The mirror order of Corollary 9.100.15 and part 5 of Corollary 9.100.17 are suggested by the second report and written for this section. The argument of Remark 9.100.11, item 4, is written for this section. These three items are checked by the referee report of this project on Section 9.100, which also checked Proposition 9.100.14, Remark 9.100.16 and Example 9.100.18 and each number that these parts cite.
- The repairs of the report on Section 9.100 that we apply. The mirror order treats $\lambda_2 = \infty$ first, and the sentence on $m = 1$ is gone from the proof of Corollary 9.100.15. The paragraph after it says that CP2' does not need the mirror order. Part 5 of Corollary 9.100.17 takes the claim on (O) and (O1-K) from Corollary 9.71.11, part 3. Item 4 of Remark 9.100.11 uses the direct bound by $\kappa^*_n$. The last sentence of Proposition 9.100.14 takes $\Omega = \mathbb{M}$ and the order with $F \subseteq \operatorname{cl}(t_2)$. Example 9.100.18 has its four added citations. Part H of Section 9.96 now cites Definition 9.8.1 for $\mathbb{M}$.
- Written for this section: Remark 9.100.7 (a heuristic), Example 9.100.8, Remark 9.100.16, Example 9.100.18 and Remark 9.100.19.
- Lean: not formalized. No statement of this section is in Lean.
- Lean, status note: Corollary 9.100.17, parts 1 to 4, is in Lean as `Singularity.T5CPTwoPrime.propertyMKrasner_of_inputs`, `cpTwoPrime_of_inputs` and `krasnerN_of_inputs`. These theorems take the named statement `CorollaryInputs` as a hypothesis. `Singularity.T5TheoremB.corollaryInputs_of_qf` derives it from `CorollaryInputsQF`, which contains the Lean form `LemmaQFChoices` of Lemma 9.100.5. `LemmaQFChoices` is not proved in Lean. So in Lean, Corollary 9.100.17 is relative to Lemma 9.100.5, but in the handbook Lemma 9.100.5 is proved.
- No outside expert has read this section.

### Notes and references

The section has one idea. The rationality of the levels in Section 9.96 was used only to get a state of $V_n$ with a system of parameters in $U$ and with monomial parameters in $K_0$. The second route of Chapter 4 gives such a state for every finite separable immediate extension of $U$, if we choose $t_2$ as the primitive element of its étale lift. Then the descent of Section 9.96 goes through for every Krasner tower, and Krasner approximability gives a Krasner tower.

- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Theorems 7.2 and 7.5 (a flat local homomorphism is faithfully flat, and then $IT \cap S = I$), in Theorem 9.100.10. Theorem 14.2 (a quotient by part of a regular system of parameters is regular), in Lemma 9.100.5. Theorem 20.3 (a regular local ring is a unique factorization domain), through Lemma 4.6.14, in Lemmas 9.100.3 and 9.100.5.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: Theorem 3.2.15 (the extensions of a valuation to a normal extension are conjugate), through Lemma 9.96.4, in Lemma 9.100.2 and Theorem 9.100.12.
- [Stacks] The Stacks project, the chapter on commutative algebra. Used: Tag 00PK (quasi-finite at a prime) and Tag 00Q9 (Zariski's Main Theorem in its algebraic form), through Proposition 9.96.20, in Theorem 9.100.10.

Cross-references: Section 3.45 (Definition 3.45.2, facts (a) and (b), Proposition 3.45.10, Lemma 3.45.17), Section 3.47 (Theorem 3.47.2), Section 3.50 (Setting), Section 3.52 (Lemma 3.52.1), Section 3.58 (Corollary 3.58.15), Section 4.1 (Theorems 4.1.1 and 4.1.2), Section 4.2 (Theorems 4.2.9 and 4.2.11), Section 4.5 (Setting, Lemma 4.5.1), Section 4.6 (Proposition 4.6.2, Lemmas 4.6.10 to 4.6.12 and 4.6.14, Proposition 4.6.13, Theorem 4.6.15, Remark 4.6.17), Section 9.1 (Definitions 9.1.1 and 9.1.4, Lemmas 9.1.2 and 9.1.3), Section 9.2 (Proposition 9.2.1, Theorem 9.2.4), Section 9.3 (Proposition 9.3.2), Section 9.5 (Lemma 9.5.45, Corollary 9.5.49), Section 9.8 (Definition 9.8.1), Section 9.11 (Theorems 9.11.10 and 9.11.17, Question 9.11.19), Section 9.16 (Fact B, Theorem 9.16.2), Section 9.19 (Remark 9.19.1), Section 9.46 (Corollaries 9.46.3 and 9.46.4), Section 9.58 (Setting, Theorems 9.58.4 and 9.58.7), Section 9.69 (Definition 9.69.1, Proposition 9.69.2, Remark 9.69.11), Section 9.71 (Setting 9.71.6, Theorems 9.71.8 and 9.71.10, Corollary 9.71.11), Section 9.85 (Setting 9.85.11 and the claim after it, Lemma 9.85.12, Theorem 9.85.14), Section 9.86 (Setting, Remark 9.86.16), Section 9.87 (Theorem 9.87.5), Section 9.89 (Theorem 9.89.2), Section 9.95 (Corollary 9.95.11), Section 9.96 (Setting (H), Definition 9.96.1, Lemmas 9.96.3, 9.96.4, 9.96.6, 9.96.8 and 9.96.12, Construction 9.96.9, Propositions 9.96.10, 9.96.11, 9.96.13, 9.96.17, 9.96.20, 9.96.21 and 9.96.24, Theorems 9.96.14, 9.96.18 and 9.96.19, Corollary 9.96.22, Remark 9.96.25), Section 9.97 (Theorem 9.97.2), Section 9.98 (Corollary 9.98.12), Section 9.101 (Question 9.101.26, Corollary 9.101.27).
