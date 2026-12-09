---
title: Exercises
nodes: []
sources: []
status: drafted
drafted_by: writer
reviewed_by: []
---
## Exercises

The label after the number says what kind of exercise it is: *check* exercises verify a step of the text, *computation* exercises ask for an explicit calculation, and *extension* exercises go beyond the text. Each exercise is followed by a hint. Throughout, $\mathcal G$ is a patching system, and on E6 we write $a = -\log|x|$, so that $\log|y| = a - 1$ and $a$ runs over $[0, 1]$, as in Example 10.1.10.

**Exercise 10.7.1 (computation).** In the trivial system let $S = \{v\}$, so that $L_S = [-N_v, 0]$. Show that $\Phi_S$ is the set of functions $\max_{1 \le j \le n}(a_j\ell_v - b_j)$ with $n \ge 1$ and $a_j, b_j \in \mathbb Q_{\ge 0}$. Deduce that the functions defined by $\mathrm{PL}_S$ are exactly the continuous functions on $[-N_v, 0]$ that are affine on the pieces of a subdivision at finitely many rational points, with rational slopes and rational values at these points. Show that the level fibres of $L_S$ are points.

*Hint.* The set of such maxima contains $0$, $-1$ and $\ell_v$, and it is closed under sums, maxima and positive rational multiples, because a sum of two maxima is the maximum of the pairwise sums; conversely each $a\ell_v - b$ is a sum of multiples of $\ell_v$ and $-1$. For the converse in the second part, write a given function $f$ as $g - h$ with $h = K\ell_v - K' + \sum_k c_k\max(\ell_v, p_k)$, where the $p_k$ are the break points of $f$, the $c_k \ge 0$ are large enough that $g$ is convex, and $K, K' \ge 0$ are large enough that $g$ is a maximum of affine functions $a\ell_v - b$ with $a, b \ge 0$. Note that $\max(\ell_v, p_k) = \max(\ell_v, |p_k|(-1))$ is a log function. The coordinate $\ell_v$ separates points.

**Exercise 10.7.2 (check).** Let $s \in M_S$, $z \in L_S$ and $\alpha, \beta, \gamma \in \Phi_S$. Show that if $s$ sees the PL function $(\alpha + \gamma) - (\beta + \gamma)$ at $z$, then it sees $\alpha - \beta$ at $z$. Show by the non-example after Definition 10.1.6 that the converse fails: the PL functions $0 - 0$ and $\log|J| - \log|J|$ have the same values, and the unit ideal sees the first at $w$ but not the second. This is why a PL function is a pair and not a function.

*Hint.* Use (V2) for the first part. For the second, the unit ideal is valid everywhere, so it sees $0$ at $w$ by definition of the valid locus, and it does not control $J$ at $w$.

**Exercise 10.7.3 (check).** Let $s \in M_S$ see the PL function $\psi = \alpha - \beta$ at $z$, and let $\mu \in \Phi_S$ be constant with a rational value on the level set $\{z' : \psi(z') = \psi(z)\}$. Show that $s$ sees $\mu$ at $z$.

*Hint.* The constant value is $-q$ with $q \in \mathbb Q_{\ge 0}$. The model $s$ is valid at $z$ by (V1), so it sees $0$ and $q(-1)$ there by (V1) and (V2). Apply (V4) with the constant in the role of $\lambda$ and $\mu$ in the role of $\mu$.

**Exercise 10.7.4 (extension).** (a) Suppose that $L_\emptyset$ is finite and that every level fibre in $L_\emptyset$ is a point, as for the link of a normal curve with the trivial torus (see the discussion after Proposition 10.2.4). Prove Corollary 10.2.2 from P1 and P8 alone, without P3 or P7. (b) Suppose that $L_\emptyset$ is a single point, as for $\mathbb A^1$ with the torus $\mathbb G_m$ and $\pi = (t)$. Prove Theorem 10.2.1 from P8 alone.

