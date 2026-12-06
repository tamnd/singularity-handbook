---
title: "Methods that fail"
nodes: [SG00000018, SG00000016, SG0000000C]
sources: [Nar83, HP19a, Moh87, CDLL26, AT26, Cut15, Cut24, Kuh-book, Kuh10b]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Methods that fail

This section records the methods that are known to stop, with the source and the reason for each. None of them is a target, and none of them refutes G0. A failure of a method shows that a proof of G0 must avoid one step. It does not show that G0 is false. The section first gives four worked examples of the obstructions, and then the list of recorded dead ends. Volume 9, Section 2.2, treats the first group of failures in more detail.

### Four worked examples

**Example 0.6.1 (Narasimhan: no hypersurface of maximal contact).** Let $K$ be a field of characteristic 2, and let
$$f = x^2 + y z^3 + z w^3 + y^7 w \in K[x, y, z, w].$$
Let $\gamma(t) = (t^{32}, t^7, t^{19}, t^{15})$. Then the curve $\gamma$ lies in the locus of order 2 of $f$, and no smooth hypersurface germ at the origin, formal or not, contains it [Nar83].

Node: SG00000018 · Lean: `Singularity.Examples.narasimhan`

*Proof.* In characteristic 2 the partial derivatives are $\partial_x f = 0$, $\partial_y f = z^3 + y^6 w$, $\partial_z f = y z^2 + w^3$ and $\partial_w f = z w^2 + y^7$. On $\gamma$ the four monomials of $f$ are each $t^{64}$, so $f(\gamma(t)) = 4 t^{64} = 0$. Also $z^3 = t^{57} = y^6 w$, $y z^2 = t^{45} = w^3$ and $z w^2 = t^{49} = y^7$, because $57 = 42 + 15$, $45 = 7 + 38$ and $49 = 19 + 30$. So the derivatives vanish on $\gamma$, and each point of $\gamma$ has order 2. Now let $h$ be a power series with $h(\gamma(t)) = 0$. A monomial of degree at least 2 maps to $t^a$ with $a$ a sum of at least two of the numbers $7, 15, 19, 32$. None of these sums is $7$, $15$, $19$ or $32$ (Volume 9, Example 2.2.1, Step 3). So the coefficients of $t^7, t^{15}, t^{19}, t^{32}$ in $h(\gamma(t))$ are the coefficients of $y, w, z, x$ in $h$, and they vanish. Thus $h$ has order at least 2, and $V(h)$ is not smooth at the origin. $\square$

So no induction on a hypersurface sees all the points of order 2 of $f$. A proof in characteristic $p$ must replace maximal contact.

**Example 0.6.2 (the kangaroo: the residual order goes up).** Let $p = 2$, $q = 4$ and
$$f = z^4 + x^2 y^2 w^3 \bigl(w (x + y)^4 + x^{13}\bigr), \qquad E = V(xyw).$$
The residual order of $f$ is 5. Take the point blowup in the $x$-chart with the translation $y \mapsto y + 1$. Then the residual order of the cleaned transform is 7. The increase is $2 = p^{e - 1}$ with $q = p^e$, and the value 7 is larger than the bound 6 that the proof of Moh [Moh87] gives for this step [HP19a, Section 3].

Node: SG00000016 · Lean: `Singularity.Examples.kangaroo`

*Proof.* In characteristic 2, $\pi(x + y) = x + x(y + 1) = xy$. So $\pi(F) = x^{12} (y + 1)^2 w^3 (w y^4 + x^8)$, and $F' = x^{-4} \pi(F) = x^8 w^3 (w y^4 + w y^6 + x^8 + x^8 y^2)$. The monomial $x^8 w^4 y^4 = (x^2 w y)^4$ is the only fourth power, and cleaning removes it. The new divisor is $V(xw)$, and the residual factor is $w y^6 + x^8 + x^8 y^2$, of order 7. Volume 7, Example 1.4.2, gives the details and the bound 6. $\square$

The Lean theorem `Singularity.Examples.kangaroo_increase` proves that 7 exceeds the bound 6. The example does not refute resolution: other centers are permissible (Volume 7, Remark 1.4.4). It shows that the residual order alone is not an invariant that drops.

**Example 0.6.3 (regular but not smooth).** Let $k = \mathbb{F}_p(t)$. Then $V(x^p - t) \subset \mathbb{A}^1_k$ is regular and not smooth over $k$. Also there is a regular curve over $k$ that is not smooth over $k$.

