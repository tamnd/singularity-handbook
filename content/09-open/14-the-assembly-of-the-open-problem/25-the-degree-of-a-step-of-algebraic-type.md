---
title: "The degree of a step of algebraic type"
nodes: [SG0000001E]
sources: [Kap42, Kuh-book, San17, CM17, KK05, NS14]
status: drafted
drafted_by: writer
reviewed_by: []
---

## The degree of a step of algebraic type

Section 14.24 proves local uniformization of the two test valuations. Its key polynomials have degrees $\ell^n$ prime to $p$, and they have no limit key polynomial (Remark 14.24.15). This section asks whether these two properties give a general theorem, and which pairs of kernel K3 such a theorem reaches. We look at one step $E \subseteq E(t)$ and ask which polynomials over $E^h$ can carry the obstruction. The results are these.

1. Let $L$ be a henselian valued field whose residue field has the characteristic $p > 0$, and let $(c_n)$ be a pCs in $L$ of algebraic type with no limit in $L$. Then the least degree $d$ of a polynomial $P \in L[X]$ such that $\nu(P(c_n))$ is not eventually constant is a power $p^e$ with $e \ge 1$. Each such $P$ of degree $d$ is irreducible, and a root of $P$ generates an immediate extension of $L$ of degree $p^e$, so its defect is $p^e$ (Theorem 14.25.1). So the values of all polynomials of degree less than $p$ are eventually constant.
2. So a pCs without a limit in a henselian field is of transcendental type if the irreducible polynomials of degree $p^e$, $e \ge 1$, have eventually constant values (Corollary 14.25.2). For a step with the full group (Definition 14.14.3) this is a criterion for $\mathcal{D}_3$, and it gives local uniformization (Theorem 14.25.3).
3. In the classes of K3.a$^{\mathrm{w}}$, K3.b$^{\mathrm{w}}$ and K3.c$^{\mathrm{w}}$ of Definition 14.14.17, each step with the full group has a first witness of degree $p^e$ with $e \ge 1$, and a defect extension of degree $p^e$ of $E^h$ (Corollary 14.25.4).
4. For the prime $\ell = p$, the series $y_p$ of Remark 14.14.1 gives a ramified extension of degree $p$ over $k(u)$, and an immediate extension of degree $p$, with defect $p$, over the henselization of $k(u^{p^{-m}} : m \ge 1)$ (Example 14.25.5). This is what fails when a key polynomial has a degree divisible by $p$.

So the answer to the question of this section is the following. The general theorem along a tame immediate step is Theorem 14.25.3. Its conclusion is that the pair lies in $\mathcal{D}_3$, so it gives no pair of K3.a, K3.b or K3.c, because these classes lie outside $\mathcal{D}_3$ by Definition 14.9.8. The degrees $\ell^n$ of Section 14.24 come from ramification over a field with a smaller value group, and an immediate step has no room for them (Remark 14.25.6). The natural general statement for that situation is Question 14.14.15, and it stays open. No half of Definition 14.14.17 becomes proved.

### The setting

A pCs is indexed by $n \ge 0$ or by $n \ge 1$, as in Theorem 4.2.6. A pCs $(c_n)$ in a valued field $L$ is of transcendental type over $L$ if $\nu(P(c_n))$ is eventually constant for each $P \in L[X]$, and of algebraic type otherwise (Definition 3.58.1). In this section, an element $b$ is a limit of $(c_n)$ if $\nu(b - c_n) = \nu(c_{n+1} - c_n)$ for each large $n$. This is the notion of Theorem 4.2.6. Definition 3.58.1, part 2, asks the equality for all $n$, so a pCs with no limit in our sense has no limit in the sense of Definition 3.58.1. The limit $t$ of a step satisfies the equality for all $n$. We use Theorem 4.2.6 in the form that is recorded after it: [Kap42, Theorem 3] gives the extension as $L(a)$, where $a$ is a root of a polynomial of least degree whose values along $(c_n)$ are not eventually constant, and the valuation of $L(a)$ extends that of $L$ and makes $L(a)/L$ immediate. We use the lemma of Ostrowski in the form of Volume 3, Theorem 3.1.4, and the defect $n/(ef)$ of Volume 3, Definition 3.2.1. For the step with the full group and the class $\mathcal{D}_3$ we keep the setting of Section 14.14.

