---
title: Monomialization of a valuation
nodes: [SG0V101301, SG0V10010H, SG0V101302, SG0V101303, SG0V101304, SG0V101305, SG0V101306, SG0V101307, SG0V101308, SG0V101309, SG0V10130A, SG0V10130B]
sources: [Mat, Abh56, Kap42, Zar40, KK05, Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Monomialization of a valuation

The route in this section follows the anonymous Lean proof posted by Bhatt and Kollár [Anon26].

Local uniformization asks for a regular model at the centre of a valuation. The method of this book needs more. At a point of the link (Chapter 7) it needs coordinates in which finitely many given functions are monomials times units, because property (R) of Section 8.4 is read off from monomials. The proof of that property needs more again. It goes by induction on the transcendence degree, and charts of a subfield must then extend to charts of the larger field. This works only if each chart is tied to a given affine model, and the tie is the condition of monomial denominators of Definition 13.1.6. This section states the three levels (local uniformization, Statement M, and local monomialization, LM), proves that LM implies Statement M and that Statement M implies local uniformization of rank one valuations, and treats the trivial case.

### Standing conventions

The conventions of Part IV are fixed here and hold in Chapters 13 to 17. The field $k$ is perfect of characteristic $p$; Section 17.6 is the only place where $k$ is merely F-finite. Valuations are of rank one and are written multiplicatively as real absolute values $|\cdot|$ that are trivial on $k$; the additive form $v = -\log|\cdot|$ is used when exponents are clearer. For a field $K$ with such an absolute value we write $\mathcal O_K = \{a : |a| \le 1\}$, $\mathfrak m_K = \{a : |a| < 1\}$, $\kappa_K = \mathcal O_K/\mathfrak m_K$ and $|K^\times| \subseteq \mathbb R_{>0}$ for the value group. A *valued function field* over $k$ is a field $K$ finitely generated over $k$ together with a real absolute value on $K$ that is trivial on $k$; the absolute value may be trivial on $K$.

All fields of Part IV live in one big field. We fix an algebraically closed field $\kappa \supseteq k$ of infinite transcendence degree over $k$ and put $\Omega = \kappa((t^{\mathbb R}))$, the Hahn field of Definition 5.2.2, with $|a| = e^{-\operatorname{ord}(a)}$, where $\operatorname{ord}(a)$ is the least element of the support of $a$. It is algebraically closed and complete, and its absolute value is trivial on $\kappa$ (Section 5.1). For a subfield $F \subseteq \Omega$ we write $F^h$ for its henselization inside $\Omega$ and $\operatorname{dist}(z, F) = \inf_{c \in F}|z - c|$ for $z \in \Omega$. Discs are $D^-(z, \rho) = \{w : |w - z| < \rho\}$ and $D(z, \rho) = \{w : |w - z| \le \rho\}$. The letter $q$ always denotes a power $p^j$. For $a \in \mathbb Z^r$ we write $a \ge 0$ if all $a_i \ge 0$, and we call $a$ *positive*, written $a > 0$, if all $a_i \ge 1$.

### Invariants

A valuation of a function field has three numerical invariants, and the shape of a good coordinate system depends on all three. Compare three absolute values on $k(x, y)$. The monomial absolute value E4 of Example 2.6.4, $|\sum c_{ij}x^iy^j| = \max\{e^{-(i + j\sqrt2)} : c_{ij} \ne 0\}$, needs two coordinates $x$ and $y$ whose values are independent, and nothing else. The absolute value $|g| = e^{-\operatorname{ord}_xg(x, f(x))}$ obtained by substituting a power series $f \in xk[[x]]$ transcendental over $k(x)$ for $y$ has value group $e^{\mathbb Z}$ and residue field $k$; one coordinate carries the values, and the other coordinate, $y$, carries neither a new value nor a new residue. The absolute value $e^{-\operatorname{ord}_x}$ of the divisor $x = 0$ has value group $e^{\mathbb Z}$ and residue field $k(\bar y)$; here $y$ is a residue coordinate.

**Definition 13.1.1 (function field in $\Omega$; rational rank, residue transcendence degree, corank).** A *function field in $\Omega$* is a subfield $K \subseteq \Omega$, finitely generated over $k$, on which $|\cdot|$ is nontrivial. For a valued function field $K$, in $\Omega$ or not, put
$$\operatorname{rr}(K) = \dim_{\mathbb Q}(|K^\times| \otimes \mathbb Q), \qquad s(K) = \operatorname{trdeg}_k\kappa_K, \qquad \operatorname{cork}(K) = \operatorname{trdeg}_kK - \operatorname{rr}(K) - s(K).$$
These are the *rational rank*, the *residue transcendence degree* and the *corank* of $K$.

Node: SG0V101301 · Lean: `Singularity.Monomialization.corank`

Lean: the function field is `Singularity.Monomialization.IsFunctionFieldIn`, and rr and s are `Singularity.Charts.ratRank` and `Singularity.Charts.residueTrdeg`.

By Abhyankar's inequality (Section 4.3), $\operatorname{rr}(K) + s(K) \le \operatorname{trdeg}_kK$, so the corank is a nonnegative integer. A subfield of $\Omega$ is always given the restriction of the absolute value of $\Omega$.

*Examples.* For E4 the value group is $e^{-(\mathbb Z + \mathbb Z\sqrt2)}$, of rational rank $2$, and the residue field is $k$ (Example 4.1.6); so $\operatorname{rr} = 2$, $s = 0$ and the corank is $0$. For the arc absolute value $|g| = e^{-\operatorname{ord}_xg(x, f(x))}$ above, $g(x, f(x)) \ne 0$ for $g \ne 0$ because $f$ is transcendental over $k(x)$, so this is an absolute value on $k(x, y)$. Its value group is $e^{\mathbb Z}$, since $|x| = e^{-1}$. If $|g/h| = 1$, then $g(x, f(x))$ and $h(x, f(x))$ have the same order $m$, and the residue of $g/h$ is the quotient of their coefficients of $x^m$, an element of $k$. So $\operatorname{rr} = 1$, $s = 0$ and the corank is $1$. For $e^{-\operatorname{ord}_x}$ on $k(x, y)$ the residue field is $k(\bar y)$, so $\operatorname{rr} = 1$, $s = 1$ and the corank is $0$. The three are embedded in $\Omega$ by Proposition 13.1.10 below; for E4 one can take $x \mapsto t$, $y \mapsto t^{\sqrt2}$.

*Non-example.* The trivial absolute value on $k(x, y)$ does not define a function field in $\Omega$. It has $\operatorname{rr} = 0$, $s = 2$ and corank $0$, and Proposition 13.1.9 treats it separately. By Lemma 14.1.2 a function field in $\Omega$ has transcendence degree at least $1$, since an absolute value trivial on $k$ is trivial on every algebraic extension of $k$.

### Statement M

We restate Statement M of Section 8.3 without change; an affine model in $V$ is a finitely generated $k$-subalgebra of $V$ with fraction field $K$ (Definition 8.3.1). The statement is made over an F-finite field $k$; in Part IV it is proved over perfect fields only, by Theorem 17.5.1, and there under Statements X and T.

**Statement 13.1.2 (Statement M, restated from Section 8.3).** Let $k$ be an F-finite field of characteristic $p$. For $n \ge 0$, $\mathrm M_n(k)$ is the following assertion. Let $K/k$ be a function field with $\operatorname{trdeg}_k K \le n$, let $V$ be a valuation ring of $K$ of rank one with $k \subseteq V$, let $A \subseteq V$ be an affine model, and let $\Psi \subseteq K^\times$ be finite. Then there are an affine model $B \subseteq V$ with $A \subseteq B$ and a regular system of parameters $x_1, \dots, x_d$ of the local ring $B_{\mathfrak p}$ at the centre $\mathfrak p = \mathfrak m_V \cap B$, such that $B_{\mathfrak p}$ is regular and every $\psi \in \Psi$ is a unit of $B_{\mathfrak p}$ times a Laurent monomial in $x_1, \dots, x_r$, where $r = \operatorname{rr}(V)$ is the rational rank of $V$.

Node: SG0V10010H · Lean: `Singularity.RankOneMonomializationRatRankOver`

The statement asks for one regular local ring dominated by $V$ in which finitely many functions are monomials. It says nothing about how this ring sits over a given model, and this is what an induction on transcendence degree cannot do without. The rest of this section introduces a stronger and more rigid form.

### Monomial charts

A valuation is seen by an algebraic model through its centre, and the local ring at the centre is where coordinates live. We first say which rings we allow.

**Definition 13.1.3 (affine model, centre, local ring at the centre).** Let $K$ be a valued function field. An *affine model* of $K$ is a finitely generated $k$-subalgebra $B \subseteq K$ with $\operatorname{Frac}B = K$ and $|b| \le 1$ for all $b \in B$. Its *centre* is $\mathfrak p_B = \{b \in B : |b| < 1\}$, and its *local ring at the centre* is
$$R_B = B_{\mathfrak p_B} = \{g/h : g, h \in B,\ |h| = 1\}.$$

Node: SG0V101302 · Lean: `Singularity.Charts.IsAffineModelIn`

Lean: the local ring at the centre is `Singularity.Charts.localRing`.

The centre is $\mathfrak m_K \cap B$, a prime ideal of $B$, and $R_B$ is a local ring, essentially of finite type over $k$, with fraction field $K$. For $f = g/h \in R_B$ with $|h| = 1$ we have $|f| = |g|$, so $f \in \mathfrak m_{R_B}$ if and only if $|f| < 1$: the ring $R_B$ is dominated by $\mathcal O_K$. *Example:* for E4, $B = k[x, y]$ is an affine model with centre $(x, y)$, and $R_B = k[x, y]_{(x, y)}$. *Non-example:* $k[x, y/x^2]$ is not an affine model of E4, since $|y/x^2| = e^{2 - \sqrt2} > 1$.

In a regular local ring dominated by the valuation, the values of the parameters determine a great deal. A parameter whose value is independent of the others cannot be removed, while a parameter whose value is a product of the others can be traded for a unit or for a residue coordinate. A monomial chart is a regular local ring with a regular system of parameters split according to this.

**Definition 13.1.4 (monomial chart).** Let $K$ be a valued function field. A *monomial chart* of $K$ is a tuple
$$C = (R;\ x_1, \dots, x_r;\ y_1, \dots, y_c;\ W_1, \dots, W_s)$$
where $R = R_B$ for an affine model $B$ of $K$, $x_i, y_j \in R$ and $W_l \in R$, such that:

(C1) the maximal ideal of $R$ is $\mathfrak m_R = (x_1, \dots, x_r, y_1, \dots, y_c)$;

(C2) $|x_1|, \dots, |x_r|$ are multiplicatively independent, and $r = \operatorname{rr}(K)$;

(C3) the residues $\bar W_1, \dots, \bar W_s \in \kappa(R)$ are algebraically independent over $k$, $s = s(K)$, and $\kappa(R)$ is separable algebraic over $k(\bar W)$;

(C4) $r + c + s = \operatorname{trdeg}_kK$, so that $c = \operatorname{cork}(K)$.

The $x_i$ are the *monomial coordinates*, the $y_j$ the *corank coordinates* and the $W_l$ the *residue coordinates* of $C$. We write $R_C$ for $R$.

Node: SG0V101303 · Lean: `Singularity.Charts.IsMonomialChart`

*Examples.* An empty list of coordinates is left blank. For E4, $C = (k[x, y]_{(x, y)};\ x, y;\ ;\ )$ is a chart: the maximal ideal is $(x, y)$, the values $e^{-1}$ and $e^{-\sqrt2}$ are independent and $\operatorname{rr} = 2$, the residue field is $k$ and $s = 0$, and $2 + 0 + 0 = 2$. For a chart with a residue coordinate, let $K = k(x, w)$ with the absolute value $|\sum_ic_i(w)x^i| = \max\{e^{-i} : c_i \ne 0\}$ for $c_i \in k(w)$, which is the order in $x$ over the field $k(w)$, and put $y = wx^2$. Then $K = k(x, y)$, $|x| = e^{-1}$, $|y| = e^{-2}$, and $y/x^2 = w$ has transcendental residue. The tuple $(k[x, w]_{(x)};\ x;\ ;\ w)$ is a chart: the centre of $k[x, w]$ is $xk[x, w]$, the residue field is $k(\bar w)$, and $1 + 0 + 1 = 2$.

*Non-examples.* For the same $K$, the tuple $(k[x, y]_{(x, y)};\ x, y;\ ;\ )$ is not a chart: $|x|^2 = |y|$ violates (C2) and $\operatorname{rr}(K) = 1$, and the empty list of residue coordinates violates (C3), since $s(K) = 1$. Condition (C3) has a separability part, which over a perfect field can always be met by a suitable choice of the $W_l$ (Proposition 3.2.5). Over the imperfect field $k = \mathbb F_p(\lambda)$ it can fail for every choice: Exercise 13.7.12 gives a valued function field with $s = 0$ whose residue field is $k(\lambda^{1/p})$, which is not separable over $k$.

By Lemma 13.1.8 below every chart is a regular local ring with regular system of parameters $(x, y)$. The values of the monomial coordinates are a basis of $|K^\times| \otimes \mathbb Q$, the residue coordinates give a transcendence basis of $\kappa(R)$, and the corank coordinates are what is left; they carry neither independent values nor residues.

**Definition 13.1.5 (monomials, adapted monomials, full monomial).** Let $C$ be a monomial chart with monomial coordinates $x_1, \dots, x_r$. A *monomial* of $C$ is an element $ex^a = ex_1^{a_1}\cdots x_r^{a_r}$ with $e \in R_C^\times$ and $a \in \mathbb Z^r$. It is *adapted* if $ex^a \in R_C$ when $|ex^a| \le 1$, and $ex^a \in x_1\cdots x_rR_C$ when $|ex^a| < 1$. The *full monomial* is $x_1\cdots x_r$, and a *multiple of the full monomial* is an element of $x_1\cdots x_rR_C$.

Node: SG0V101304 · Lean: `Singularity.Charts.IsMonomial`

Lean: adapted monomials are `Singularity.Charts.IsAdapted`.

Monomials include the units of $R_C$ ($a = 0$), and every monomial is a unit of $R_C$ times a Laurent monomial in the monomial coordinates only; the corank coordinates never occur. *Examples.* In the E4 chart $(k[x, y]_{(x, y)}; x, y;\,;\,)$ the element $xy$ is an adapted monomial. So is $y^2/x^3$, vacuously, because $|y^2/x^3| = e^{3 - 2\sqrt2} > 1$. *Non-examples.* The monomial $y/x$ has $|y/x| = e^{1 - \sqrt2} < 1$ but $y/x \notin R_C$, so it is not adapted. Neither is $x$: it lies in $R_C$ and has absolute value less than $1$, but it is not divisible by $xy$. A monomial coordinate is adapted only when $r = 1$. The element $x^3 - y^2$ is not a monomial of this chart at all; Section 13.2 makes it one.

The next definition ties a chart to an affine model. The ring $R_C$ is a localization, so its elements have denominators; the condition says that these denominators can be chosen to be monomials lying in the model.

**Definition 13.1.6 (monomial denominators).** Let $C$ be a monomial chart of $K$ and $A \subseteq K$ a subring. The chart $C$ has *monomial denominators over $A$* if $A \subseteq R_C$ and every $f \in R_C$ has a monomial $b$ of $C$ with $b \in A$ and $fb \in A$.

Node: SG0V101305 · Lean: none

*Example.* The E4 chart has monomial denominators over $A = k[x, y]$: an element of $R_C$ is $g/h$ with $g, h \in k[x, y]$ and $h(0, 0) \ne 0$, and $b = h$ is a unit of $R_C$, hence a monomial, with $b \in A$ and $(g/h)b = g \in A$. *Non-example.* Let $K = k(s, t)$ with $|\sum c_{ij}s^it^j| = \max\{e^{-(i + j\sqrt2)} : c_{ij} \ne 0\}$, a copy of E4, and let $A = k[s, t, t^2/s]$, an affine model since $|t^2/s| = e^{1 - 2\sqrt2} < 1$. The chart $C = (k[s, t]_{(s, t)}; s, t;\,;\,)$ satisfies the denominator condition for every $f \in R_C$, by the same argument as before, since $k[s, t] \subseteq A$. But $t^2/s \notin R_C$, because $R_C$ is factorial and $s$ does not divide $t^2$; so $A \not\subseteq R_C$. The condition $A \subseteq R_C$ is separate from the denominator condition, and it is the one that Theorem 13.1.11 uses. Exercise 13.7.5 finds a chart with monomial denominators over this $A$.

**Definition 13.1.7 (local monomialization).** A valued function field $K$ has *local monomialization*, or *LM*, if for every affine model $A$ of $K$ and every finite set $\Psi \subseteq K^\times$ there is a monomial chart of $K$ with monomial denominators over $A$ in which every element of $\Psi$ is an adapted monomial. For $d \ge 0$, $\mathrm{LM}_d(\Omega)$ means that every function field in $\Omega$ of transcendence degree $d$ has LM.

Node: SG0V101306 · Lean: `Singularity.Monomialization.LMInDim`

Lean: LM for one field is `Singularity.Charts.HasLM`.

*Example.* A trivially valued function field has LM (Proposition 13.1.9), and so does E4 (Section 13.2, and Theorem 13.4.5 in general). *Non-example.* No valued function field is known to fail LM, but it is not proved that every one has LM; by Theorem 13.1.11 that would give Statement M. What can fail is a given chart: the E4 chart above does not make $x^3 - y^2$ a monomial, and it has no monomial denominators over $k[x, y, y/x]$, which is not contained in $R_C$. LM asks that for every model and every finite set some chart does the job.

### Charts are regular

**Lemma 13.1.8 (charts are regular).** Let $C = (R; x; y; W)$ be a monomial chart of a valued function field $K$ with $r$ monomial and $c$ corank coordinates.

(a) $R$ is a regular local ring of dimension $r + c$ with regular system of parameters $x_1, \dots, x_r, y_1, \dots, y_c$. In particular $R$ is factorial.

(b) $R^\times = \{f \in R : |f| = 1\}$ and $\mathfrak m_R = \{f \in R : |f| < 1\}$.

(c) The $x_i$ are prime elements of $R$, and they are pairwise non-associate.

(d) If $ex^a$ is a monomial with $a \ge 0$ and $g \in R$ divides $ex^a$ in $R$, then $g$ is a monomial $e'x^{a'}$ with $0 \le a' \le a$.