Node: SG0000000C · Lean: `Singularity.exists_regular_not_smooth`

*Proof.* The polynomial $x^p - t$ is irreducible over $k$, because $t$ is not a $p$-th power in $k$. So $A = k[x]/(x^p - t)$ is a field, and $\operatorname{Spec} A$ is regular. Over $\bar k$ we have $x^p - t = (x - t^{1/p})^p$, so $A \otimes_k \bar k$ is not reduced, and $\operatorname{Spec} A$ is not smooth over $k$. For the curve, let $k' = A$ and take $\operatorname{Spec} k'[Y]$. It is regular of dimension 1, and it is not smooth over $k$, because its base change to $\bar k$ is not reduced. $\square$

So over an imperfect field a proof must work with regularity, not with smoothness. A passage to $\bar k$ or to the perfect closure needs a descent statement. This is the reason for the target G7. Example 0.2.8 gives a regular curve over $\mathbb{F}_p(t)$ that becomes singular after a purely inseparable base change.

**Example 0.6.4 (defect).** Let $K$ be the perfect hull of $\mathbb{F}_p((t))$, with the $t$-adic valuation. Let $\vartheta$ be a root of $X^p - X - 1/t$, and let $L = K(\vartheta)$. Then $L/K$ has degree $p$, the value group and the residue field do not change, and so $L/K$ has defect $p$ [Kuh-book].

*Proof sketch.* Let $s_n = \sum_{i=1}^{n} t^{-1/p^i} \in K$. Then $(\vartheta - s_n)^p - (\vartheta - s_n) = t^{-1/p^n}$, so $v(\vartheta - s_n) = -1/p^{n+1}$. These values increase with $n$, and they are bounded by 0. Volume 3, Proposition 3.2.5, proves that the values $v(\vartheta - a)$ for $a \in K$ have no largest element, and that $L/K$ is immediate. Then the lemma of Ostrowski gives defect $p$. $\square$

Defect is the case that the methods of residue characteristic 0 do not see. The targets G5 and G6 treat it.

### The recorded dead ends

**Remark 0.6.5 (Nash blowups).** The iteration of the normalized Nash blowup does not resolve some toric varieties of dimension at least 4, in each characteristic [CDLL26]. So this method fails in dimension 4 in all characteristics. Status: known, cited.

**Remark 0.6.6 (weighted blowups and the pinch point).** In characteristic 2 there is no weighted stack-theoretic resolution of the pinch point that keeps the normal crossings locus [AT26, Theorem 1.4.1]. Status: cited from a 2026 preprint. The project checked the abstract, and it did not check the proof. So the weighted method of characteristic 0 does not carry over to characteristic 2 in this form.

**Remark 0.6.7 (germ-local invariants).** For the core equation of order $e = 3$, there is no germ-local invariant that does not increase at point blowups and dominates the residual order, for $n \ge 4$ and $p \ge 3$, and for $n \ge 5$ and $p = 2$. Status: [U], project research notes. It has no checked proof, and no target of the tree depends on it. If it is true, an invariant that drops must use data that is not local at the germ.

**Proposition 0.6.8 (three refuted Lean entries of T5).** The three statements `Singularity.T5Assembly.SecondLevelExchange`, `Singularity.T5Assembly.AlgebraicTypeTermination` and `Singularity.T5Termination.AlgebraicTypeTerminationCellFour` are false for each prime $p$.

Status: proved on paper; the Lean proof takes three named statements as hypotheses. The hypotheses are `Singularity.T5HenselDescent.TwoAgainstOne`, `Singularity.T5ExchangeFailure.HenselizationRelAlgClosed` and `Singularity.T5ExchangeFailure.ExchangeFailureFieldExists`.

Lean: `Singularity.T5ExchangeFailure.not_secondLevelExchange`, `Singularity.T5ExchangeFailure.not_algebraicTypeTermination` and `Singularity.T5ExchangeFailure.not_algebraicTypeTerminationCellFour`, in Release 0.10.30 of tamnd/singularity-lean.

The three statements were proposed as steps of T5. They ask for a termination that is too strong. Their refutation does not touch the algebraic type of T5, which is open, and it does not touch $\mathrm{K3}_4$.