### The degree of the first witness

**Theorem 14.25.1 (the degree of a pCs of algebraic type).** Let $(L, \nu)$ be a henselian valued field whose residue field has the characteristic $p > 0$. Let $(c_n)$ be a pCs in $L$ of algebraic type with no limit in $L$. Let $d$ be the least degree of a polynomial $P \in L[X]$ such that $\nu(P(c_n))$ is not eventually constant. Then:

1. $d \ge 2$, and each $P \in L[X]$ of degree $d$ such that $\nu(P(c_n))$ is not eventually constant is irreducible.
2. For each such $P$ and each root $a$ of $P$ in an algebraic closure of $L$, the extension $L(a)/L$ is immediate, of degree $d$, and its defect is $d$.
3. $d = p^e$ with $e \ge 1$. In particular $\nu(Q(c_n))$ is eventually constant for each $Q \in L[X]$ of degree less than $p$.

Status: proved here, given Theorem 4.2.6 ([Kap42, Theorem 3]), Theorem 4.2.11, part 4, and Volume 3, Theorem 3.1.4 (Ostrowski, from [Kuh-book]). The statement is known in substance (Remark 14.25.8), and we do not claim that it is new.

Lean: not in Lean.

*Proof.* (1) Constants have constant values, so $d \ge 1$. Put $\delta_n = \nu(c_{n+1} - c_n)$. By the definition of a pCs, $(\delta_n)$ is strictly increasing, and $\nu(c_m - c_n) = \delta_n$ for $m > n$, because $c_m - c_n = (c_m - c_{n+1}) + (c_{n+1} - c_n)$ and $\nu(c_m - c_{n+1}) > \delta_n$ for $m > n + 1$. Assume that $d = 1$, with $P = \alpha(X - b)$, $\alpha \ne 0$ and $b \in L$. Then $\nu(c_n - b)$ is not eventually constant. If $\nu(c_m - b) < \delta_m$ for some $m$, then for each $n > m$ we have $c_n - b = (c_n - c_m) + (c_m - b)$ with $\nu(c_n - c_m) = \delta_m > \nu(c_m - b)$, so $\nu(c_n - b) = \nu(c_m - b)$, and the value is eventually constant. So $\nu(c_n - b) \ge \delta_n$ for each $n$. If $\nu(c_n - b) > \delta_n$ for some $n$, then $c_{n+1} - b = (c_{n+1} - c_n) + (c_n - b)$ has the value $\delta_n < \delta_{n+1}$, which contradicts the inequality at $n + 1$. So $\nu(b - c_n) = \delta_n = \nu(c_{n+1} - c_n)$ for each $n$, and $b \in L$ is a limit of $(c_n)$. The hypothesis excludes this. So $d \ge 2$. Let $P$ have the degree $d$, with $\nu(P(c_n))$ not eventually constant. If $P = P_1P_2$ with $\deg P_1, \deg P_2 \ge 1$, then both degrees are less than $d$. So $\nu(P_1(c_n))$ and $\nu(P_2(c_n))$ are eventually constant, and so is their sum $\nu(P(c_n))$. This is false, so $P$ is irreducible.

(2) Since $P$ is irreducible of degree $d$, $L(a)$ is $L$-isomorphic to $L[X]/(P)$, and $[L(a) : L] = d$. Since $P$ has the least degree, [Kap42, Theorem 3], in the form recorded after Theorem 4.2.6, gives a valuation of $L(a)$ that extends $\nu$ and makes $L(a)/L$ immediate. Since $L$ is henselian, $\nu$ has only one extension to $L(a)$ (Theorem 4.2.11, part 4). So for this extension the ramification index and the residue degree are $1$, and the defect is $d/(1 \cdot 1) = d$.