*Hint.* (a) A finite Hausdorff space is discrete, so every subset of $L_\emptyset$ is open. For each pair $w \ne w'$ choose $\lambda_{ww'} \in \Phi_\emptyset$ with $\lambda_{ww'}(w) \ne \lambda_{ww'}(w')$, and put $\Lambda = \lambda + \sum_{w \ne w'}\lambda_{ww'}$. P8 for $\Lambda$ gives $s_w$ that sees $\Lambda$ at $w$. As in the proof of Lemma 10.3.1(e), build from the $\lambda_{ww'}$ and rational constants a PL function $\beta_w$ with $\beta_w(w) < 0 < \beta_w(w')$ for all $w' \ne w$, which every model sees wherever it sees $\Lambda$. To add $w$ to a set $F'$ on which a model $t$ sees $\Lambda$, apply P1 to $C = F' \cup \{w\}$, $\psi = \beta_w$, reals $\beta_w(w) < x < y < 0$, $s = s_w$ and $t$; the band $C \cap \{x \le \psi \le y\}$ is empty, and (10.1) does the rest. (b) Let $\psi = \alpha - \beta$ and let $w$ be the point. If $\psi(w) \le x$, take $s = s_0$, and use $\mathrm{Mt}(s_0, s_0) = \mathrm{Val}(s_0)$. If $\psi(w) > x$, the set $\{\psi \le x'\}$ is empty and P8 gives $s$.

**Exercise 10.7.5 (computation).** On E6 let $w$ be a point with $a(w) = 1/\sqrt 2$, so that $\mathrm{Fib}(w) = \{a = 1/\sqrt 2\}$, and let $N = \{|a - 1/\sqrt 2| < 1/10\}$. Find a bump $\beta \in \mathrm{PL}_\emptyset$ as in Lemma 10.3.1(e), with $\beta < 0$ on $\mathrm{Fib}(w)$ and $\{\beta \le 0\} \subseteq N$, and write a positive multiple of $\beta$ as $\log|I| - \log|I'|$ for stable monomial ideals $I$ and $I'$.

*Hint.* Since $1/\sqrt 2 = 0.7071\ldots$, the set $N$ is $\{0.6071\ldots < a < 0.8071\ldots\}$, and $\beta = \max(a - 4/5, 31/50 - a)$ has $\{\beta \le 0\} = \{31/50 \le a \le 4/5\}$. Use $\log|x^iy^j| = (j - i)a - j$ and $\log|(m_1, m_2)| = \max(\log|m_1|, \log|m_2|)$ for monomials. One answer is $50\beta = \log|(x^{71}y^{71}, x^{100})| - \log|x^{81}y^{31}|$; both ideals contain $(xy)^{81}$.

**Exercise 10.7.6 (computation).** Redo Example 10.3.3 with $\theta = \log|y| - \log|x| = 2a - 1$, $\lambda = \log|(x^3, y^2)|$, $f_1 = 0$ and $f_2 = 1/2$. Find $\max(-\lambda)$, choose $r$ and $q$ as in the proof of Lemma 10.3.2, compute $\varphi^+$, $\varphi^-$ and $\lambda_c$ as functions of $a$, and write $4\lambda_c$ as $\log|I|$ for a stable ideal $I$.

*Hint.* Here $\lambda = \max(-3a, 2a - 2)$ and $\max(-\lambda) = 6/5$, attained at $a = 2/5$. Now $r > 0$: with $r = 1/4$ and $q = 5$ one has $q(f_2 - r) = 5/4 > 6/5$, $\varphi^+ = 5\log|y| + \frac54(-1) = 5a - \frac{25}4$ and $\varphi^- = 5\log|x| = -5a$. Then $\lambda_c = \max(2a - \frac{25}4, 7a - \frac{33}4, -5a)$, which is $-5a$ on $[0, 11/16]$ and $7a - \frac{33}4$ on $[11/16, 1]$; the switch lies in the band $[1/2, 3/4]$. With $\log|xy| = -1$ one finds $4\lambda_c = \log|J^4x^5y^{25} + (x^{20})|$ for $J = (x^3, y^2)$.

**Exercise 10.7.7 (computation).** In the trivial system take $i = 1$, so that $L_2 = [-1, 0]^2$, take $K = L_\emptyset$, the box $B$ with all intervals equal to $[-3/4, -1/4]$, and
$$N = \{z \in L_2 : g(z) < 1/10\}, \qquad g = \min_{l \le 1}\min(\ell_l + 3/4,\ -1/4 - \ell_l).$$
Run the proof of Lemma 10.3.4: find all $d$ with $\mathrm{Box}_2(K, B) \cap \{g \le d\} \subseteq N$, choose $d$, $a_l$ and $b_l$, and compute $\theta$, $f_0$ and the box $B_{f_0}$. Check (ii) directly.

*Hint.* On the box $g$ takes all values in $[0, 1/4]$, so the condition is $d < 1/10$. With $d = 1/20$ one may take $a_l = -37/50 \in (-3/4, -29/40)$ and $b_l = -13/50 \in (-11/40, -1/4)$. Then $\theta = \min_{l \le 1}\min(\ell_l + \frac{37}{50}, -\frac{13}{50} - \ell_l)$, with presentations such as $\ell_l - \frac{37}{50}(-1)$ and $\frac{13}{50}(-1) - \ell_l$ for the terms, $f_0 = 1/40$, and $B_{f_0}$ has the intervals $[-143/200, -57/200]$ for $l \le 1$. If $\theta(z) \le 1/40$ on the box, some $\ell_l + 3/4$ or $-1/4 - \ell_l$ is at most $1/40 + 1/100 < 1/10$.

**Exercise 10.7.8 (check).** Suppose that $\mathcal G$ satisfies P1 and P3 with $D = 1$. (a) Prove $\mathrm{Hyp}(0, 0)$ directly. (b) Deduce Theorem 10.2.1 for $\mathcal G$ from (a) and Proposition 10.4.5, assuming in addition P7 on $L_\emptyset$ and P8, and check that Proposition 10.4.5 uses P7 only with $n = 0$. Compare with the proof of Proposition 10.2.4.

*Hint.* (a) Choose an irrational $c \in (x, y)$. Every PL function takes rational values (Step 1 of the proof of Proposition 10.2.4), so $K \cap \{\psi = c\} = \emptyset$, and by compactness $|\psi - c| > d$ on $K$ for some $d > 0$ with $x < c - d < c + d < y$. Apply Lemma 10.3.5(a) to $K$, $\psi$, $b = c - d/2$, $c + d/2$ in place of $c$, $s$ and $t$; the band is empty. Take $x' = c - d/2$ and $y' = c + d/2$. (b) Apply the relative form of $\mathrm{Glob}(0)$ to $K = L_\emptyset$, as at the end of Section 10.4.

**Exercise 10.7.9 (check).** (a) Show that a PL function is universally seen if and only if it is dominated by the log function $0$. (b) Let $\psi \in \mathrm{PL}_S$ be dominated by $\lambda$, and let $\lambda$ be a summand of $\mu$. Show that $\psi$ is dominated by $\mu$.

*Hint.* (a) $p_{ST}^*0 = 0$ and $\mathrm{Vis}_s(0) = \mathrm{Val}(s)$. (b) If $\mu = \lambda + \kappa$, then $p_{ST}^*\mu = p_{ST}^*\lambda + p_{ST}^*\kappa$, and (V2) shows that a model that sees $p_{ST}^*\mu$ at a point sees $p_{ST}^*\lambda$ there.

**Exercise 10.7.10 (extension).** In Example 10.5.1 show directly that $\mathrm{Sph}(i, k)$, $\mathrm{Hyp}(i, k)$, $\mathrm{Pt}(i, k)$ and $\mathrm{Glob}(k)$ hold for all $i, k \in \mathbb N$, although the conclusion of Theorem 10.2.1 fails. Which step of the proof of Theorem 10.2.1 in Section 10.4 cannot be carried out?

*Hint.* A saturated set is compact, so on $\mathrm{Box}_{i+1}(K, B)$ or $\mathrm{Box}_i(K, B)$ the coordinate $z_0$ is at least some $\varepsilon > 0$. Replace the given model $\Xi$ by $\max(\Xi, n)$ with $n > 1/\varepsilon$, and use $\mathrm{Mt}^\circ(\max(\Xi, n), \Xi) = \{z_0 > 1/\Xi\}$; in $\mathrm{Hyp}(i, k)$ take $r = \max(s, t)$ and any $x < x' < y' < y$. The last step of the proof applies the relative form of $\mathrm{Glob}(0)$ to $K = L_\emptyset$, which is not saturated because it is not compact.

**Exercise 10.7.11 (computation).** In Example 10.5.3 show that the functions defined by $\mathrm{PL}_\emptyset$ are exactly the pairs $(\psi(0), \psi(1)) \in \mathbb Q^2$. Then find all data $\psi \in \mathrm{PL}_\emptyset$, $x < y$ and $s, t \in \{a, b\}$ with $C = L_\emptyset$ for which the hypotheses of P1 hold and its conclusion fails.

*Hint.* The values of $\lambda - 0$ and $0 - (-1)$ are $(-1, -2)$ and $(1, 1)$, and they span $\mathbb Q^2$; all values are rational because $0$, $-1$ and $\lambda$ have rational values. For the second part, $C \cap \{\psi \le y\} \subseteq \mathrm{Val}(s)$ and $C \cap \{\psi \ge x\} \subseteq \mathrm{Val}(t)$ are sets of at most one point that together cover $C$. If one of them is empty, $r = s$ or $r = t$ works. Otherwise the answer is: there is a point $p$ with $\psi(p) < x$ and the other point $q$ has $\psi(q) > y$, $s$ is the model valid at $p$ and $t$ the model valid at $q$.

**Exercise 10.7.12 (computation).** Carry out Step 3 of the proof of Proposition 10.4.2 on E6 for the PL function $\psi = 0 - \log|x|$, whose value is $a$, with $c = 1/\sqrt 2$, $d = 1/100$ and the interval $[lo, hi] = [-3/4, -1/4]$. Choose the rationals of Step 3 (call them $a_0$ and $b_0$ here, to avoid a clash with the coordinate $a$), the slope $A$ and the constant $v$, and find the sets where $m = a_0$ and where $m = b_0$.

*Hint.* One may take $a_0 = -149/200 \in (-3/4, -37/50)$, $b_0 = -51/200 \in (-13/50, -1/4)$ and $A = 50 > (b_0 - a_0)/d = 49$. The interval for $v$ is $(b_0 - A(c + d/2), a_0 - A(c - d/2)) = (-35.8603\ldots, -35.8503\ldots)$, of length $a_0 - b_0 + Ad = 1/100$, and $v = -7171/200$ lies in it. Then $m = a_0$ where $\psi \le 0.7022$ and $m = b_0$ where $\psi \ge 0.712$, and these sets contain $\{\psi \le c - d/2\}$ and $\{\psi \ge c + d/2\}$, since $c - d/2 = 0.70210\ldots$ and $c + d/2 = 0.71210\ldots$.

**Exercise 10.7.13 (check).** Find the places in Sections 10.1 to 10.4 where the Hausdorff property of the spaces $L_S$ is used, and show that it enters only through two facts: a compact subset of a Hausdorff space is closed, and a continuous map from a compact space to a Hausdorff space is closed. Show also that the image of the evaluation map $L_\emptyset \to \mathbb R^{\Phi_\emptyset}$ of Remark 10.2.3 is Hausdorff whether or not $L_\emptyset$ is.

*Hint.* The first fact is used in the remarks after Definition 10.1.8 (a box over a saturated set is saturated, because $p^{-1}(K)$ is closed) and in the proof of Lemma 10.3.4. The second is used in Lemma 10.3.6(a) and in Step 2 of the proof of Proposition 10.4.3. A product of Hausdorff spaces is Hausdorff.

**Exercise 10.7.14 (check).** Let $\mathcal G$ satisfy P1 to P8. Let $\lambda_1, \dots, \lambda_n \in \Phi_\emptyset$, let $\psi_j = \alpha_j - \beta_j \in \mathrm{PL}_\emptyset$ and reals $x'_j < x_j$ for $1 \le j \le m$, and let $s_0 \in M_\emptyset$ be such that $\bigcup_j\{\psi_j \le x_j\}$ lies in the interior of the set where $s_0$ sees all the $\lambda_i$, $\alpha_j$ and $\beta_j$. Show that some $s \in M_\emptyset$ sees every $\lambda_i$ at every point and has $\bigcup_j\{\psi_j \le x'_j\} \subseteq \mathrm{Mt}^\circ(s, s_0)$.

*Hint.* Choose rationals $q_j \in (x'_j, x_j)$ and apply Theorem 10.2.1 to $\lambda = \sum_i\lambda_i$, the PL function $\psi = \min_j(\psi_j - q_j)$ with the presentation of Lemma 10.1.5, $x = 0$ and $x' = \max_j(x'_j - q_j) < 0$. Then $\{\psi \le 0\} = \bigcup_j\{\psi_j \le q_j\}$, and $s_0$ sees the terms of the presentation of $\psi$ near this set by (V1) and (V2).

**Exercise 10.7.15 (extension).** Suppose that P3 holds with the integer $D$. (a) Show that $\mathrm{Hyp}(i, D - 1)$ follows from P1 alone, for every $i$, by replacing Steps 1 to 4 of the proof of Proposition 10.4.2 with a single gluing. (b) For $D = 1$, deduce that the proof of Section 10.4 needs neither P2 nor P4, P5 or P6, in agreement with Proposition 10.2.4; note that $\mathrm{Sph}(0, 1)$ concerns sets with one independent level, which are empty. (c) For $D = 2$, deduce that in the table of Example 10.4.8 the line for $\mathrm{Hyp}(1, 1)$ needs only P1, so that P2 is used only in Proposition 10.4.4 and in the proof of $\mathrm{Hyp}(0, 0)$.

*Hint.* (a) Choose $c$ by Lemma 10.3.1(c); then $K \cap \{\psi = c\}$ has $D$ independent levels, so it is empty by Lemma 10.3.1(b), and by compactness $|\psi - c| > d$ on $K$ for some small $d > 0$. Apply Lemma 10.3.5(a) on $\mathrm{Box}_i(K \cap \{\psi \ge x\}, B)$ to $s$ and $t$ along $\psi$ across $[c - d/2, c + d/2]$, a band that contains no point of the box. At a point of $\partial\mathrm{Box}_i(K \cap \{\psi \ge x\}, B)$ with $\psi \le c$ one has $r \approx s \approx t$ by the hypothesis on $\partial\mathrm{Box}_i(K \cap \{x \le \psi \le y\}, B)$. (b) For $D = 1$ the chain of Remark 10.4.6 is $\mathrm{Glob}(0) \Leftarrow \mathrm{Hyp}(0, 0)$, and $\mathrm{Hyp}(0, 0)$ is the case $i = 0$ of (a).
