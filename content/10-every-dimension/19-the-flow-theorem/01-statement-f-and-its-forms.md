---
title: Statement F and its forms
nodes: [SG0V10010J, SG0V101901, SG0V101902]
sources: [HSDer, EP, Abh56, Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Statement F and its forms

The method needs a flow at every point of the link where monomialization alone does not give property (R). These are the rank one valuations of positive corank all of whose derivations are bounded. At such a point a flow moves the point inside its own disc of indistinguishable points without changing the valuation (Section 8.4), and by Chapter 18 it is also the object that takes the place of maximal contact. This section restates Statement F, explains each of its hypotheses by an example that shows why it is there, and compares the form over F-finite fields, which is the form the book uses, with the form over perfect fields. It ends with four points of the running examples at which we check the hypotheses by hand.

Throughout the chapter $k$ is an F-finite field of characteristic $p > 0$ and $K/k$ is a function field, that is, a finitely generated field extension, with $n = \operatorname{trdeg}_kK$. For a valuation $v$ of $K$ trivial on $k$ we write $\operatorname{rr}(v)$ for the rational rank of $\Gamma_v$, $s(v) = \operatorname{trdeg}_k\kappa_v$, and $\operatorname{cork}(v) = n - \operatorname{rr}(v) - s(v)$ for the corank (Definition 4.3.1); by Abhyankar's inequality (Theorem 4.3.2) the corank is at least $0$, and $v$ is Abhyankar when it is $0$. When $v$ has rank one we fix an absolute value $|\cdot| = e^{-v(\cdot)}$. A Hasse-Schmidt map of $K$ is a ring homomorphism $\theta \colon K \to K[[t]]$, $\theta(g) = \sum_{m \ge 0}\theta_m(g)t^m$, with $\theta_0 = \mathrm{id}$ [HSDer]. In this chapter the letter $t$ is always the variable of Hasse-Schmidt maps. When a function field sits in the universal field $\hat\Omega = \kappa((t^{\mathbb R}))$ of Definition 5.2.2, we write $x$ for the element $t$ of $\hat\Omega$ and $x^q$ for $t^q$, so that the two uses of the letter do not meet.

### The statement

We recall the two notions that enter Statement F. A derivation $D \in \operatorname{Der}(K)$, that is, a derivation of $K$ over its prime field, is *bounded* for $v$ if $|Dg| \le C|g|$ for some $C \ge 0$ and all $g \in K$, and $v$ is *thick* if every $D \in \operatorname{Der}(K)$ is bounded (Definition 8.3.2, which is Definition 18.4.3). A Hasse-Schmidt map $\theta$ is an *approximate additive flow of radius* $\Lambda > 0$ if it satisfies the axioms (F1) to (F5) of Definition 8.3.3 (which is Definition 18.3.4): (F1) $|\theta_mg|\Lambda^m < |g|$ for $g \ne 0$ and $m \ge 1$; (F2) the group law $\theta_m\theta_l = \binom{m+l}{l}\theta_{m+l}$ holds up to an error bounded by $c_0|g|\Lambda^{-m-l}$ with a constant $c_0 < 1$; (F3) the radius $\Lambda$ is sharp; (F4) $|\theta_mg|\Lambda^m \to 0$ for each $g$; (F5) $\theta$ maps some $p$-basis of $K$ into $K[t]$. An *iterative* Hasse-Schmidt map, one with $\theta_m\theta_l = \binom{m+l}{l}\theta_{m+l}$ exactly, satisfies (F2) with $c_0 = 0$.

**Statement F (approximate additive flows).** For $n \ge 0$, $\mathrm F_n(k)$ is the following assertion. Let $K/k$ be a function field with $\operatorname{trdeg}_kK \le n$ and $v$ a nontrivial rank one valuation of $K$, trivial on $k$, that is thick and not Abhyankar: $\operatorname{rr}(v) + \operatorname{trdeg}_k\kappa_v < \operatorname{trdeg}_kK$. Then there are $\Lambda > 0$ and a Hasse-Schmidt map $\theta$ of $K$ that is an approximate additive flow of radius $\Lambda$ for $|\cdot|_v$.

Node: SG0V10010J · Lean: `Singularity.ApproximateAdditiveFlowOver`

This is the statement of Section 8.3, repeated word for word. As there, $\mathrm F_n(k)$ is about one field $k$ and all dimensions up to $n$, and when $p$ is fixed we write $\mathrm F_n$ for the assertion that $\mathrm F_n(k)$ holds for every F-finite field $k$ of characteristic $p$. A theorem that uses Statement F names the field and the dimension in its hypotheses ("assume $\mathrm F_n(k)$"). The book does not prove Statement F. Section 19.2 proves the cases that are known, and Section 19.3 says what a proof has to do.

### The hypotheses

Each hypothesis of Statement F is there for a reason that an example makes visible. We go through them in turn.

*Rank one.* The points of the link are rank one absolute values (Chapter 7), and the axioms (F1) to (F4) compare real numbers $|\theta_mg|\Lambda^m$ with $|g|$. For a valuation of higher rank there is no radius $\Lambda$ to speak of.

*Nontrivial.* The trivial absolute value admits no approximate additive flow. Indeed, let $|g| = 1$ for all $g \ne 0$ and let $\theta$ be a Hasse-Schmidt map. If $\Lambda \ge 1$, then (F1) forces $\theta_mg = 0$ for all $m \ge 1$, since $|\theta_mg|$ is $0$ or $1$; so $\theta$ is the identity, and (F3) fails for every $\Lambda_1 > \Lambda$. If $\Lambda < 1$, then for $\Lambda < \Lambda_1 < 1$ we have $|\theta_mg|\Lambda_1^m \le \Lambda_1^m < 1 = |g|$ for every $g \ne 0$ and $m \ge 1$, and (F3) fails again. The corank hypothesis already excludes this case: the trivial valuation has $\Gamma_v = 0$ and $\kappa_v = K$, so its corank is $n - 0 - n = 0$.

*Thick.* If some derivation is unbounded, the field has a terminal pair by Theorem 17.2.3, and Part IV uses that pair directly; the book has no use for a flow there. The arc valuation of the non-example after Definition 8.3.2 (Example 18.4.6) is such a point: it has corank $1$, and $\partial_y$ is unbounded. Thickness also has a structural meaning. By Proposition 18.4.4 it says that a $p$-basis of $K$ stays $p$-independent in the completion $\hat K$, so that $\hat K/K$ is separable. Conversely, a flow forces some derivation to be bounded: its first nonzero coefficient is a nonzero bounded derivation (Corollary 18.4.2). Statement F asks for flows only where all derivations are bounded.

*Positive corank.* At an Abhyankar point the coordinates of a monomial chart carry exact translations, and the radius of such a translation is attained. The simplest case is the translation $x \mapsto x + t$ on $(k(x), \operatorname{ord}_x)$ of the non-example after Definition 8.3.3 (Example 18.5.1): its natural radius $|x|$ is attained, so it is not an approximate flow for any $\Lambda$. At these points monomialization gives property (R) without flows (Chapter 13). Whether an Abhyankar point can carry an approximate additive flow at all is not known; it is Question 19.3.6, and we do not use an answer.

*F-finite ground field.* The axiom (F5) and the notion of thickness refer to $p$-bases and to $\operatorname{Der}(K)$, which are finite only when $K$ is F-finite, and $K$ is F-finite exactly when $k$ is (Theorem 3.2.4(c)). The ground fields of Part VI are F-finite and in general not perfect, so this is the form that the main theorem needs. Remark 19.1.3 explains why we cannot restrict to perfect fields.

### The perfect form

Over a perfect ground field the statement is simpler: $p$-bases of $K$ are separating transcendence bases (Proposition 3.2.5), and every Hasse-Schmidt map is $k$-linear. We give this form a name.

**Definition 19.1.1 (the perfect form).** For $n \ge 0$, $\mathrm F^{\mathrm{perf}}_n$ is the assertion that $\mathrm F_n(k)$ holds for every perfect field $k$ of characteristic $p$.

Node: SG0V101901 · Lean: `Singularity.ApproximateAdditiveFlowPerfectInDim`

*Example.* $\mathrm F^{\mathrm{perf}}_1$ holds: by Proposition 19.2.1 below, no point in transcendence degree at most $1$ satisfies the hypotheses of Statement F, so $\mathrm F_1(k)$ holds for every F-finite $k$, perfect or not.

*Non-example.* The assertion $\mathrm F_n(\mathbb F_p(s))$ is not part of $\mathrm F^{\mathrm{perf}}_n$: the field $\mathbb F_p(s)$ is F-finite, with $p$-basis $\{s\}$, but not perfect, and its function fields have Hasse-Schmidt maps that move $s$. What the perfect form does give for it is less direct: by Theorem 19.2.5, $\mathrm F_{n+1}(\mathbb F_p)$, which is part of $\mathrm F^{\mathrm{perf}}_{n+1}$, implies $\mathrm F_n(\mathbb F_p(s))$.

**Proposition 19.1.2 (Statement F gives its perfect form).** For every $n \ge 0$, [$\mathrm F_n$]{.unproved latex-cmd="hbwarn"} implies $\mathrm F^{\mathrm{perf}}_n$.

Node: SG0V101902 · Lean: `Singularity.ApproximateAdditiveFlowFFiniteInDim.perfect`

*Proof.* A perfect field $k$ is F-finite, with empty $p$-basis (Proposition 3.2.5). So $\mathrm F_n(k)$ is one of the assertions that make up $\mathrm F_n$. $\square$

Over a perfect field the flows given by Statement F have one more property: they are $k$-linear. Indeed, a function field $K$ over a perfect $k$ has a finite $p$-basis (Theorem 3.2.4(c)), and every Hasse-Schmidt map of $K$ fixes the perfect subfield $k$ pointwise (Theorem 3.3.5(d), or Lemma 18.2.3); the direct argument is in Section 8.3, before Definition 8.3.3. So $\theta(cg) = c\,\theta(g)$ for $c \in k$, and every coefficient $\theta_m$ is $k$-linear. Over an F-finite field that is not perfect a Hasse-Schmidt map need not fix $k$: on $k = \mathbb F_p(s)$ the map with $\theta(s) = s + t$ is a Hasse-Schmidt map of $k$ that moves $s$. Statement F does not ask that the flow fix $k$. The flows that the book constructs (Theorem 19.2.6) do fix $k$.

**Remark 19.1.3 (the converse is not known).** We do not know whether $\mathrm F^{\mathrm{perf}}_n$ implies $\mathrm F_n$. Theorem 19.2.5 shows that $\mathrm F^{\mathrm{perf}}_{n + r}$ implies $\mathrm F_n(k)$ for every field $k$ that is finitely generated, of transcendence degree $r$, over a perfect subfield. This does not cover all F-finite fields. Let $k = \mathbb F_p((s))$. It is F-finite of $p$-degree $1$: $k^p = \mathbb F_p((s^p))$ and $1, s, \dots, s^{p-1}$ is a basis of $k$ over $k^p$. Its largest perfect subfield is $\mathbb F_p$. Indeed, a perfect subfield $P$ satisfies $P = P^{p^e} \subseteq k^{p^e} = \mathbb F_p((s^{p^e}))$ for every $e$, and an element of all these fields has its support in $p^e\mathbb Z$ for all $e$, that is, in $\{0\}$; so $P \subseteq \mathbb F_p$. But $k$ is not finitely generated over $\mathbb F_p$, since $k$ is uncountable and a finitely generated extension of $\mathbb F_p$ is countable. So $k$ is finitely generated over none of its perfect subfields, and the dimension shift does not apply to it. Such fields are F-finite, so they are ground fields of the main theorem of Part VI, and this is why the book states Statement F over F-finite fields.

### Checking the hypotheses

The following example applies the discussion to four points. In each case we compute $\operatorname{rr}(v)$, $s(v)$ and the corank, decide thickness, and decide whether Statement F applies.

**Example 19.1.4 (checking the hypotheses).** (a) *The monomial point of E4.* Let $K = k(x, y)$ with the valuation $v$ of Example 4.1.6, $v(\sum c_{ij}x^iy^j) = \min\{i + j\sqrt2 : c_{ij} \ne 0\}$. Its value group is $\mathbb Z + \mathbb Z\sqrt2$, which has rational rank $\operatorname{rr}(v) = 2$ because $1$ and $\sqrt2$ are linearly independent over $\mathbb Q$. Its residue field is $k$: a quotient $f/g$ of value $0$ has leading monomials $c_fx^iy^j$ and $c_gx^iy^j$, and $f/g \equiv c_f/c_g$ modulo the maximal ideal (Example 4.1.6). So $s(v) = 0$ and $\operatorname{cork}(v) = 2 - 2 - 0 = 0$. The point is Abhyankar, and Statement F does not apply. It is thick (Example 18.4.7 for $k$ perfect), and the translations along $x$ and $y$ are exact and tight.

(b) *The arc valuation.* Let $k$ be perfect and let $v$ be the valuation of $K = k(x, y)$ of the non-example after Definition 8.3.2, given by $x \mapsto x$, $y \mapsto \sum_{j \ge 1}x^{j!} \in k[[x]]$. Its value group is $\mathbb Z$, its residue field is $k$, so $\operatorname{rr}(v) = 1$, $s(v) = 0$ and $\operatorname{cork}(v) = 1$. It is not thick: $\partial_y(y - s_N) = 1$ while $|y - s_N| = e^{-(N+1)!}$. Statement F does not apply, and Theorem 17.2.3 gives the terminal pair directly.

(c) *The corank one point.* Let $\ell_1 < \ell_2 < \cdots$ be the primes different from $p$, $q_m = 1 - 1/\ell_m$, and in $\hat\Omega$ put
$$x = t, \qquad y = \sum_{m \ge 1}x^{q_m},$$
and $K = k(x, y)$ with the restricted absolute value. This is the point of Example 17.2.6 and of Example 18.3.9. By Example 17.2.6(1) and (2), $y$ is transcendental over $k(x)$, $\operatorname{rr}(v) = 1$, $s(v) = 0$, and $\operatorname{cork}(v) = 1$; these two parts of the proof do not use that $k$ is perfect. If $k$ is perfect, $v$ is thick by Example 17.2.6(3). So Statement F applies, and a flow is known: the translation $y \mapsto y + t$ is an approximate additive flow of radius $e^{-1}$ (Example 18.3.9, and Example 19.2.7 below, which proves it for every F-finite $k$).

For an F-finite $k$ that is not perfect the point is thick as well; we give the argument, since Example 17.2.6 assumes $k$ perfect. Let $B_k$ be a finite $p$-basis of $k$. By Theorem 3.2.4(a), $B_k \cup \{x, y\}$ is a $p$-basis of $K$; let $\partial_x$, $\partial_y$ and $\partial_b$ ($b \in B_k$) be the dual basis of $\operatorname{Der}(K)$ (Theorem 3.3.4(a)). By the remark after Definition 8.3.2 it suffices to bound these. Note that $\partial_y$ kills $B_k$ and $x$, hence kills $k(x) = k(x)^p(B_k \cup \{x\})$ (Theorem 3.2.3(c)).

- *The derivation $\partial_y$.* Let $C_0$ be the algebraic closure of $k(x)$ in $\hat\Omega$. By Example 17.2.6(1), whose proof uses only the fundamental inequality and so holds for every $k$, $|y - \alpha| > e^{-1}$ for every $\alpha \in C_0$. For $f \in k(x)[Y]$ nonzero, factor $f = a\prod_i(Y - \alpha_i)$ over $C_0$, with each root repeated according to its multiplicity. Since $\partial_y$ kills $k(x)$, it acts on $k(x)[y]$ as $d/dY$, and the derivative of the factorization gives $\partial_yf(y)/f(y) = \sum_i(y - \alpha_i)^{-1}$, of absolute value less than $e$. The same bound for quotients follows from $\partial_y(f/h)/(f/h) = \partial_yf/f - \partial_yh/h$. So $|\partial_yg| \le e|g|$ for all $g \in K$.
- *The derivations $\partial_b$.* Let $\mathbb Z_{(p)}$ be the rationals with denominator prime to $p$. Since $\ell_m \ne p$, $K$ lies in the Hahn field $H = k((x^{\mathbb Z_{(p)}}))$. The derivation $\partial_b$ of $k$ extends coefficientwise to $D_b(\sum_qa_qx^q) = \sum_q\partial_b(a_q)x^q$, a derivation of $H$ (the coefficient of $x^q$ in a product is a finite sum $\sum_{q_1 + q_2 = q}a_{q_1}b_{q_2}$), whose support is contained in that of its argument, so $|D_bg| \le |g|$. Its restriction to $K$ is a derivation $K \to H$ with the same values as $\partial_b$ on the $p$-basis $B_k \cup \{x, y\}$: it is $1$ on $b$, $0$ on the other elements of $B_k$, and $0$ on $x$ and $y$, whose coefficients lie in $\mathbb F_p$. By the uniqueness in Theorem 3.3.4(a), with $M = H$, the restriction is $\partial_b$. So $|\partial_bg| \le |g|$.
- *The derivation $\partial_x$.* The Euler operator $E(\sum_qa_qx^q) = \sum_q\bar qa_qx^q$ of the proof of Example 17.2.6(3), with $\bar q$ the reduction of $q$ modulo $p$, is a derivation of $H$ with $|Eg| \le |g|$. It kills $k$, so on $K$ it agrees with $x\partial_x + y'\partial_y$ on the $p$-basis, where $y' = \sum_m\bar q_mx^{q_m}$, and hence $E = x\partial_x + y'\partial_y$ on $K$. As in Example 17.2.6(3), $|\partial_xg| \le e^{1 + 1/\ell_1}|g|$.

So $v$ is thick for every F-finite $k$, and Statement F applies.

(d) *A divisorial point.* Let $k = \mathbb F_p(s)$, $K = k(x, y, z)$ and $v = \operatorname{ord}_x$, the valuation of the prime divisor $x = 0$ of $\mathbb A^3_k$. Its value group is $\mathbb Z$ and its residue field is $k(y, z)$, so $\operatorname{rr}(v) = 1$, $s(v) = 2$ and $\operatorname{cork}(v) = 3 - 1 - 2 = 0$. It is thick by Proposition 18.4.5, but it is Abhyankar, and Statement F does not apply. Here $k$ is not perfect; by Theorem 19.2.5 the point can also be read over $\mathbb F_p$, as a valuation of a function field of transcendence degree $4$, with residue field of transcendence degree $3$, and it is still Abhyankar.

So among the four points only (c) is a point of Statement F. It is the only kind of point at which the book can write down a flow, and Section 19.2 explains why: $y$ is a tame coordinate in the sense of Theorem 19.2.6.

We have reached the precise form of Statement F that Parts VI and VII use, and we know that it contains its perfect form. The next section proves what can be proved about it.