(3) By Volume 3, Theorem 3.1.4, applied to $L(a)/L$ with the ramification index and the residue degree $1$, we have $d = p^\mu$ for an integer $\mu \ge 0$. By part 1, $d \ge 2$, so $\mu \ge 1$. Put $e = \mu$. By the choice of $d$, each $Q$ of degree less than $d$ has an eventually constant value along $(c_n)$, and $p \le p^e = d$. $\square$

If the residue field has the characteristic $0$, Volume 3, Theorem 3.1.4, gives $d = 1$ in part 3, against part 1. So in that case each pCs of algebraic type in a henselian field has a limit in the field. This is the classical fact behind [HMOS, Proposition 8.10] and [San17, Corollary 5.2] (Remark 14.25.8).

**Corollary 14.25.2 (a tame criterion over a henselian field).** Let $(L, \nu)$ be a henselian valued field whose residue field has the characteristic $p > 0$, and let $(c_n)$ be a pCs in $L$ with no limit in $L$. Assume that for each $e \ge 1$ and each irreducible $P \in L[X]$ of degree $p^e$ the value $\nu(P(c_n))$ is eventually constant. Then $(c_n)$ is of transcendental type over $L$.

Status: proved here, given Theorem 14.25.1.

Lean: not in Lean.

*Proof.* If $(c_n)$ were of algebraic type, Theorem 14.25.1 would give an irreducible polynomial of degree $p^e$ with $e \ge 1$ whose value is not eventually constant. $\square$

The corollary applies to any henselian base. It applies to each step $N_{j-1} \subseteq N_j$ of Definition 14.14.14 with a pCs that has no limit in $N_{j-1}$. So part 2 of that definition can be tested on the irreducible polynomials of degree $p^e$ with $e \ge 1$ only. It gives nothing on the local uniformization of a tower, which is Question 14.14.15.

### Steps with the full group

**Theorem 14.25.3 (the tame step criterion).** Let $(F, \nu) \in \mathcal{K}_3(k)$, and let $(E, t)$ be a step with the full group. Let $(c_n)_{n \ge 1}$ be a pCs in $E$ with the limit $t$ whose values $\nu(t - c_n)$ are cofinal in $\nu(t - E)$. Such a pCs exists. These conditions are equivalent.

1. The approximation type of $t$ over $E$ is transcendental.
2. $(c_n)$ is of transcendental type over $E^h$.
3. For each $e \ge 1$ and each irreducible $P \in E^h[X]$ of degree $p^e$, the value $\nu(P(c_n))$ is eventually constant.

If they hold, then $(E, t)$ is a witness, $(F, \nu) \in \mathcal{D}_3$, and $\nu$ has local uniformization.

Status: proved here, given Theorem 14.14.7, Lemmas 3.58.4, 3.58.5 and 14.14.6 and Theorem 14.25.1. The claim of local uniformization has the status of Lemma 14.9.4, with the cited input [CP19, Theorem 1.1] and [CJS20, Corollary 0.4] of Theorem 3.48.7.

Lean: not in Lean.

*Proof.* The proof of Theorem 14.14.7, part 2, builds such a pCs from Lemma 14.14.6. It uses only that $\nu$ has rank one and that $\nu(t - E)$ has no largest element.

(1) implies (2). By Lemma 3.58.4, part 2, each pCs in $E$ with the limit $t$ whose distances are cofinal in $\nu(t - E)$ is of transcendental type over $E$. By Lemma 3.58.5, part 3, $(c_n)$ is of transcendental type over $E^h$.

(2) implies (3). This is clear.