**Remark 0.6.9 (local monomialization with defect).** Cutkosky shows that local monomialization, and also weak local monomialization, can fail along a valuation for an extension of algebraic local rings in function fields of dimension at least 2 over a field of positive characteristic [Cut15]. He also gives a counterexample to strong local monomialization in a tower of two independent defect Artin-Schreier extensions [Cut24]. These results refute local monomialization for some finite extensions with defect. They do not refute local uniformization, and they do not refute the one element statement of Chapter 8. Status: known, cited.

**Remark 0.6.10 (the minimal model programme).** What the minimal model programme in characteristic $p$ does not give for G0 is summarized in Chapter 9, Section 9.10. That section is not yet written, and this volume makes no claim about it here.

**Remark 0.6.11 (the arc chart method for the monomial Jacobian condition).** The monomial Jacobian condition $\mathrm{MJ}(n, k)$ (Volume 9, Definition 2.8.12) implies local uniformization (Volume 9, Proposition 2.8.13). It holds for $n = 1$ in Lean and for $n = 2$ on paper (Volume 9, Theorem 11.11.9). The arc chart method that was meant to prove it in general is refuted for some pairs with $s = 1$ and $n \ge 3$ (Volume 9, Theorems 11.15.7 and 11.16.10), and Volume 9, Theorem 11.51.4, gives a free rank obstruction. The tree keeps the condition as G4.9, not pursued. It has no issue, no Lean module and no chapter. The details are in Volume 9, Chapter 11.

### Exercises

1. Verify that the curve $\gamma$ of Example 0.6.1 lies in the singular locus of $V(f)$ in characteristic 2. Hint: compute the three exponents $57$, $45$ and $49$ on both sides.
2. Compute the residual order before and after the blowup of Example 0.6.2. Hint: before the blowup, divide $F$ by the largest monomial in $x$, $y$ and $w$ that divides it.
3. Show that $V(x^p - t) \subset \mathbb{A}^1_{\mathbb{F}_p(t)}$ is regular and not smooth. Hint: Example 0.6.3.
4. Let $k$ be algebraically closed of characteristic $p$. Show that every member of the linear system spanned by $x^p$, $y^p$ and $z^p$ on $\mathbb{A}^3_k$ is singular. So the theorem of Bertini fails in characteristic $p$. Hint: a member is $a x^p + b y^p + c z^p = (a' x + b' y + c' z)^p$, and all its partial derivatives vanish.

### Status

- Examples 0.6.1 and 0.6.2 are proved on paper and in Lean, for the formal statement in Example 0.6.1 and for the computation in the given coordinates in Example 0.6.2.
- Example 0.6.3 is proved on paper and in Lean.
- Example 0.6.4 is known, and it is cited.
- Remarks 0.6.5 and 0.6.9 are known, and they are cited. Remark 0.6.6 is cited from a preprint whose proof the project did not check.
- Remark 0.6.7 is [U].
- Proposition 0.6.8 is proved on paper; the Lean proof takes three named statements as hypotheses.
- Remark 0.6.11 records refuted methods for the monomial Jacobian condition. The condition itself is open for $n \ge 3$ and is not pursued.

### Notes and references

- [Nar83] R. Narasimhan, Hyperplanarity of the equimultiple locus, Proc. AMS 87 (1983), 403-408. Cited for Example 0.6.1.
- [Moh87] T. T. Moh, Publ. RIMS 23 (1987). Cited for the bound on the increase of the residual order.
- [HP19a] H. Hauser and S. Perlega, J. Algebraic Geom. 28 (2019), arXiv:1802.05010. Cited: Section 3, for Example 0.6.2.
- [CDLL26] Castillo-Duarte-Leyton-Álvarez-Liendo, Ann. of Math. 203 (2026), arXiv:2409.19767. Cited for Remark 0.6.5.
- [AT26] Abramovich-Temkin, arXiv:2602.15612. Cited: Theorem 1.4.1, for Remark 0.6.6.
- [Cut15] S. D. Cutkosky, Math. Ann. 362 (2015), arXiv:1404.7459. Cited for Remark 0.6.9.
- [Cut24] S. D. Cutkosky, A counterexample to strong local monomialization in a tower of two independent defect Artin-Schreier extensions, Ann. Fac. Sci. Toulouse Math. (6) 33 (2024) 915-935. Cited for Remark 0.6.9.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory (book draft). Cited for Example 0.6.4 and the lemma of Ostrowski.
- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010). Used for the classes of defect extensions in G6.