(e) A monomial $ex^a$ lies in $R$ if and only if $a \ge 0$, it is a multiple of the full monomial if and only if $a > 0$, and $|ex^a| = 1$ if and only if $a = 0$. Hence $ex^a$ is adapted if and only if $a = 0$, or $a > 0$, or $|ex^a| > 1$. In particular an adapted monomial of absolute value at most $1$ lies in $R$, and an adapted monomial of absolute value less than $1$ is a multiple of the full monomial.

Node: SG0V101307 · Lean: in parts, below

Lean: part (a) is `Singularity.Monomialization.IsRegularLocalChart.isRegularLocalRing`, `Singularity.Monomialization.IsRegularLocalChart.ringKrullDim_ring` and `Singularity.Monomialization.IsRegularLocalChart.isRegularSystemOfParameters`, with factoriality from the theorem of Auslander and Buchsbaum, `Singularity.Algebra.uniqueFactorizationMonoid_of_isRegularLocalRing`; part (b) is `Singularity.Monomialization.isUnitIn_localRing_iff` and `Singularity.Monomialization.not_isUnitIn_localRing_iff`; part (c) is `Singularity.Monomialization.IsRegularLocalChart.prime_z` and `Singularity.Monomialization.IsMonomialChart.not_associated_z`; part (d) is `Singularity.Monomialization.isMonomial_of_mul_isMonomial`; and in part (e), $ex^a \in R$ if and only if $a \ge 0$ is `Singularity.Monomialization.IsMonomialChart.mul_prod_zpow_mem_ring_iff`, the multiples of the full monomial are `Singularity.Monomialization.IsMonomialChart.mul_prod_zpow_div_prod_mem_ring_iff`, $|ex^a| = 1$ if and only if $a = 0$ is `Singularity.Monomialization.IsMonomialChart.absVal_mul_prod_zpow_eq_one_iff`, and the adapted monomials are `Singularity.Monomialization.IsMonomialChart.isAdapted_mul_prod_zpow_iff`. So every part of the lemma is in Lean, as separate declarations.