(3) implies (1). Assume that the type is not transcendental. By Theorem 14.14.7, case 2 holds. So $(c_n)$ is of algebraic type over $E^h$. It has no limit in $E^h$ in the sense of this section, by the following argument. Put $\gamma_n = \nu(t - c_n) = \nu(c_{n+1} - c_n)$. The element $t$ is transcendental over $E$, so $t \notin E^h$, and $\nu(t - E^h) = \nu(t - E)$ by Lemma 3.58.5, part 1. If $b \in E^h$ has $\nu(b - c_n) = \gamma_n$ for each large $n$, then $\nu(t - b) \ge \min(\nu(t - c_n), \nu(c_n - b)) = \gamma_n$ for each large $n$. But $\nu(t - b) \in \nu(t - E)$, this set has no largest element (Lemma 14.14.6), and the $\gamma_n$ are cofinal in it, so some $\gamma_n$ with large $n$ is larger than $\nu(t - b)$. This is a contradiction. The field $E^h$ is henselian (Theorem 4.2.11, part 1), and its residue field is $k$, which has the characteristic $p$. Theorem 14.25.1, applied to $L = E^h$, gives an irreducible $P \in E^h[X]$ of degree $p^e$ with $e \ge 1$ such that $\nu(P(c_n))$ is not eventually constant. This contradicts (3).

The last claim is Theorem 14.14.7, part 1, with Lemma 14.9.4. $\square$

Theorem 14.25.3 is the general theorem along a tame immediate step: if the obstruction cannot sit in a polynomial of degree $p^e$, the step is a witness. It gives local uniformization only through $\mathcal{D}_3$. So it proves no pair of K3.a, K3.b or K3.c, because Definition 14.9.8 puts these pairs outside $\mathcal{D}_3$.

**Corollary 14.25.4 (the wild halves).** Let $(F, \nu)$ be a pair of the class of K3.a$^{\mathrm{w}}$, K3.b$^{\mathrm{w}}$ or K3.c$^{\mathrm{w}}$ (Definition 14.14.17). Let $(E, t)$ be a step with the full group of $(F, \nu)$, and let $(c_n)$ be as in Theorem 14.25.3. Then there is an integer $e \ge 1$ with these properties.

1. For each $Q \in E^h[X]$ of degree less than $p^e$, the value $\nu(Q(c_n))$ is eventually constant.
2. There is an irreducible $P \in E^h[X]$ of degree $p^e$ such that $\nu(P(c_n))$ is not eventually constant.
3. For each such $P$ and each root $a$ of $P$, the extension $E^h(a)/E^h$ is immediate of degree $p^e$, with the defect $p^e$.

Status: proved here, given Corollary 14.14.8, part 3, Theorem 14.14.7, Lemmas 3.58.5 and 14.14.6 and Theorem 14.25.1.

Lean: not in Lean.

*Proof.* The pair is not in $\mathcal{D}_3$. By Corollary 14.14.8, part 3, the approximation type of $t$ over $E$ is algebraic. By Theorem 14.14.7, part 2, $(c_n)$ is of algebraic type over $E^h$. As in the proof of Theorem 14.25.3, it has no limit in $E^h$ in the sense of this section. Theorem 14.25.1, applied to $L = E^h$, gives the claims with $p^e = d$. $\square$

So in the wild halves, the obstruction of each step with the full group is a polynomial of degree $p^e$ with $e \ge 1$ that generates a defect extension of $E^h$. The note after Definition 14.14.17 says that a defect is present. Corollary 14.25.4 adds the degree of the first witness and the irreducibility. A hypothesis that excludes polynomials of degree $p^e$, such as degrees prime to $p$ in item 2 of Remark 14.24.15, puts the pair in $\mathcal{D}_3$ by Theorem 14.25.3, so it cannot reach these classes.

### The prime $\ell = p$

**Example 14.25.5 (a key polynomial of degree $p$ becomes a defect).** Let $G = \mathbb{Z}[1/p]$, and keep the Hahn field $H_G$, the algebraic closure $\Omega$ and the henselizations inside $\Omega$ of the setting of Section 14.14. Put $L_p = k(u^{p^{-m}} : m \ge 1) \subseteq H_G$, and

$$y = y_p = \sum_{i \ge 1}u^{1 - p^{-i}} \in H_G, \qquad s_n = \sum_{i = 1}^nu^{1 - p^{-i}} \in L_p, \qquad f = X^p - u^{p-1}X - u^{p-1} \in k(u)[X].$$

Then:

1. $f(y) = 0$, and $k(u, y)/k(u)$ has the degree $p$, with the ramification index $p$, the residue degree $1$ and no defect (Remark 14.14.1).
2. $\nu(y - b) < 1$ for each $b \in h(L_p)$. In particular $y \notin h(L_p)$. The set $\nu(y - h(L_p))$ has no largest element, and its supremum is $1$.
3. $(s_n)$ is a pCs in $L_p$ with the limit $y$. It has no limit in $h(L_p)$, and $\nu(f(s_n)) = p - p^{-n}$. So it is of algebraic type over $h(L_p)$.
4. $f$ is irreducible over $h(L_p)$, and $h(L_p)(y)/h(L_p)$ is immediate of degree $p$, with the defect $p$. The least degree $d$ of Theorem 14.25.1 for $(s_n)$ over $h(L_p)$ is $p$. So $\nu(Q(s_n))$ is eventually constant for each $Q \in h(L_p)[X]$ of degree less than $p$.

Status: proved here, given Remark 14.14.1, Theorem 4.2.11, the note after Theorem 4.2.7 (Krull), Volume 3, Theorem 3.1.4, and Theorem 14.25.1. The example is a classical type of defect extension, and we do not claim that it is new.

Lean: not in Lean.

*Proof.* The support of $y$ is the increasing sequence $1 - p^{-i}$ in $G$, so $y \in H_G$.

(1) This is Remark 14.14.1.

(2) The Hahn field $H_G$ is a maximal valued field, so it is henselian (Krull, see the note after Theorem 4.2.7). So $h(L_p) \subseteq H_G$, by the setting of Section 14.14. For $m \ge 0$ put $v = u^{p^{-m}}$. Each element of $k(v)$ lies in the Laurent series field $k((v)) \subseteq H_G$, so its support lies in $p^{-m}\mathbb{Z}$. Each $c \in L_p$ lies in $k(u^{p^{-m}})$ for some $m$, so its support lies in $p^{-m}\mathbb{Z}$. Let $b \in h(L_p)$ with $\nu(y - b) \ge 1$. The valuation has rank one, so $L_p$ is dense in $h(L_p)$ (Theorem 4.2.11, part 3). Take $c \in L_p$ with $\nu(b - c) > 1$. Then $\nu(y - c) \ge 1$. The value of a Hahn series is its least exponent, so $y$ and $c$ have the same coefficient at each exponent less than $1$. So the support of $c$ contains $1 - p^{-i}$ for each $i \ge 1$. Let $m$ be such that the support of $c$ lies in $p^{-m}\mathbb{Z}$. For $i > m$ the number $p^m(1 - p^{-i}) = p^m - p^{m-i}$ is not an integer. This is a contradiction. So $\nu(y - b) < 1$. The elements $y - s_n = \sum_{i > n}u^{1 - p^{-i}}$ have the values $1 - p^{-n-1}$, which lie in $\nu(y - h(L_p))$ and tend to $1$. This gives the last claim.

(3) For $m > n$ we have $\nu(s_m - s_n) = 1 - p^{-n-1}$, and this is strictly increasing in $n$. So $(s_n)$ is a pCs. Since $\nu(y - s_n) = 1 - p^{-n-1} = \nu(s_{n+1} - s_n)$, $y$ is a limit of it. Let $b \in h(L_p)$ be a limit. Then for each large $n$ we get $\nu(y - b) \ge \min(\nu(y - s_n), \nu(s_n - b)) = 1 - p^{-n-1}$. So $\nu(y - b) \ge 1$, against part 2. Since $f(y) = 0$ and the $p$-th power map is additive in characteristic $p$, we have

$$f(s_n) = f(s_n) - f(y) = (s_n - y)^p - u^{p-1}(s_n - y).$$

Put $\gamma = \nu(s_n - y) = 1 - p^{-n-1}$. The two terms have the values $p\gamma$ and $p - 1 + \gamma$, and $p\gamma < p - 1 + \gamma$ because $(p - 1)\gamma < p - 1$. So $\nu(f(s_n)) = p\gamma = p - p^{-n}$, which is strictly increasing. So $(s_n)$ is of algebraic type over $h(L_p)$.