*Proof.* (a) Let $B$ be an affine model with $R = R_B$, and $\mathfrak p$ its centre. Since $B$ is a domain finitely generated over $k$, $\operatorname{ht}\mathfrak p + \dim B/\mathfrak p = \dim B = \operatorname{trdeg}_kK$, and $\dim B/\mathfrak p = \operatorname{trdeg}_k\kappa(\mathfrak p)$ [Mat, Theorem 5.6]. As $\kappa(R) = \kappa(\mathfrak p)$, this gives $\dim R = \operatorname{trdeg}_kK - \operatorname{trdeg}_k\kappa(R)$. By (C3) the field $\kappa(R)$ is algebraic over $k(\bar W)$ with $\bar W$ algebraically independent, so $\operatorname{trdeg}_k\kappa(R) = s$, and by (C4) $\dim R = r + c$. By (C1) the maximal ideal is generated by the $r + c$ elements $x, y$. A Noetherian local ring whose maximal ideal is generated by $\dim R$ elements is regular, with these elements as a regular system of parameters. A regular local ring is factorial [Mat, Theorem 20.3].

(b) If $f = g/h \in R$ with $g, h \in B$, $|h| = 1$ and $|f| = 1$, then $|g| = 1$, so $g \notin \mathfrak p$ and $h/g \in R$. Conversely, if $f$ is a unit of $R$, then $f$ and $f^{-1}$ lie in $R \subseteq \mathcal O_K$, so $|f| = 1$. The maximal ideal is the set of non-units of $R$.