(4) Put $n_0 = [h(L_p)(y) : h(L_p)]$. Since $f(y) = 0$, $n_0 \le p$, and by part 2, $n_0 \ge 2$. The field $h(L_p)(y)$ lies in $H_G$, so its value group lies in $G$. The value group of $L_p$ is $G$, because $\nu(u^{p^{-m}}) = p^{-m}$, and $h(L_p)$ has the same value group (Theorem 4.2.11, part 2). So the ramification index of $h(L_p)(y)/h(L_p)$ is $1$. The residue field of $H_G$ is $k$, so the residue degree is $1$. By Volume 3, Theorem 3.1.4, $n_0$ is a power of $p$. With $2 \le n_0 \le p$ this gives $n_0 = p$. So $f$ is the minimal polynomial of $y$ over $h(L_p)$, and it is irreducible. The extension is immediate of degree $p$, and its defect is $p$. By part 3, Theorem 14.25.1 applies to $(s_n)$ over $h(L_p)$. Its degree $d$ is a power of $p$ greater than $1$, and $d \le \deg f = p$ by part 3. So $d = p$. $\square$

Example 14.25.5 shows precisely what fails for a degree divisible by $p$. Over $k(u)$ the minimal polynomial $f$ of $y_p$ has the degree $p$, and its step is a ramification of index $p$, like the step of degree $\ell$ of the first key polynomial of $y_\ell$ in Proposition 14.23.1. The field $L_p$ contains all $u^{p^{-m}}$, so it absorbs the ramification. For $\ell \ne p$ the same absorption leaves a step of transcendental type (Corollary 14.14.12 and Theorem 14.14.13). For $\ell = p$ it leaves the immediate extension of part 4, of degree $p$ and with defect $p$. In the language of key polynomials, the approximations $X - s_n$ of degree $1$ have no last element, and the next polynomial $f$, of degree $p$, is the place of a limit key polynomial. The series $y_p$ is algebraic over $k(u)$, so this example is a model of one step. It is not a pair of $\mathcal{K}_3(k)$.

### Remarks

**Remark 14.25.6 (the structural reason of Section 14.24).** The key polynomials $Q_n$ of Proposition 14.23.1 live over subfields of $H_{G_1}$ that contain $u$, and their values $\beta_n$ lie outside the value group of the base (Remark 14.23.8, item 1). So each new key polynomial adds a ramification of index $\ell$. Since $\ell \ne p$, each such step is tame, and no step has a defect. This is the reason why there is no limit key polynomial. The same condition $\ell \ne p$ makes the constant term $E_n(0, 0) = \ell^{\ell^{n-1}}$ of Lemma 14.24.1 a unit.

A step with the full group is different. There $E(t)/E$ is immediate, so no polynomial over $E$ can add ramification. If the type is transcendental, the approximations $X - c$ of degree $1$ already fix all values (Lemma 3.58.4, part 1). If the type is algebraic, the first polynomial whose value is not fixed has the degree $p^e$ with $e \ge 1$ (Corollary 14.25.4). So an immediate step has no key polynomial of degree greater than $1$ and prime to $p$ at the place of the obstruction. The degrees prime to $p$ of Section 14.24 belong to a step over a base with a smaller value group, as in the towers of Theorem 14.14.13 and Definition 14.14.14. The general theorem in that form is Question 14.14.15. It would need statements 1 and 2 of Remark 14.14.16, or a monomialization in the style of Section 14.24 for a general tame tower. Items 1, 3 and 5 of Remark 14.24.15 are specific to the test valuations, so the proof of Theorem 14.24.11 does not give such a monomialization.

Status: a remark.

**Remark 14.25.7 (the six halves).** Theorem 14.25.3 and Corollary 14.25.4 decide no half of Definition 14.14.17.

1. K3.a$^{\mathrm{w}}$, K3.b$^{\mathrm{w}}$ and K3.c$^{\mathrm{w}}$. Each pair of these classes has a step with the full group, and by Corollary 14.25.4 each such step has a defect extension of $E^h$ of degree $p^e$, $e \ge 1$, from a first witness of degree $p^e$. A proof of these halves must treat this defect. Neither Section 14.24 nor this section does so. Section 14.26 divides the defect of degree $p$, the case $e = 1$, into dependent and independent defect (Theorem 14.26.5). For an independent step it puts a root of a first witness into $h(F)$ and reduces the step to a finite extension of $F$ inside $h(F)$ and the descent HD (Theorem 14.26.10 and Corollary 14.26.11). It does not prove these halves (Question 14.26.18). Section 14.27 gives a pair of part 1 with a step of this kind, $e = 1$ and dependent, that lies in $\mathcal{D}_3$ (Theorem 14.27.4), and it does not decide whether the classes of these halves are empty (Remark 14.27.8).
2. K3.a$^{\mathrm{nf}}$, K3.b$^{\mathrm{nf}}$ and K3.c$^{\mathrm{nf}}$. The pairs have no step with the full group, so Theorem 14.25.3 does not apply. Corollary 14.25.2 applies to the steps of a tower, but the local uniformization of a tame tower is Question 14.14.15, which is open. Section 14.24 answers it for the two test pairs only.

So K3.a, K3.b, K3.c, kernel K3, kernel G, kernel P and Target T0 stay open.

Status: a remark.

**Remark 14.25.8 (the literature).** We compare with the results that we read. Remark 14.23.9 lists the others.

1. [HMOS, Proposition 8.6] says that a certain numerical character $\delta$ of a limit key polynomial has the form $p^e$, and [HMOS, Proposition 8.10] says that for $\delta = 1$, in particular in residue characteristic $0$, the values of the key polynomials are unbounded. Theorem 14.25.1 is the same phenomenon in the language of pseudo Cauchy sequences. We did not check that the polynomials of Theorem 14.25.1 satisfy the axioms of [HMOS, Definition 3.11], so we use [HMOS] for comparison only. Its numbering is that of the arXiv version 6.
2. [San17, Proposition 5.1] says that over a defectless field of rank one there is a $1$-complete set of key polynomials indexed by a finite set or by $\mathbb{N}^*$, so there is no limit key polynomial, and [San17, Corollary 5.2] gives the same in residue characteristic $0$. This is the converse direction of Theorem 14.25.1: without a defect there is no obstruction of degree $p^e$. We use the numbering of the arXiv version, where the sections start at $0$.
3. [CM17, Definition 1.2 and Theorem 7.1] reduce the order of a hypersurface along a valuation of defect zero, given embedded local uniformization in dimension $m - 1$. Remark 14.23.9, item 2, explains why this needs embedded local uniformization in dimension 4 for our fields. The defect in [CM17] is the defect of a finite extension of a rational function field, and we did not compare it with the extension $E^h(a)/E^h$ of Corollary 14.25.4.
4. [KK05] treats Abhyankar valuations. A pair of $\mathcal{K}_3(k)$ has the rational rank $r \le 2$ and the residue field $k$, so $r < 4$ and it is not an Abhyankar valuation. We did not read the papers of F.-V. Kuhlmann on the elimination of ramification for this section, and we use nothing from them. Section 14.26 compares its results with [ER2] and with other papers of Kuhlmann (Remarks 14.26.15 and 14.26.16).
5. [NS14] reduces local uniformization to rank one, and the pairs of $\mathcal{K}_3(k)$ already have rank one.

Status: a remark.

### Exercises

1. In Theorem 14.25.1, show that the conclusion of part 1 holds without the hypothesis that $L$ is henselian, and that parts 2 and 3 need it only through the uniqueness of the extension of $\nu$ and through Volume 3, Theorem 3.1.4.
2. For $p = 2$, compute the first four elements of $(s_n)$ of Example 14.25.5, and check that $\nu(f(s_n)) = 2 - 2^{-n}$ for $n = 1, 2, 3$.
3. In Example 14.25.5, show that $s_n \notin k(u)$ for $n \ge 1$, and explain with Remark 14.14.1 why the extension $k(u, y)/k(u)$ has no defect, while $h(L_p)(y)/h(L_p)$ has the defect $p$.
4. Let $L$ be henselian with residue characteristic $p$, and let $P \in L[X]$ be irreducible of degree $d$ prime to $p$ with $d \ge 2$. Show with Theorem 14.25.1 that $P$ is not a polynomial of least degree with a value that is not eventually constant along a pCs without a limit in $L$.
5. Explain why Theorem 14.25.3 does not give local uniformization for the test valuations, although they have steps with the full group (Corollary 14.14.5).