(c) Since $x_1, \dots, x_r, y$ is a regular system of parameters, $R/x_iR$ is a regular local ring [Mat, Theorem 14.2], hence a domain, so $x_i$ is a prime element. If $x_i = ux_j$ with $i \ne j$ and $u \in R^\times$, then $|x_i| = |x_j|$ by (b), which contradicts (C2).

(d) By (c), $ex^a = e\prod_ix_i^{a_i}$ is a factorization into a unit and pairwise non-associate primes. Since $R$ is factorial, a divisor $g$ of it is a unit times $\prod_ix_i^{a'_i}$ with $0 \le a'_i \le a_i$.

(e) If $a \ge 0$, then $ex^a \in R$. Conversely, let $f = ex^a \in R$, and write $a = a^+ - a^-$ with $a^+, a^- \ge 0$ of disjoint supports. Then $fx^{a^-} = ex^{a^+}$ in $R$. If $a^-_i > 0$ for some $i$, then the prime $x_i$ divides $ex^{a^+}$, and by unique factorization and (c) it is associate to some $x_j$ with $a^+_j > 0$, so $j \ne i$, which (c) excludes. So $a \ge 0$. Next, $ex^a = x_1\cdots x_rg$ with $g \in R$ means that the monomial $g = ex^{a - (1, \dots, 1)}$ lies in $R$, which by what we just proved happens if and only if $a > 0$. Finally $|e| = 1$ by (b), so $|ex^a| = |x^a|$, and by (C2) this is $1$ only for $a = 0$. For the characterization of adapted monomials: if $|ex^a| = 1$ then $a = 0$, and the monomial is a unit; if $|ex^a| < 1$, adaptedness says exactly that $a > 0$; and if $|ex^a| > 1$ there is no condition. $\square$

Condition (C2) was used in (c) and (e), and condition (C3) in (a). Without (C2) the same ring with a smaller list of monomial coordinates would still be regular, but a monomial could then have absolute value $1$ without being a unit times $x^0$, and adaptedness would lose its meaning.

### The trivial case and the choice of $\Omega$

When the absolute value is trivial, the centre of every affine model is $0$ and the chart is the field itself. This case is not a function field in $\Omega$, but it occurs as the residue part of an Abhyankar valuation in Section 13.4 and as a base case in Section 14.4.

**Proposition 13.1.9 (trivial valuations).** Let $K$ be a field finitely generated over $k$ with the trivial absolute value, and let $W = (W_1, \dots, W_s)$ be a separating transcendence basis of $K/k$. Then for every affine model $A$ of $K$ and every finite set $\Psi \subseteq K^\times$, the tuple $C = (K;\,;\,; W)$ is a monomial chart of $K$ with monomial denominators over $A$ in which every element of $\Psi$ is an adapted monomial. In particular $K$ has LM.

Node: SG0V101308 · Lean: `Singularity.Monomialization.hasLM_of_isTranscendenceBasis`

Lean: the chart parts are `Singularity.Monomialization.isMonomialChart_trivialChart`, `Singularity.Monomialization.hasMonomialDenominators_trivialChart` and `Singularity.Monomialization.isAdapted_trivialChart`.

*Proof.* Here $k$ is perfect, so $K/k$ has a separating transcendence basis (Proposition 3.2.5). This is the first place in Part IV where perfectness is used. Every element $b \ne 0$ of an affine model $B$ has $|b| = 1$, so the centre of $B$ is $0$ and $R_B = K$; in particular $K = R_A$ for the given model $A$. We check the conditions of Definition 13.1.4 with $r = c = 0$. (C1): $\mathfrak m_K = 0$ is generated by the empty set. (C2): the value group is trivial, so $\operatorname{rr}(K) = 0$. (C3): the residue field of $K$ is $K$ itself, the $W_l$ are algebraically independent over $k$, $s = \operatorname{trdeg}_kK = s(K)$, and $K$ is separable algebraic over $k(W)$ by the choice of $W$. (C4): $0 + 0 + s = \operatorname{trdeg}_kK$. Every $\psi \in K^\times$ is a unit of $R_C = K$, hence a monomial with $a = 0$; it has absolute value $1$ and lies in $R_C$, so it is adapted. Finally $A \subseteq K = R_C$, and every $f \in K$ is $a/b$ with $a, b \in A$ and $b \ne 0$, because $\operatorname{Frac}A = K$; then $b$ is a monomial of $C$ in $A$ with $fb = a \in A$. $\square$

The notions of Definitions 13.1.3 to 13.1.7 make sense for every valued function field, and they depend only on the field, its absolute value and $k$. The next proposition says that we lose nothing by working inside $\Omega$.

**Proposition 13.1.10 (transfer).** (a) Let $K$ be a field finitely generated over $k$ and $|\cdot|$ a real absolute value on $K$ that is trivial on $k$. Then there is a $k$-embedding $\sigma\colon K \to \Omega$ with $|\sigma(a)| = |a|$ for all $a \in K$. If $|\cdot|$ is nontrivial, $\sigma(K)$ is a function field in $\Omega$ with the transcendence degree, rational rank and residue transcendence degree of $K$.

(b) Let $\sigma\colon K \to K'$ be an isometric $k$-isomorphism of valued function fields. Then $\sigma$ maps affine models, centres, local rings at the centre, monomial charts, monomials, adapted monomials and multiples of the full monomial of $K$ to those of $K'$, and preserves monomial denominators. In particular $K$ has LM if and only if $K'$ has LM.

Node: SG0V101309 · Lean: in parts, below

Lean: the first sentence of part (a) is stated as the named input `Singularity.Monomialization.HasIsometricEmbeddings`, and proved for $k$ of characteristic $p$, from Kaplansky's uniqueness theorem (Appendix A.4.15), which Lean proves as `Singularity.Monomialization.kaplanskyUniqueness`, as `Singularity.Monomialization.IsBigFieldConstants.hasIsometricEmbeddings`. The second sentence of part (a) is `Singularity.Monomialization.invariants_fieldRange`. Part (b), for function fields inside $\Omega$, is `Singularity.Monomialization.hasLM_iff_of_isIsometricEquiv`, with the parts `Singularity.Monomialization.isAffineModelIn_transferSubalgebra`, `Singularity.Monomialization.isMonomialChart_transferChart`, `Singularity.Monomialization.isAdapted_transferChart` and `Singularity.Monomialization.hasMonomialDenominators_transferChart`. Part (b) for valued function fields outside $\Omega$, with the absolute value `Singularity.Charts.ValuedField.AbsValue`, is `Singularity.Charts.ValuedField.hasLM_iff_of_isometric`, with the parts `Singularity.Charts.ValuedField.isAffineModel_map`, `Singularity.Charts.ValuedField.isMonomialChart_map`, `Singularity.Charts.ValuedField.isAdapted_map` and `Singularity.Charts.ValuedField.hasMonomialDenominators_map`.

*Proof.* (a) This is Theorem 5.2.5(a), applied to the field $\Omega$ of Definition 5.2.2; Proposition 14.1.1 gives the proof again in the form used in Part IV. In outline: one extends the absolute value to an algebraic closure $\bar K$, finds a maximal trivially valued subfield of $\bar K$ containing $k$ and a cross-section of the value group, and embeds $\bar K$ into a Hahn field over this subfield by Kaplansky's uniqueness of maximal immediate extensions [Kap42, Theorem 5]; the constants then go into $\kappa$, which has infinite transcendence degree over $k$. An isometric isomorphism $K \to \sigma(K)$ preserves the value group and induces a $k$-isomorphism of residue fields, so the invariants agree; and $\sigma(K)$ is finitely generated over $k$.

(b) The map $\sigma$ is a $k$-isomorphism with $|\sigma(a)| = |a|$. It maps finitely generated $k$-subalgebras with fraction field $K$ to those with fraction field $K'$, and preserves the condition $|b| \le 1$, so it maps affine models to affine models and centres to centres, and $\sigma(R_B) = R_{\sigma(B)}$. It maps maximal ideals to maximal ideals and induces a $k$-isomorphism $\kappa(R_B) \to \kappa(R_{\sigma(B)})$, which preserves algebraic independence over $k$ and separability. The value groups of $K$ and $K'$ are equal, and so are their residue transcendence degrees. Hence (C1) to (C4) hold for $\sigma(C)$ if they hold for $C$. Units, monomials, products, the conditions $|f| \le 1$ and $|f| < 1$, and membership in subrings are all preserved, so adapted monomials, multiples of the full monomial and monomial denominators are preserved as well. Applying the same to $\sigma^{-1}$ gives the converse. $\square$

### From LM to Statement M and local uniformization

A chart with monomial denominators over $A$ contains $A$, and its ring is the local ring of a model at the centre. Adjoining $A$ to that model gives the ring that Statement M asks for. Here is the precise statement.

**Theorem 13.1.11 (LM gives Statement M).** Let $K/k$ be a function field, $V$ a valuation ring of $K$ of rank one with $k \subseteq V$, and $|\cdot|_V$ a real absolute value on $K$ with valuation ring $V$. Assume that $(K, |\cdot|_V)$ has LM. Then for every finitely generated $k$-subalgebra $A \subseteq V$ with fraction field $K$ and every finite set $\Psi \subseteq K^\times$, there is an affine model $B \subseteq V$ with $A \subseteq B$ such that $R = B_{\mathfrak m_V \cap B}$ is the ring $R_C$ of a monomial chart $C = (R; x; y; W)$ of $(K, |\cdot|_V)$. In particular $R$ is regular with regular system of parameters $x_1, \dots, x_r, y_1, \dots, y_c$, $r = \operatorname{rr}(V)$, and every $\psi \in \Psi$ is a unit of $R$ times a Laurent monomial in $x_1, \dots, x_r$. So the conclusion of Statement M holds for $(K, V)$.

Node: SG0V10130A · Lean: `Singularity.Monomialization.exists_monomialChart_of_hasLM`

Lean: the theorem is `Singularity.Monomialization.exists_monomialChart_of_hasLM`. There LM for $(K, |\cdot|_V)$ is read through an isometric $k$-embedding $\sigma$ of $K$ into $\Omega$ whose image has LM, which is Proposition 13.1.10(b); Lean gives $B$ and a monomial chart $C$ of $\sigma(K)$ with $R = \sigma^{-1}(R_C)$, in which every $\sigma(\psi)$ is an adapted monomial. The second sentence, a regular system of parameters with $\operatorname{rr}(V)$ members that carry every $\psi \in \Psi$ as a unit times a Laurent monomial, is `Singularity.Monomialization.statementM_of_hasLM`. For all function fields of transcendence degree at most $n$, from $\mathrm{LM}_m(\Omega)$ for $1 \le m \le n$ and Proposition 13.1.10(a), it is `Singularity.Monomialization.rankOneMonomializationRatRankOver_of_lmInDim`, and the form with a Laurent monomial in all parameters is `Singularity.Monomialization.rankOneMonomializationOver_of_lmInDim`.

*Proof.* *Step 1: the absolute value.* Since $V$ has rank one, its value group embeds into $(\mathbb R, +)$ as an ordered group (Section 4.1), and composing a valuation $v$ of $V$ with such an embedding gives $|\cdot|_V = e^{-v}$; so an absolute value as in the theorem exists. It is trivial on $k$, because $k^\times \subseteq V^\times$: for $a \in k^\times$ both $a$ and $a^{-1}$ lie in $k \subseteq V$.

*Step 2: $A$ is an affine model.* The ring $A$ is a finitely generated $k$-algebra with fraction field $K$, and $A \subseteq V$ means $|a|_V \le 1$ for all $a \in A$.

*Step 3: a chart.* By LM there is a monomial chart $C = (R_C; x; y; W)$ with monomial denominators over $A$ in which every $\psi \in \Psi$ is an adapted monomial. Let $B_0$ be an affine model with $R_C = R_{B_0}$.

*Step 4: the ring $B$.* Put $B = B_0[A]$, the subring generated by $B_0$ and $A$. It is a finitely generated $k$-algebra containing $A$, and $B \subseteq R_C$, because $B_0 \subseteq R_{B_0} = R_C$ and $A \subseteq R_C$ by Definition 13.1.6. Since $R_C \subseteq \mathcal O_K = V$, also $B \subseteq V$, and $\operatorname{Frac}B = K$.

*Step 5: the local ring at the centre.* Let $\mathfrak p = \mathfrak m_V \cap B = \{b \in B : |b|_V < 1\}$. An element of $R_C$ has the form $g/h$ with $g, h \in B_0 \subseteq B$ and $|h|_V = 1$, so $h \in B \setminus \mathfrak p$ and $R_C \subseteq B_{\mathfrak p}$. Conversely an element of $B \setminus \mathfrak p$ lies in $R_C$ and has absolute value $1$, so it is a unit of $R_C$ by Lemma 13.1.8(b), and $B_{\mathfrak p} \subseteq R_C$. Hence $B_{\mathfrak p} = R_C$.

*Step 6: monomials.* By Lemma 13.1.8(a), $R_C$ is regular with regular system of parameters $x_1, \dots, x_r, y_1, \dots, y_c$, and $r = \operatorname{rr}(K) = \operatorname{rr}(V)$ by (C2). Each $\psi \in \Psi$ is a monomial $ex^a$ with $e \in R_C^\times$ and $a \in \mathbb Z^r$, that is, a unit of $R$ times a Laurent monomial in the first $r$ parameters. $\square$

The proof used the monomial denominators only through $A \subseteq R_C$, and it did not use adaptedness. The full strength of Definition 13.1.7 is for the induction of Chapter 14, where charts of a subfield are lifted to charts of a larger field and the denominators must be controlled.

**Corollary 13.1.12 (local uniformization of rank one valuations).** Let $n \ge 1$ and assume that every function field in $\Omega$ of transcendence degree at most $n$ has LM. Let $K/k$ be a function field with $\operatorname{trdeg}_kK \le n$ and $V$ a valuation ring of $K$ of rank one with $k \subseteq V$. Then every finite subset $S \subseteq V$ lies in a finitely generated $k$-subalgebra $B \subseteq V$ with fraction field $K$ whose local ring $B_{\mathfrak m_V \cap B}$ is regular.

Node: SG0V10130B · Lean: `Singularity.Monomialization.hasLocalUniformization_of_lmInDim`

Lean: with Proposition 13.1.10(a) as the named input `Singularity.Monomialization.HasIsometricEmbeddings`, `Singularity.Monomialization.hasLocalUniformization_of_lmInDim`, through `Singularity.Monomialization.rankOneMonomializationOver_of_lmInDim`, with the affine model `Singularity.exists_isAffineModel_subset_of_mem`. For $k$ of characteristic $p$, Lean proves the first sentence of Proposition 13.1.10(a), in the form `Singularity.Monomialization.HasIsometricEmbeddings`, from Kaplansky's uniqueness theorem (Appendix A.4.15), which Lean proves as `Singularity.Monomialization.kaplanskyUniqueness`, as `Singularity.Monomialization.IsBigFieldConstants.hasIsometricEmbeddings`.

*Proof.* Let $|\cdot|_V$ be as in Step 1 of the proof of Theorem 13.1.11. It is nontrivial, since $V$ has rank one. By Proposition 13.1.10(a) there is an isometric $k$-embedding $\sigma$ of $(K, |\cdot|_V)$ into $\Omega$, and $\sigma(K)$ is a function field in $\Omega$ of transcendence degree at most $n$; it has LM by hypothesis, and by Proposition 13.1.10(b) so has $(K, |\cdot|_V)$. Choose nonzero generators $\gamma_1, \dots, \gamma_m$ of $K$ as a field over $k$, and for each $i$ let $\gamma'_i$ be $\gamma_i$ if $\gamma_i \in V$ and $\gamma_i^{-1}$ otherwise; then $\gamma'_i \in V$ because $V$ is a valuation ring. The ring $A = k[S, \gamma'_1, \dots, \gamma'_m]$ is a finitely generated $k$-subalgebra of $V$ with fraction field $K$. Theorem 13.1.11 with this $A$ and $\Psi = \emptyset$ gives $B \supseteq A \supseteq S$ with the required properties. $\square$

With a nonempty $\Psi$ the same argument gives more: the elements of $\Psi$ become monomials in a regular system of parameters, which is the embedded form of local uniformization used in Section 13.5.

### Three valuations on $k(x, y)$

**Example 13.1.13 (invariants and charts).** We compute the invariants and a chart for three absolute values on $K = k(x, y)$.

(i) *E4.* As computed above, $|K^\times| = e^{-(\mathbb Z + \mathbb Z\sqrt2)}$, $\operatorname{rr}(K) = 2$, $s(K) = 0$ and $\operatorname{cork}(K) = 0$. The chart is $(k[x, y]_{(x, y)}; x, y;\,;\,)$.

(ii) *Weights $(1, 2)$ with a residue.* Let $|x| = e^{-1}$, $|y| = e^{-2}$, and let $w = y/x^2$ have transcendental residue, so that $|\cdot|$ is the order in $x$ on $k(w)(x) = K$. Then $|K^\times| = e^{\mathbb Z}$, $\operatorname{rr}(K) = 1$, $\kappa_K \supseteq k(\bar w)$ gives $s(K) \ge 1$, and Abhyankar's inequality gives $s(K) = 1$ and corank $0$. The chart is $(k[x, w]_{(x)}; x;\,; w)$, as in the example after Definition 13.1.4.

(iii) *The arc.* Let $f = \sum_{i \ge 1}f_ix^i \in xk[[x]]$ be transcendental over $k(x)$, and $|g| = e^{-\operatorname{ord}_xg(x, f(x))}$. We found $\operatorname{rr}(K) = 1$, $s(K) = 0$ and corank $1$. The affine model $k[x, y]$ has centre $(x, y)$: an element $g \in k[x, y]$ has $|g| < 1$ if and only if $g(x, f(x))$ vanishes at $x = 0$, that is, $g(0, 0) = 0$, since $f(0) = 0$. The chart is
$$C = (k[x, y]_{(x, y)};\ x;\ y;\ ),$$
with monomial coordinate $x$ and corank coordinate $y$: (C1) holds, $|x| = e^{-1}$, the residue field is $k$, and $1 + 1 + 0 = 2$. Let $f_N = \sum_{i \le N}f_ix^i$ be the truncation of $f$ at degree $N$, and assume $f_{N + 1} \ne 0$. Then
$$|y - f_N(x)| = e^{-\operatorname{ord}_x(f - f_N)} = e^{-(N + 1)} = |x|^{N + 1}.$$
The value of $y - f_N(x)$ is that of a monomial, but $y - f_N(x)$ is not a monomial of $C$. Indeed it is a prime element of the factorial ring $k[x, y]_{(x, y)}$, being of degree one in $y$, and it is not associate to $x$, since its image in $R_C/xR_C = k[y]_{(y)}$ is $y \ne 0$. A monomial $ex^{N + 1}$ has only the prime factor $x$. To make $y - f_N(x)$ a monomial we change the corank coordinate. Put
$$y' = \frac{y - f_N(x) - f_{N + 1}x^{N + 1}}{x^{N + 1}}, \qquad\text{so that}\qquad y - f_N(x) = x^{N + 1}(f_{N + 1} + y').$$
Write $f_{N + 1}(x) = f_N(x) + f_{N + 1}x^{N + 1}$ for the truncation at degree $N + 1$. The element $y'$ corresponds to $(f - f_{N + 1}(x))/x^{N + 1}$, a series of positive order, so $|y'| < 1$. The ring $B' = k[x, y']$ is an affine model, since $y = x^{N + 1}y' + f_{N + 1}(x)$ gives $\operatorname{Frac}B' = K$; as before, $g \in B'$ has $|g| < 1$ if and only if $g(0, 0) = 0$, so the centre is $(x, y')$. The tuple $C' = (k[x, y']_{(x, y')}; x; y';\,)$ is a chart by the same checks as for $C$, and in it
$$y - f_N(x) = x^{N + 1}(f_{N + 1} + y'),$$
where $f_{N + 1} + y'$ has absolute value $1$, hence is a unit. So $y - f_N(x)$ is a monomial of $C'$, adapted since its exponent $N + 1$ is positive. The chart $C'$ has monomial denominators over $A = k[x, y]$: first $A \subseteq k[x, y'] \subseteq R_{C'}$; next, an element of $R_{C'}$ is $g/h$ with $g, h \in k[x, y']$ and $h(0, 0) \ne 0$, and for $M \ge (N + 1)\max(\deg_{y'}g, \deg_{y'}h)$ the elements $b = hx^M$ and $(g/h)b = gx^M$ lie in $k[x, y]$, while $b$ is a unit times $x^M$, a monomial. This change of the corank coordinate along the expansion of the arc is a first instance of the potential zero step of Section 15.2.

This section has set up the language of Part IV. A monomial chart is a regular local ring at the centre of an affine model, with a regular system of parameters split into monomial and corank coordinates and with residue coordinates for the residue field; LM asks for such charts tied to every model and making every finite set adapted. LM implies Statement M and local uniformization of rank one valuations, and trivially valued fields have LM. The next two sections build the tools for changing charts.