### What this section does not prove

- It does not decide whether the test valuations of Examples 14.9.20 and 14.9.22 lie in $\mathcal{D}_3$.
- It does not give a pair of $\mathcal{K}_3(k)$ whose steps with the full group have a defect, and it does not show that the classes of K3.a$^{\mathrm{w}}$, K3.b$^{\mathrm{w}}$ or K3.c$^{\mathrm{w}}$ are not empty. Theorem 14.27.4 gives a pair of $\mathcal{K}_3(\bar{\mathbb{F}}_p)$ with one such step, and this pair lies in $\mathcal{D}_3$.
- It does not answer Question 14.14.15, and it does not prove statements 1 and 2 of Remark 14.14.16.
- It does not prove kernel K3, K3.a, K3.b, K3.c, any of the six statements of Definition 14.14.17, kernel G, kernel P or Target T0.
- Nothing in this section is in Lean.

### Status

- Theorem 14.25.1: proved here, given Theorem 4.2.6 ([Kap42, Theorem 3]), Theorem 4.2.11, part 4, and Volume 3, Theorem 3.1.4. Known in substance.
- Corollary 14.25.2: proved here, given Theorem 14.25.1.
- Theorem 14.25.3: proved here, given Theorem 14.14.7, Lemmas 3.58.4, 3.58.5 and 14.14.6 and Theorem 14.25.1. The claim of local uniformization has the status of Lemma 14.9.4.
- Corollary 14.25.4: proved here, given Corollary 14.14.8, Theorem 14.14.7, Lemmas 3.58.5 and 14.14.6 and Theorem 14.25.1.
- Example 14.25.5: proved here, given Remark 14.14.1, Theorem 4.2.11, the note after Theorem 4.2.7, Volume 3, Theorem 3.1.4, and Theorem 14.25.1.
- Remarks 14.25.6 to 14.25.8: remarks.
- An outside expert has not read this section. Nothing is in Lean.

### Notes and references

Theorem 14.25.1 combines the theorem of Kaplansky on pseudo Cauchy sequences of algebraic type with the lemma of Ostrowski. The bound $d \ge 2$ is the argument that is recorded after Theorem 4.2.6, and we give it in full. Example 14.25.5 uses the equation $y^p = u^{p-1}(1 + y)$ of Remark 14.14.1.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Theorem 3, through Theorem 4.2.6, in Theorem 14.25.1.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the lemma of Ostrowski, through Volume 3, Theorem 3.1.4, in Theorem 14.25.1 and Example 14.25.5.
- [HMOS] F. J. Herrera Govantes, W. Mahboub, M. A. Olalla Acosta and M. Spivakovsky, Key polynomials for simple extensions of valued fields, arXiv 1406.0657, version 6. Used: Propositions 8.6 and 8.10 and Definition 3.11, for comparison only, in Remark 14.25.8.
- [San17] J.-C. San Saturnino, Defect of an extension, key polynomials and local uniformization, J. Algebra 481 (2017), 91-119, arXiv 1412.7697. Used: Proposition 5.1 and Corollary 5.2, in the numbering of the arXiv version, for comparison only, in Remark 14.25.8.
- [CM17] S. D. Cutkosky and H. Mourtada, Defect and local uniformization, arXiv 1711.02726. Used: Definition 1.2 and Theorem 7.1, for comparison only, in Remark 14.25.8.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. 38 (2005). Used: the class of Abhyankar valuations, for comparison only, in Remark 14.25.8.
- [NS14] J. Novacoski and M. Spivakovsky, Reduction of local uniformization to the rank one case, arXiv 1204.4751. Used: for comparison only, in Remark 14.25.8.
