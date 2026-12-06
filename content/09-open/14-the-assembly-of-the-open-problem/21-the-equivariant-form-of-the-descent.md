---
title: "The equivariant form of the descent"
nodes: [SG0000001E, SG0000001H]
sources: [Mat, Eis95, EP, KK05, KK09, Tem13, Tem17, ILO14]
status: drafted
drafted_by: writer
reviewed_by: []
---

## The equivariant form of the descent

Section 14.15 defines the descent statement HD($F'/F$) for a finite extension $F'$ of $F$ inside the henselization $h(F)$ (Definition 14.15.8). Kernel K3 needs HD($F_n/F$) for the test valuations (Remark 14.15.11). Kernel G needs the split descent, and Corollaries 14.20.3 and 14.20.8 make it a descent of the same kind along $F_s = F[k_s]$. Section 14.15 proves that the isolation statement Iso($F'/F$) implies HD($F'/F$). This section attacks HD($F'/F$) directly. The arguments work in each dimension, so they work in dimension 4. We choose a good generator of $F'$, and then we ask which local models of $\nu'$ come from models of $F$. The results are these.

1. The field $F'$ has a generator $\theta$ that is étale at the center: $\theta$ lies in the maximal ideal of $\nu'$, it is a unit for each other extension of $\nu$, and $Q'(\theta)$ is a unit, where $Q$ is the minimal polynomial (Lemma 14.21.1). Over each normal affine model $A$ of $\nu$ that contains the coefficients of $Q$, the local ring of $A'$ at the center of $\nu'$ is a local ring of the standard étale algebra $A[T]/(Q)$ with $Q'$ inverted (Proposition 14.21.3).
2. The blow-up of an ideal of $A$ descends without isolation. For each nonzero ideal $I$ of $A$, the ring $\mathcal{O}(A, I, \nu)$ is regular if and only if $\mathcal{O}(A', IA', \nu')$ is regular (Proposition 14.21.5). So an ideal $I'$ of $A'$ descends when it agrees near the center with the extension of an ideal of $A$. The isolation condition (Iso) is one way to get this. The local models of $\nu'$ over $A'$ that come from models of $F$ are exactly the normal rings $\mathcal{O}(A', IA', \nu')$ with $I \subseteq A$ (Corollary 14.21.7).
3. Let $F'/F$ be Galois with group $G$. A normal local model of $\nu'$ over $A'$ comes from a model of $F$ if and only if it is the local ring at the center of a $G$-stable affine model (Proposition 14.21.8). So HD($F'/F$) is equivalent to the statement EqLU($F'/F$) of equivariant local uniformization at $\nu'$ (Corollary 14.21.9). This is the form for our extensions of an equivalence that Temkin states in [Tem13, Section 1.4]. The conjugates of $\nu'$ under $G$ are pairwise distinct. So an equivariant model must be regular at the centers of $|G|$ distinct valuations at once.
4. A local model that comes from $F$ agrees with its conjugates (Lemma 14.21.10). Example 14.21.11 gives, in dimension 4 and in each characteristic, a quadratic extension inside $h(F)$ and a regular local model $S$ of $\nu'$ that does not come from any model of $F$. The model $S$ is the blow-up of a regular center. The smallest $G$-stable ring that contains its chart either leaves the valuation ring or is singular at the center. In this example HD holds, because $\nu$ is an Abhyankar valuation. So local uniformization on $F'$ can give regular models that do not descend, also when the descent holds.

HD($F'/F$) stays open in general. Remark 14.21.12 states the obstruction, Remark 14.21.13 says what remains for kernels K3 and G, and Remark 14.21.14 compares the results with the literature. Kernel K3, kernel G, kernel P and Target T0 stay open.

### The setting

We keep the setting of Section 14.15. So $k$ is a field, $(F, \nu)$ is a valued function field over $k$, $h(F)$ is its henselization with the valuation $w$, and $F'$ is a field with $F \subseteq F' \subseteq h(F)$ and $F'/F$ finite. The valuation $\nu'$ is the restriction of $w$ to $F'$. Affine models, centers and uniformizing models are as in Section 14.15. For an affine model $A$ of $\nu$ with center $\mathfrak{p}$, $A'$ is the integral closure of $A$ in $F'$, and $\mathfrak{p}'$ is the center of $\nu'$ on $A'$. For a domain $R$, a valuation $\mu$ with $R \subseteq \mathcal{O}_\mu$ and a nonzero finitely generated ideal $I$ of $R$, the ring $\mathcal{O}(R, I, \mu)$ is the local ring of Lemma 14.13.5.

The extension $F'/F$ is separable, because $h(F)/F$ is separable (fact (a) of Section 3.45). By Corollary 14.15.4 with $F'' = F'$, the field $h(F)$ is a henselization of $F'$. Henselian means here what it means in Section 14.20: if $P \in \mathcal{O}_w[X]$ is monic and its reduction has a simple root $\xi$ in $\kappa_w$, then $P$ has exactly one root in $\mathcal{O}_w$ with residue $\xi$.

We write $\mathcal{O}'$ for the integral closure of $\mathcal{O}_\nu$ in $F'$. By [EP, Theorem 3.1.3], used in the same way in Section 12.18, $\mathcal{O}'$ is the intersection of the rings $\mathcal{O}_\mu$ over the extensions $\mu$ of $\nu$ to $F'$. These extensions are finite in number. The ring $\mathcal{O}'$ is semilocal, its maximal ideals are the ideals $\mathfrak{m}_\mu \cap \mathcal{O}'$, these ideals are pairwise distinct, and the localization of $\mathcal{O}'$ at $\mathfrak{m}_\mu \cap \mathcal{O}'$ is $\mathcal{O}_\mu$.

We fix an algebraic closure $\bar F$ of $h(F)$ and an extension $\bar\nu$ of $w$ to $\bar F$. The valued field $(\bar F, \bar\nu)$ is henselian. Indeed, a monic $P$ over $\mathcal{O}_{\bar\nu}$ is a product of factors $X - r_i$ with $r_i \in \bar F$. Each $r_i$ is integral over $\mathcal{O}_{\bar\nu}$, so it lies in $\mathcal{O}_{\bar\nu}$. If the reduction of $P$ has a simple root $\xi$, then exactly one $r_i$ has the residue $\xi$.

A *local model* of $\nu'$ is the local ring $C_{\mathfrak{c}}$ of an affine model $C$ of $\nu'$ at the center $\mathfrak{c}$ of $\nu'$ on $C$. When $F'/F$ is Galois, we write $G = \operatorname{Gal}(F'/F)$. An affine model $C$ of $\nu'$ is *$G$-stable* if $g(C) = C$ for each $g \in G$. For $g \in G$ we write $\nu' \circ g$ for the valuation $a \mapsto \nu'(g(a))$ of $F'$.

### An étale generator

**Lemma 14.21.1 (an étale generator).** There is an element $\theta \in \mathcal{O}'$ with these properties.

1. $F' = F(\theta)$, $\nu'(\theta) > 0$, and $\mu(\theta) = 0$ for each extension $\mu \ne \nu'$ of $\nu$ to $F'$.
2. The minimal polynomial $Q$ of $\theta$ over $F$ is monic with coefficients in $\mathcal{O}_\nu$, and it is separable. Its constant term $Q(0)$ lies in $\mathfrak{m}_\nu$, and $\nu(Q'(0)) = 0$ and $\nu'(Q'(\theta)) = 0$.
3. Let $\tau \colon F' \to \bar F$ be an embedding over $F$ that is not the inclusion. Then $\bar\nu \circ \tau \ne \nu'$, and $\bar\nu(\tau(\theta)) = 0$.

Status: proved here, given fact (a) of Section 3.45, Corollary 14.15.4 and [EP, Theorem 3.1.3].

Lean: not in Lean.

*Proof.* We first prove the first claim of part 3. It does not depend on $\theta$. Let $\tau \colon F' \to \bar F$ be an embedding over $F$ with $\bar\nu \circ \tau = \nu'$. Through $\tau$, the field $(\bar F, \bar\nu)$ is a henselian valued field extension of $(F', \nu')$. The field $h(F)$ is a henselization of $F'$, so fact (a) for $F'$ gives an embedding $\varphi \colon h(F) \to \bar F$ that respects the valuations and restricts to $\tau$ on $F'$. Then $\varphi$ is an embedding of $h(F)$ into $\bar F$ over $F$ that respects the valuations. The inclusion of $h(F)$ in $\bar F$ is another one. By the uniqueness in fact (a) for $F$, $\varphi$ is the inclusion. So $\tau$ is the inclusion.

If $\nu$ is trivial, then $F$ is henselian, so $h(F) = F$ and $F' = F$, and $\theta = 0$ has all the properties. Assume now that $\nu$ is not trivial, and fix a nonzero $c \in \mathfrak{m}_\nu$. Let $\mu_1, \dots, \mu_r$ be the extensions of $\nu$ to $F'$ other than $\nu'$, put $\mathfrak{n}' = \mathfrak{m}_{\nu'} \cap \mathcal{O}'$ and $\mathfrak{n}_j = \mathfrak{m}_{\mu_j} \cap \mathcal{O}'$. These are the maximal ideals of $\mathcal{O}'$, and they are pairwise distinct. By the Chinese remainder theorem there is $e \in \mathcal{O}'$ with $e \in \mathfrak{n}'$ and $e - 1 \in \mathfrak{n}_j$ for each $j$. The extension $F'/F$ is finite and separable, so it has a primitive element. After we multiply it by a nonzero element of $\mathcal{O}_\nu$, it is integral over $\mathcal{O}_\nu$. Call it $\theta_0$. For $i \ge 1$ put $\theta_i = e + c^i \theta_0$. Each maximal ideal of $\mathcal{O}'$ lies over $\mathfrak{m}_\nu$, so it contains $c^i \theta_0$. So $\theta_i \in \mathfrak{n}'$ and $\theta_i \notin \mathfrak{n}_j$ for each $j$. The extension $F'/F$ has only finitely many intermediate fields, so $F(\theta_i) = F(\theta_j)$ for some $i < j$. Call this field $L$. Then $(c^i - c^j)\theta_0 = \theta_i - \theta_j \in L$, and $c^i - c^j \ne 0$ because $\nu(c^i) \ne \nu(c^j)$. So $\theta_0 \in L$ and $L = F'$. Put $\theta = \theta_i$.

1. We have $F' = F(\theta)$, and $\nu'(\theta) > 0$ because $\theta \in \mathfrak{n}'$. The element $\theta$ is a unit in the localization of $\mathcal{O}'$ at $\mathfrak{n}_j$, which is $\mathcal{O}_{\mu_j}$. So $\mu_j(\theta) = 0$.

2 and 3. The element $\theta$ is integral over $\mathcal{O}_\nu$. The coefficients of $Q$ are sums of products of conjugates of $\theta$, so they are integral over $\mathcal{O}_\nu$, and they lie in $F$. The ring $\mathcal{O}_\nu$ is integrally closed, so $Q \in \mathcal{O}_\nu[T]$. The polynomial $Q$ is separable, because $F'/F$ is separable. Let $\tau_1, \dots, \tau_d$ be the embeddings of $F'$ into $\bar F$ over $F$, with $\tau_1$ the inclusion. Then $Q = \prod_l (T - \tau_l(\theta))$. For $l \ge 2$ the valuation $\bar\nu \circ \tau_l$ is an extension of $\nu$ to $F'$, and it differs from $\nu'$ by the first step. So it is one of the $\mu_j$, and $\bar\nu(\tau_l(\theta)) = 0$ by part 1. This proves part 3. Now $Q(0) = \pm \prod_l \tau_l(\theta)$ has the value $\nu'(\theta) > 0$, so $Q(0) \in \mathfrak{m}_\nu$. Next, $Q'(\theta) = \prod_{l \ge 2} (\theta - \tau_l(\theta))$, and each factor has the value $0$. Last, $Q'(0)$ is $\pm$ the sum over $l$ of the products $\prod_{l' \ne l} \tau_{l'}(\theta)$. The term for $l = 1$ has the value $0$, and each other term contains the factor $\theta$, so it has a positive value. So $\nu(Q'(0)) = 0$. $\square$

We fix $\theta$ and $Q$ as in Lemma 14.21.1 for the rest of the section, and we put $\Delta = Q'(\theta)$ and $d = [F' : F]$.

**Lemma 14.21.2 (an étale local ring).** Let $C$ be an affine model of $\nu$ that contains the coefficients of $Q$, and let $\mathfrak{c}$ be the center of $\nu$ on $C$. Then $C[\theta] \subseteq \mathcal{O}_{\nu'}$, and $C[\theta] \cong C[X]/(Q(X))$. Let $D$ be the local ring of $C[\theta]$ at the center of $\nu'$. Then $C_{\mathfrak{c}} \to D$ is flat and local, $\mathfrak{c} D$ is the maximal ideal of $D$, and $C_{\mathfrak{c}}$ is regular if and only if $D$ is regular.

Status: proved here, given Lemma 14.21.1 and [Mat, Theorem 23.7 (i) and (ii)].

Lean: not in Lean.

*Proof.* The element $\theta$ lies in $\mathcal{O}_{\nu'}$, so $C[\theta] \subseteq \mathcal{O}_{\nu'}$. Let $g \in C[X]$ with $g(\theta) = 0$. Division by the monic $Q$ gives $g = Qh + r$ with $h, r \in C[X]$ and $\deg r < d$. Then $r(\theta) = 0$, so $r = 0$, because $Q$ is the minimal polynomial. So $C[\theta] \cong C[X]/(Q(X))$, and $C[\theta]$ is a free $C$-module with basis $1, \theta, \dots, \theta^{d-1}$. Let $\mathfrak{c}_1$ be the center of $\nu'$ on $C[\theta]$. Then $\mathfrak{c}_1 \cap C = \mathfrak{c}$, and $D = C[\theta]_{\mathfrak{c}_1}$ is a localization of the free $C_{\mathfrak{c}}$-module $C_{\mathfrak{c}}[\theta]$. So $C_{\mathfrak{c}} \to D$ is flat and local.

The fibre $D/\mathfrak{c} D$ is a localization of $\kappa(\mathfrak{c})[X]/(\bar Q)$, where $\bar Q$ is the image of $Q$. The primes of this ring are the ideals $(P)$ for the monic irreducible factors $P$ of $\bar Q$. Let $(P)$ be the image of $\mathfrak{c}_1$. The element $\Delta$ has the value $0$, so $\Delta \notin \mathfrak{c}_1$ and $P$ does not divide $\bar Q'$. If $P^2$ divided $\bar Q$, then $P$ would divide $\bar Q'$. So $\bar Q = P H$ with $P \nmid H$. Then $H$ is a unit in $\kappa(\mathfrak{c})[X]_{(P)}$, and $D/\mathfrak{c} D = \kappa(\mathfrak{c})[X]_{(P)}/(P)$ is a field. So $\mathfrak{c} D$ is the maximal ideal of $D$. The rings $C_{\mathfrak{c}}$ and $D$ are Noetherian. By [Mat, Theorem 23.7 (i)], if $D$ is regular, then $C_{\mathfrak{c}}$ is regular. The fibre is a field, so it is regular, and [Mat, Theorem 23.7 (ii)] gives the converse. $\square$

**Proposition 14.21.3 (the étale chart at the center).** Let $A$ be a normal affine model of $\nu$ that contains the coefficients of $Q$, with center $\mathfrak{p}$.

1. $\theta \in A'$ and $\Delta A' \subseteq A[\theta]$. So $A'[1/\Delta] = A[\theta][1/\Delta]$, and this ring is isomorphic to the standard étale $A$-algebra $(A[T]/(Q))[1/Q']$.
2. $\Delta \notin \mathfrak{p}'$, and $A'_{\mathfrak{p}'}$ is the local ring of $A[\theta]$ at the center of $\nu'$. So $A_{\mathfrak{p}} \to A'_{\mathfrak{p}'}$ is flat and local, $\mathfrak{p} A'_{\mathfrak{p}'}$ is the maximal ideal, and $A_{\mathfrak{p}}$ is regular if and only if $A'_{\mathfrak{p}'}$ is regular.
3. The model $A$ is adapted to $\{\theta\}$ (Definition 14.15.1). So Lemma 14.15.2 and Theorem 14.15.6 apply to $A$ with $Z' = \{\theta\}$, and the residue fields of $A_{\mathfrak{p}}$ and $A'_{\mathfrak{p}'}$ are equal.

Each normal affine model $B \supseteq A$ of $\nu$ again contains the coefficients of $Q$, so the proposition applies to $B$.

Status: proved here, given Lemmas 14.21.1, 14.21.2, 14.13.5 and 14.15.2 and fact (d) of Section 3.45.

Lean: not in Lean.

*Proof.* 1. The polynomial $Q$ is monic with coefficients in $A$, and $Q(\theta) = 0$. So $\theta$ is integral over $A$, and $\theta \in A'$. In $A[\theta][T]$ write $Q(T) = (T - \theta)(b_0 + b_1 T + \dots + b_{d-1} T^{d-1})$ with $b_j \in A[\theta]$. Let $\tau_1, \dots, \tau_d$ be the embeddings of $F'$ into $\bar F$ over $F$. The roots $\tau_l(\theta)$ of $Q$ are distinct. For $0 \le i \le d - 1$, Lagrange interpolation at these roots gives
$$T^i = \sum_{l=1}^{d} \tau_l(\theta)^i \, \frac{Q(T)}{(T - \tau_l(\theta)) \, Q'(\tau_l(\theta))},$$
because both sides have degree less than $d$ and agree at the $d$ roots. We apply $\tau_l$ to the factorization of $Q$, and we compare the coefficients of $T^j$. This gives $\operatorname{Tr}_{F'/F}(\theta^i b_j / \Delta) = \delta_{ij}$. So the elements $b_j/\Delta$ form the basis of $F'$ over $F$ that is dual to $1, \theta, \dots, \theta^{d-1}$ for the trace form. Let $b \in A'$, and write $b = \sum_j c_j b_j/\Delta$ with $c_j \in F$. Then $c_i = \operatorname{Tr}_{F'/F}(b\theta^i)$. This trace is a sum of conjugates of $b\theta^i$, so it is integral over $A$, and it lies in $F$. The ring $A$ is normal, so $c_i \in A$. So $\Delta b = \sum_j c_j b_j \in A[\theta]$. This gives $A[\theta] \subseteq A' \subseteq A[\theta][1/\Delta]$, and so $A'[1/\Delta] = A[\theta][1/\Delta]$. By Lemma 14.21.2, with the variable $T$ in place of $X$, $A[\theta] \cong A[T]/(Q)$, and $\Delta$ corresponds to the image of $Q'$.

2. We have $\nu'(\Delta) = 0$ and $A' \subseteq \mathcal{O}_{\nu'}$, so $\Delta \notin \mathfrak{p}'$. Let $\mathfrak{c}_1$ be the center of $\nu'$ on $A[\theta]$. Then $A[\theta] \subseteq A' \subseteq A[\theta][1/\Delta] \subseteq A[\theta]_{\mathfrak{c}_1}$. By Lemma 14.13.5, part 2, $A'_{\mathfrak{p}'} = A[\theta]_{\mathfrak{c}_1}$. The other claims are Lemma 14.21.2 for $C = A$.

3. Put $S = A_{\mathfrak{p}}$. It is normal. The reduction of $Q$ modulo $\mathfrak{m}_S$ has the root $0$, because $Q(0) \in A \cap \mathfrak{m}_\nu = \mathfrak{p}$. This root is simple, because $\nu(Q'(0)) = 0$. The ring $S^h$ is a henselian local ring (fact (d) of Section 3.45). So $Q$ has a root $\eta$ in the maximal ideal of $S^h$. The map $\iota \colon S^h \to \mathcal{O}_{h(F)}$ of Definition 14.15.1 is local, so $\iota(\eta)$ is a root of $Q$ in $\mathcal{O}_w$ with residue $0$. The element $\theta$ is another such root. The field $h(F)$ is henselian, so $\iota(\eta) = \theta$. So $\theta \in \iota(S^h)$, and $A$ is adapted to $\{\theta\}$. Lemma 14.15.2, part 2, gives the equality of the residue fields. $\square$

### Extended ideals descend

**Lemma 14.21.4 (the blow-up depends on the ideal near the center).** Let $R$ be a Noetherian domain, let $\mu$ be a valuation of its fraction field with $R \subseteq \mathcal{O}_\mu$, let $\mathfrak{c}$ be the center of $\mu$ on $R$, and let $I$ be a nonzero ideal of $R$. Then $\mathcal{O}(R, I, \mu) = \mathcal{O}(R_{\mathfrak{c}}, I R_{\mathfrak{c}}, \mu)$. So $\mathcal{O}(R, I, \mu)$ depends only on $I R_{\mathfrak{c}}$.

Status: proved here, given Lemma 14.13.5.

Lean: not in Lean.

*Proof.* Let $f \in I$ be $\mu$-minimal. An element of $I R_{\mathfrak{c}}$ is $g/s$ with $g \in I$ and $s \in R \setminus \mathfrak{c}$, and $\mu(g/s) = \mu(g) \ge \mu(f)$. So $f$ is $\mu$-minimal in $I R_{\mathfrak{c}}$. Let $\mathfrak{c}'$ be the center of $\mu$ on $R[I/f]$. An element $s \in R \setminus \mathfrak{c}$ has the value $0$, so $s \notin \mathfrak{c}'$. So $a/s$ and $(g/s)/f = (g/f) \cdot (1/s)$ lie in $R[I/f]_{\mathfrak{c}'}$ for $a \in R$ and $g \in I$. This gives $R[I/f] \subseteq R_{\mathfrak{c}}[I R_{\mathfrak{c}}/f] \subseteq R[I/f]_{\mathfrak{c}'}$, and Lemma 14.13.5, part 2, gives the claim. $\square$

**Proposition 14.21.5 (extended ideals descend).** Let $A$ be a normal affine model of $\nu$ that contains the coefficients of $Q$. Let $I$ be a nonzero ideal of $A$, let $f \in I$ be $\nu$-minimal, put $C = A[I/f]$, and let $\mathfrak{c}$ be the center of $\nu$ on $C$.

1. The element $f$ is $\nu'$-minimal in $IA'$, and $A'[IA'/f]$ is the ring $C \cdot A'$ that $C$ and $A'$ generate.
2. $\mathcal{O}(A', IA', \nu')$ is the local ring of $C[\theta]$ at the center of $\nu'$. So $\mathcal{O}(A, I, \nu) = C_{\mathfrak{c}}$ is regular if and only if $\mathcal{O}(A', IA', \nu')$ is regular.
3. Let $B$ be the integral closure of $C$ in $F$, and let $\mathfrak{n}'$ be the center of $\nu'$ on $B'$. Then $B$ is a normal affine model of $\nu$ with $A \subseteq B$. If $\mathcal{O}(A', IA', \nu')$ is normal, then $\mathcal{O}(A', IA', \nu') = B'_{\mathfrak{n}'}$.
4. Let $I' \subseteq A'$ be a nonzero ideal, and put $I_0 = I' A'_{\mathfrak{p}'} \cap A$. Assume this condition.

(Ext) $I' A'_{\mathfrak{p}'} = I_0 A'_{\mathfrak{p}'}$.

Then $\mathcal{O}(A', I', \nu') = \mathcal{O}(A', I_0 A', \nu')$. So if $\mathcal{O}(A', I', \nu')$ is regular, then $A[I_0/f_0]$ is regular at its center, for a $\nu$-minimal $f_0 \in I_0$. The condition (Iso) of Theorem 14.15.6 implies (Ext).

Status: proved here, given Lemmas 14.13.5, 14.21.2 and 14.21.4, Proposition 14.21.3, Theorem 14.15.6 and [Eis95, Corollary 13.13].

Lean: not in Lean.

*Proof.* 1. An element of $IA'$ is $\sum_i g_i a_i$ with $g_i \in I$ and $a_i \in A' \subseteq \mathcal{O}_{\nu'}$. Its value is at least $\min_i \nu(g_i) \ge \nu(f)$. So $f$ is $\nu'$-minimal in $IA'$. The ring $A'[IA'/f]$ is generated by $A'$ and the elements $(\sum_i g_i a_i)/f = \sum_i (g_i/f) a_i$. So it is $C \cdot A'$.

2. By Proposition 14.21.3, part 1, $A' \subseteq A[\theta][1/\Delta]$, so $C[\theta] \subseteq C \cdot A' \subseteq C[\theta][1/\Delta]$. Let $\mathfrak{c}_1$ be the center of $\nu'$ on $C[\theta]$. Then $\Delta \notin \mathfrak{c}_1$, so $C[\theta][1/\Delta] \subseteq C[\theta]_{\mathfrak{c}_1}$. Lemma 14.13.5, part 2, and part 1 give $\mathcal{O}(A', IA', \nu') = C[\theta]_{\mathfrak{c}_1}$. The ring $C$ is an affine model of $\nu$ that contains $A$, so Lemma 14.21.2 applies to $C$.

3. The ring $B$ is finite over $C$ [Eis95, Corollary 13.13], so it is an affine model of $\nu$. It lies in $\mathcal{O}_\nu$, because $\mathcal{O}_\nu$ is integrally closed. The ring $B'$ is the integral closure of $C$ in $F'$. It contains $C[\theta]$, and it is integral over $C[\theta]$. Put $D = C[\theta]_{\mathfrak{c}_1}$, and assume that $D$ is normal. The fraction field of $D$ is $F'$, so $B' \subseteq D$. This gives $C[\theta] \subseteq B' \subseteq D$, and Lemma 14.13.5, part 2, gives $B'_{\mathfrak{n}'} = D$.

4. The ideal $I_0$ is nonzero, because $I'$ is nonzero and (Ext) holds. By Lemma 14.21.4 for $R = A'$,
$$\mathcal{O}(A', I', \nu') = \mathcal{O}(A'_{\mathfrak{p}'}, I'A'_{\mathfrak{p}'}, \nu') = \mathcal{O}(A'_{\mathfrak{p}'}, I_0 A'_{\mathfrak{p}'}, \nu') = \mathcal{O}(A', I_0 A', \nu').$$
Part 2 for $I_0$ gives the second claim. Now assume (Iso). By Proposition 14.21.3, part 3, Theorem 14.15.6 applies with $Z' = \{\theta\}$. It gives a nonzero ideal $I_1$ of $A$ with $I_1 A'_{\mathfrak{p}'} = I' A'_{\mathfrak{p}'}$. Then $I_1 \subseteq I_0$, so $I' A'_{\mathfrak{p}'} = I_1 A'_{\mathfrak{p}'} \subseteq I_0 A'_{\mathfrak{p}'} \subseteq I' A'_{\mathfrak{p}'}$. This is (Ext). $\square$

Proposition 14.21.5 does not use isolation. An ideal of $A$ can lie in $\mathfrak{p}'$ and in all the other primes over $\mathfrak{p}$, and its blow-up still descends. Isolation is a way to see that an ideal $I'$ of $A'$ comes from $A$ near $\mathfrak{p}'$. Exercise 3 gives an ideal with (Ext) and without (Iso).

**Definition 14.21.6 (descended local models, and EqLU).** Let $A$ be a normal affine model of $\nu$ that contains the coefficients of $Q$.

1. A local model $T$ of $\nu'$ *descends over $A$* if there is an affine model $B \supseteq A$ of $\nu$ with $T = B'_{\mathfrak{n}'}$, where $\mathfrak{n}'$ is the center of $\nu'$ on $B'$.
2. Let $F'/F$ be Galois with group $G$. EqLU($F'/F$) is the statement: if $\nu'$ has local uniformization on $F'$, then for each finite $Z' \subseteq \mathcal{O}_{\nu'}$ there is a $G$-stable affine model $C$ of $\nu'$ whose local ring at the center of $\nu'$ is regular and contains $Z'$.

Status: definitions. EqLU($F'/F$) is open in general.

Lean: not in Lean.

In part 2 we ask for $Z' \subseteq C_{\mathfrak{c}}$, and not for $Z' \subseteq C$. A $G$-stable $C$ lies in each ring $\mathcal{O}_{\nu' \circ g}$ (Corollary 14.21.9, part 3), and an element of $Z'$ need not lie there.

**Corollary 14.21.7 (the descended local models).** Let $A$ be a normal affine model of $\nu$ that contains the coefficients of $Q$, and let $T$ be a local model of $\nu'$.

1. $T$ descends over $A$ if and only if $T$ is normal and $T = \mathcal{O}(A', IA', \nu')$ for a nonzero ideal $I$ of $A$.
2. If $T$ descends over $A$, then $T = B'_{\mathfrak{n}'}$ for a normal affine model $B \supseteq A$ of $\nu$. For each such $B$, the ring $T$ is regular if and only if $B$ is regular at its center.
3. $\nu$ has local uniformization on $F$ if and only if, for each normal affine model $A$ of $\nu$ that contains the coefficients of $Q$, some regular local model of $\nu'$ descends over $A$.

Status: proved here, given Lemma 14.13.5, Propositions 14.21.3 and 14.21.5 and [Eis95, Corollary 13.13].

Lean: not in Lean.

*Proof.* 2. Let $T = B'_{\mathfrak{n}'}$ with $B \supseteq A$. The integral closure $\tilde B$ of $B$ in $F$ is finite over $B$ [Eis95, Corollary 13.13], so it is a normal affine model of $\nu$ with $A \subseteq \tilde B$. Its integral closure in $F'$ is $B'$. So we may take $B$ normal. Then Proposition 14.21.3, part 2, for $B$ gives the claim on regularity.

1. Assume that $T$ descends, and take $B$ normal as in part 2. Write $B = A[b_1, \dots, b_m]$. There is a nonzero $h \in A$ with $h b_i \in A$ for each $i$, because $F$ is the fraction field of $A$. Put $I = (h, hb_1, \dots, hb_m)$. By Lemma 14.13.5, part 5, $h$ is $\nu$-minimal in $I$, and $A[I/h] = B$. By Proposition 14.21.5, part 2, $\mathcal{O}(A', IA', \nu')$ is the local ring of $B[\theta]$ at the center of $\nu'$. By Proposition 14.21.3, part 2, for $B$, this local ring is $B'_{\mathfrak{n}'} = T$. The ring $B'$ is normal, so $T$ is normal. The converse is Proposition 14.21.5, part 3.

3. Assume local uniformization on $F$, and let $A$ be as stated. There is a uniformizing model $B \supseteq A$ for a finite set of generators of $A$. Its local ring at the center is regular, so it is normal. So the integral closure of $B$ in $F$ has the same local ring at its center, by Lemma 14.13.5, part 2. So we may take $B$ normal. By part 2, $B'_{\mathfrak{n}'}$ is regular, and it descends over $A$. Conversely, let $Z \subseteq \mathcal{O}_\nu$ be finite. Choose generators of $F$ over $k$, and replace each generator $x$ with $1/x$ if $x \notin \mathcal{O}_\nu$. This gives $x_1, \dots, x_n \in \mathcal{O}_\nu$ that generate $F$ over $k$. Let $A$ be the integral closure in $F$ of $k[Z, x_1, \dots, x_n, \text{the coefficients of } Q]$. It is finite over this ring [Eis95, Corollary 13.13], and it lies in $\mathcal{O}_\nu$, because $\mathcal{O}_\nu$ is integrally closed. So it is a normal affine model of $\nu$. If a regular local model $T$ descends over $A$, then part 2 gives a normal $B \supseteq A \supseteq Z$ that is regular at its center. $\square$

Part 3 is Proposition 14.15.5 in the language of descended local models. Corollary 14.21.7 says which regular local models of $\nu'$ a proof of HD($F'/F$) must produce. Local uniformization on $F'$ gives regular local models of $\nu'$ with no control on the ideal near $\mathfrak{p}'$.

### The Galois case

**Proposition 14.21.8 (descent and stability).** Let $F'/F$ be Galois with group $G$, and let $A$ be a normal affine model of $\nu$ that contains the coefficients of $Q$. Let $T$ be a normal local model of $\nu'$ with $A' \subseteq T$.

1. $T$ descends over $A$ if and only if $T$ is the local ring at the center of $\nu'$ of a $G$-stable affine model $C \supseteq A'$ of $\nu'$.
2. Let $C$ be an affine model of $\nu'$ with local ring $T$ at the center, and assume that $g(C) \subseteq T$ for each $g \in G$. Then the ring $C^*$ that the rings $g(C)$ generate is a $G$-stable affine model of $\nu'$ with local ring $T$ at the center.

Status: proved here, given Lemma 14.13.5 and [Eis95, Corollary 13.13].

Lean: not in Lean.

*Proof.* 1. Assume $T = B'_{\mathfrak{n}'}$ with $B \supseteq A$. The ring $B'$ is the integral closure of $B$ in the Galois extension $F'$, so $g(B') = B'$ for each $g \in G$. It is an affine model of $\nu'$ with $A' \subseteq B'$. Take $C = B'$.

Conversely, let $C \supseteq A'$ be a $G$-stable affine model of $\nu'$ with local ring $T = C_{\mathfrak{c}}$ at the center. Let $c_1, \dots, c_m$ generate $C$ as a $k$-algebra, and put $P_i(X) = \prod_{g \in G} (X - g(c_i))$. The coefficients of $P_i$ are fixed by $G$, and they lie in $C$, because $C$ is $G$-stable. So they lie in $C \cap F \subseteq \mathcal{O}_\nu$. Let $B_0$ be the $k$-algebra that $A$ and these coefficients generate, and let $B$ be its integral closure in $F$. Then $B$ is finite over $B_0$ [Eis95, Corollary 13.13], so it is a normal affine model of $\nu$ with $A \subseteq B$. Each $c_i$ is a root of the monic $P_i \in B_0[X]$, so $c_i \in B'$, and $C \subseteq B'$. Each element of $B'$ is integral over $B_0 \subseteq C$, so it is integral over $T$. The ring $T$ is normal with fraction field $F'$, so $B' \subseteq T$. This gives $C \subseteq B' \subseteq C_{\mathfrak{c}}$, and Lemma 14.13.5, part 2, gives $B'_{\mathfrak{n}'} = T$.

2. The ring $C^*$ is a finitely generated $k$-algebra, $g(C^*) = C^*$ for each $g \in G$, and $C \subseteq C^* \subseteq T \subseteq \mathcal{O}_{\nu'}$. So $C^*$ is a $G$-stable affine model of $\nu'$. Lemma 14.13.5, part 2, gives that its local ring at the center is $T$. $\square$

**Corollary 14.21.9 (HD as equivariant local uniformization).** Let $F'/F$ be Galois with group $G$.

1. $\nu$ has local uniformization on $F$ if and only if, for each finite $Z' \subseteq \mathcal{O}_{\nu'}$, there is a $G$-stable affine model $C$ of $\nu'$ whose local ring at the center of $\nu'$ is regular and contains $Z'$.
2. HD($F'/F$) holds if and only if EqLU($F'/F$) holds.
3. The valuations $\nu' \circ g$ for $g \in G$ are pairwise distinct. Let $C$ be a $G$-stable affine model of $\nu'$ with center $\mathfrak{c}$. Then $C \subseteq \mathcal{O}_{\nu' \circ g}$, the center of $\nu' \circ g$ on $C$ is $g^{-1}(\mathfrak{c})$, and the local ring there is $g^{-1}(C_{\mathfrak{c}})$. So the model $C$ in part 1 is regular at the centers of all the conjugates of $\nu'$.

Status: proved here, given Lemma 14.21.1, Propositions 14.21.3 and 14.21.8, Corollary 14.21.7 and Lemma 14.15.2.

Lean: not in Lean.

*Proof.* 1. Assume local uniformization on $F$, and let $Z' \subseteq \mathcal{O}_{\nu'}$ be finite. By Lemma 14.15.2, part 1, there is an affine model $A$ of $\nu$ that contains the coefficients of $Q$ and is adapted to $Z' \cup \{\theta\}$. It is normal at its center. Its integral closure in $F$ is again adapted (Lemma 14.15.2, part 1), so we may take $A$ normal. By Lemma 14.15.2, part 2, $Z' \subseteq A'_{\mathfrak{p}'}$. By Corollary 14.21.7, part 3, there is a normal affine model $B \supseteq A$ of $\nu$ such that $B'_{\mathfrak{n}'}$ is regular. Put $C = B'$. It is $G$-stable. The ideal $\mathfrak{n}' \cap A'$ is $\mathfrak{p}'$, so $A'_{\mathfrak{p}'} \subseteq C_{\mathfrak{n}'}$, and $Z' \subseteq C_{\mathfrak{n}'}$.

Conversely, let $Z \subseteq \mathcal{O}_\nu$ be finite, and let $A \supseteq Z$ be a normal affine model of $\nu$ that contains the coefficients of $Q$, as in the proof of Corollary 14.21.7, part 3. Let $Z'$ be a finite set of generators of $A'$. Let $C$ be a $G$-stable affine model of $\nu'$ with regular local ring $T = C_{\mathfrak{c}} \supseteq Z'$. The ring $A'$ is $G$-stable, so the ring $C_1$ that $C$ and $A'$ generate is $G$-stable. It is an affine model of $\nu'$, and $C \subseteq C_1 \subseteq T$. By Lemma 14.13.5, part 2, its local ring at the center is $T$. The ring $T$ is regular, so it is normal. Proposition 14.21.8 gives a normal affine model $B \supseteq A$ of $\nu$ with $B'_{\mathfrak{n}'} = T$. By Corollary 14.21.7, part 2, $B$ is regular at its center. So $B$ is a uniformizing model for $Z$.

2. This follows from part 1 and the definitions.

3. Let $g \in G$ with $\nu' \circ g = \nu'$. View $g$ as an embedding of $F'$ into $\bar F$ over $F$. Then $\bar\nu \circ g = \nu'$, and Lemma 14.21.1, part 3, gives $g = 1$. So the valuations $\nu' \circ g$ are pairwise distinct. Now let $a \in C$. Then $g(a) \in C \subseteq \mathcal{O}_{\nu'}$, so $\nu'(g(a)) \ge 0$, and $C \subseteq \mathcal{O}_{\nu' \circ g}$. The center of $\nu' \circ g$ on $C$ is the set of the $a \in C$ with $g(a) \in \mathfrak{c}$, that is, $g^{-1}(\mathfrak{c})$. The map $g^{-1}$ is an automorphism of $C$, so the local ring at $g^{-1}(\mathfrak{c})$ is $g^{-1}(C_{\mathfrak{c}})$. $\square$

So for a Galois extension inside the henselization, HD asks for one $G$-stable model of $\nu'$ that is regular at the centers of the $|G|$ distinct valuations $\nu' \circ g$. Local uniformization on $F'$ treats one valuation at a time.

**Lemma 14.21.10 (a descended model agrees with its conjugates).** Let $F'/F$ be Galois with group $G$, let $T$ be a local model of $\nu'$ that descends over some $A$, and let $g \in G$. Let $V$ be a valuation ring of $F'$, and let $P$ and $P_2$ be primes of $T$ and of $g(T)$ such that $V$ dominates $T_P$ and $g(T)_{P_2}$. Then $T_P = g(T)_{P_2}$.

Status: proved here.

Lean: not in Lean.

*Proof.* Write $T = B'_{\mathfrak{n}'}$. The ring $B'$ is $G$-stable, so $g(T) = B'_{g(\mathfrak{n}')}$. So $T_P$ and $g(T)_{P_2}$ are localizations of $B'$ at the primes $P \cap B'$ and $P_2 \cap B'$. The ring $V$ dominates both local rings, so $P \cap B' = \mathfrak{m}_V \cap B' = P_2 \cap B'$. So $T_P = B'_{\mathfrak{m}_V \cap B'} = g(T)_{P_2}$. $\square$

### An example in dimension four

**Example 14.21.11 (a regular blow-up that does not descend).** Let $k$ be a field of any characteristic, and let $F = k(x, y, z, t)$ be the rational function field.

1. The extension. Put $Q = T^2 + T - x$. A root of $Q$ in $F$ would be algebraic over $k(x)$, so it would lie in $k(x)$, because $k(x)$ is algebraically closed in $F$. The valuation $v_\infty$ of $k(x)$ at infinity gives $v_\infty(a^2 + a) = 2 v_\infty(a)$ if $v_\infty(a) < 0$, and $v_\infty(a^2 + a) \ge 0$ otherwise. Neither value is $v_\infty(x) = -1$. So $Q$ is irreducible. Let $\theta$ be a root. The other root is $-1 - \theta$, and it differs from $\theta$, because $\theta \notin F$. So $F' = F(\theta)$ is Galois over $F$ with group $G = \{1, \sigma\}$, where $\sigma(\theta) = -1 - \theta$. We have $x = \theta^2 + \theta$, so $F' = k(\theta, y, z, t)$. Put $A = k[x, y, z, t]$. Then $A' = k[\theta, y, z, t]$, because this polynomial ring is normal and integral over $A$. Put $\mathfrak{p}' = (\theta, y, z, t)$ and $\mathfrak{q} = \sigma(\mathfrak{p}') = (1 + \theta, y, z, t)$. Both lie over $\mathfrak{p} = (x, y, z, t)$, because $x = \theta(1 + \theta)$.
2. The model. Put $u = y - \theta x$ and $v = y + (1 + \theta) x$. Then $\sigma(u) = v$, $\sigma(v) = u$ and $v - u = x(1 + 2\theta)$. The ideal $P = (u, z) A'$ is prime, because $A'/P \cong k[\theta, t]$, and $P \subseteq \mathfrak{p}' \cap \mathfrak{q}$. Put $w = z/u$ and $R_1 = A'[w]$. Then $z = uw$ and $u = y - \theta^2 - \theta^3$, so $R_1 = k[\theta, y, t, w]$, a polynomial ring in four variables. Let $N = (\theta, y, t, w)$ and $S = (R_1)_N$. Modulo $N^2$ we have $u \equiv y$ and $v \equiv y + \theta$. So $(u, v, w, t)$ is a regular system of parameters of $S$. By the formal inverse function theorem, the completion of $R_1$ at $N$ is $k[[\theta, y, t, w]] = k[[u, v, w, t]]$.
3. The valuation. Fix positive real numbers $\alpha, \beta, \gamma, \delta$ that are linearly independent over $\mathbb{Q}$. Distinct monomials in $u, v, w, t$ then have distinct weights. So each nonzero power series has exactly one monomial of least weight in its support, and the weight of this monomial is a valuation of $k[[u, v, w, t]]$. Let $\nu'$ be its restriction to $F'$, and put $\nu = \nu'|_F$. Then $\nu'(u) = \alpha$, $\nu'(v) = \beta$, $\nu'(w) = \gamma$, $\nu'(t) = \delta$, $\nu'(z) = \alpha + \gamma$, and $\theta$, $y$ have positive values. So $A' \subseteq R_1 \subseteq \mathcal{O}_{\nu'}$, the center of $\nu'$ on $A'$ is $\mathfrak{p}'$, the center on $R_1$ is $N$, and $S$ is a regular local model of $\nu'$. Next, $\nu'(\sigma(\theta)) = \nu'(-1 - \theta) = 0$, so $\nu' \circ \sigma \ne \nu'$. By [EP, Theorem 3.2.15], $\nu'$ and $\nu' \circ \sigma$ are the extensions of $\nu$ to $F'$. The reduction of $Q$ is $T(T + 1)$, with the simple root $0$. So $Q$ has a root $\theta_h$ in $h(F)$ with positive value. The embedding $F' \to h(F)$ over $F$ with $\theta \mapsto \theta_h$ gives an extension of $\nu$ to $F'$ in which $\theta$ has a positive value, and this extension is $\nu'$. So we may view $F'$ as a subfield of $h(F)$ with $\nu' = w|_{F'}$. The element $\theta$ has the properties of Lemma 14.21.1 (Exercise 2). The valuation $\nu'$ has the value group $\mathbb{Z}\alpha + \mathbb{Z}\beta + \mathbb{Z}\gamma + \mathbb{Z}\delta$, of rational rank 4. It has the residue field $k$, because an element of value $0$ is a quotient of two series with the same monomial of least weight. The extension $h(F)/F$ is immediate, so $\nu$ has the same value group and residue field. So $\nu$ is an Abhyankar valuation with a residue field separable over $k$, and it has local uniformization on $F$ by [KK05, Theorem 1.1], as in Proposition 14.4.1. So HD($F'/F$) holds for this $\nu$.
4. $S$ does not descend over any $A$. Let $V = S_{uS} = (R_1)_{uR_1}$. It is the valuation ring of the order of vanishing along the divisor $E = \{u = 0\}$ of $S$, because $u$ is a regular parameter. In $R_1/uR_1 \cong k[\theta, t, w]$ the images of $v = u + x(1 + 2\theta)$ and of $w$ are not zero, because $x = \theta^2 + \theta$. So $\operatorname{ord}_V(v) = \operatorname{ord}_V(w) = 0$. Now put $s = \sigma(w) = z/v$ and $R_2 = \sigma(R_1) = A'[s] = k[\theta, y, t, s]$. Then $\operatorname{ord}_V(s) = \operatorname{ord}_V(u) + \operatorname{ord}_V(w) - \operatorname{ord}_V(v) = 1$. So $R_2 \subseteq V$. Put $P_2 = (u, s) R_2$. It is prime, with $R_2/P_2 \cong k[\theta, t]$. It lies in $\mathfrak{m}_V \cap R_2$. The images of $\theta$ and $t$ in the residue field $k(\theta, t, w)$ of $V$ are algebraically independent, so $\mathfrak{m}_V \cap R_2 = P_2$. The prime $P_2$ lies in $\sigma(N) = (1 + \theta, y, t, s)$, because $u = y - \theta^2(1 + \theta)$. So $V$ dominates the local ring $S_{uS} = V$ of dimension 1 and the local ring $\sigma(S)_{P_2} = (R_2)_{P_2}$ of dimension 2. These local rings differ. By Lemma 14.21.10, $S$ does not descend over any $A$. In particular $S \ne \mathcal{O}(A', IA', \nu')$ for each nonzero ideal $I$ of $A$ (Corollary 14.21.7). The ring $S$ is $\mathcal{O}(A', I', \nu')$ for $I' = (u, z)$, because $u$ is $\nu'$-minimal in $I'$ and $A'[I'/u] = R_1$. So $I'$ has neither (Iso) nor (Ext), by Proposition 14.21.5, part 4. Theorem 14.16.3, part 3, shows in another way that no ideal with (Iso) gives $S$. Indeed, $\pi = uS$ has $\pi \cap A' = P \subseteq \mathfrak{q}$, as for $P_2$, and $w = z/u \in S$ does not lie in $A'_P$, because $u, z$ is a regular system of parameters of $A'_P$.
5. The symmetric hull. A $\sigma$-stable ring that contains $R_1$ contains $R_2$, so it contains $B_1 = A'[w, s] = R_1[s]$. The ring $B_1$ is $\sigma$-stable. We have $\nu'(s) = \alpha + \gamma - \beta$, and this is not $0$.
   - If $\beta > \alpha + \gamma$, then $s \notin \mathcal{O}_{\nu'}$. So no $G$-stable affine model of $\nu'$ contains $R_1$.
   - If $\beta < \alpha + \gamma$, then $B_1 \subseteq \mathcal{O}_{\nu'}$, and $B_1$ is singular at the center of $\nu'$. Indeed, $v$ and $uw$ form a regular sequence in $R_1$, because $R_1/vR_1 \cong k[\theta, t, w]$ and the image of $uw = (v - x(1 + 2\theta))w$ there is not zero. So $B_1 \cong R_1[X]/(vX - uw)$ with $X \mapsto s$. (If $a, b$ is a regular sequence in a domain $R$, then $a$ is a nonzerodivisor modulo $aX - b$ in $R[X]$: from $ag = (aX - b)h$ we get $bh \in aR[X]$, so $h = ah_1$ and $g = (aX - b)h_1$. So $R[X]/(aX - b)$ embeds in $R[X, 1/a]/(aX - b) = R[1/a]$.) The center of $\nu'$ on $B_1$ is $M = (\theta, y, t, w, s)$. The local ring of $R_1[X]$ at $(\theta, y, t, w, X)$ is regular of dimension 5 with parameters $u, v, w, t, X$, and $vX - uw$ lies in the square of its maximal ideal. So $(B_1)_M$ has dimension 4 and embedding dimension 5, and it is not regular.
6. The naive forms that fail. The example refutes each of the statements below, for a quadratic extension inside $h(F)$ and an Abhyankar valuation of a function field of dimension 4. After each statement we say why it fails.
   - Each regular local model $T \supseteq A'$ of $\nu'$ descends over $A$. The model $S$ is regular and does not descend (part 4).
   - The blow-up of a regular center of $A'$ through $\mathfrak{p}'$ descends when it is regular at the center of $\nu'$. The center $P$ is regular, $P \subseteq \mathfrak{p}' \cap \mathfrak{q}$, and its blow-up $S$ is regular and does not descend (parts 2 and 4).
   - The smallest $G$-stable ring that contains a uniformizing chart is a uniformizing model. It either leaves $\mathcal{O}_{\nu'}$ or is singular at the center (part 5).

Status: elementary, given Lemma 14.21.10, Corollary 14.21.7, Theorem 14.16.3, [EP, Theorem 3.2.15] and [KK05, Theorem 1.1].

Lean: not in Lean.

### What is left

**Remark 14.21.12 (the obstruction).** Let $F'/F$ be Galois with group $G$. By Corollary 14.21.9, the open part of HD($F'/F$) is EqLU($F'/F$). Local uniformization on $F'$ gives, for a finite $Z' \subseteq \mathcal{O}_{\nu'}$, a regular local model $T \supseteq Z'$ of $\nu'$. By Proposition 14.21.8, $T$ descends exactly when $T$ is the local ring of a $G$-stable affine model. By Lemma 14.21.10, this needs, for each $g \in G$, that $T$ and $g(T)$ agree at each valuation ring that dominates a localization of each. In its simplest form the obstruction is a prime divisor $E$ of a model upstairs whose center on a conjugate model is not a divisor. In Example 14.21.11, $E = \{u = 0\}$ is the exceptional divisor of the blow-up of the regular center $P$, which passes through $\mathfrak{p}'$ and through the conjugate center $\mathfrak{q} = \sigma(\mathfrak{p}')$. The center of $\operatorname{ord}_E$ on $\sigma(S)$ has codimension 2. Isolation (Iso) avoids this obstruction: if $I' \not\subseteq \mathfrak{q}$, then the blow-up of $I'$ is an isomorphism over a neighbourhood of $\mathfrak{q}$. The sharpest open statement that this section isolates is EqLU($F'/F$): from regular models of $\nu'$, build one $G$-stable model with a regular local ring at the center of $\nu'$. In Example 14.21.11 with $\beta < \alpha + \gamma$, the singularity $vX = uw$ of the symmetric hull $B_1$ is toric. If we adjoin to $B_1$ the $G$-invariant element $z/(uv)$ or $uv/z$ that lies in $\mathcal{O}_{\nu'}$, we get a $G$-stable model that is regular at the center (Exercises 3 and 4). We know no argument that does this in general. When $F'/F$ is not Galois, its Galois closure need not lie in $h(F)$, and Corollary 14.21.7 is the form of HD that we have.

Status: a remark.

Lean: not in Lean.

**Remark 14.21.13 (kernels K3 and G).** For the test valuations of kernel K3, $k = \bar{\mathbb{F}}_p$, and $F_n/F$ is a Kummer extension inside $h(F)$. It is Galois (Remark 14.15.11), with a cyclic group $G_n$ of order a power of $\ell$, and $\ell \ne p$. By Corollary 14.21.9, HD($F_n/F$) is EqLU($F_n/F$). So the test valuations need statement 1 of Remark 14.14.16, which gives local uniformization on $F_n$ for large $n$ (Remark 14.15.11), and EqLU($F_n/F$) for one such $n$. The order of $G_n$ is prime to $p$. For kernel G, Corollary 14.20.8 makes the split descent HD($F_s/F$) when $k_\nu$ is finite over $k$. If $k_s/k$ is Galois, then $F_s = F[k_s]$ is Galois over $F$, and Corollary 14.21.9 makes the split descent the equivariant statement EqLU($F_s/F$) for a group that acts through the constants. If $k_s/k$ is not Galois, Corollary 14.21.7 applies. Kernel G also needs the rational descent and the inseparable half (Section 14.20). Nothing in this section proves one of these statements.

Status: a remark.

Lean: not in Lean.

**Remark 14.21.14 (the literature).** We read these statements, and none of them gives HD($F'/F$) or EqLU($F'/F$) in dimension 4 in positive characteristic.

1. Temkin [Tem13, Section 1.4] defines descent local uniformization: for a valued subfield $L$ of $K$ with $[K : L]$ finite and an affine model $Y$ of $L^\circ$, find an affine refinement $Y' \to Y$ such that $K$ is centered on a regular point of the normalization of $Y'$ in $K$. He notes that for $K/L$ Galois with group $G$ this is equivalent to a $G$-equivariant local uniformization of $K$ that refines the normalization of $Y$. Proposition 14.21.8 and Corollary 14.21.9 prove this equivalence for $K = F' \subseteq h(F)$ and $L = F$, and they add that the conjugates of $\nu'$ are distinct. In the same section Temkin cites a toric example of Abhyankar against classical simultaneous local uniformization. Inside the henselization this obstruction does not occur: by Proposition 14.21.3, part 2, a uniformizing model $B$ of $F$ that is normal and contains the coefficients of $Q$ has a regular $B'_{\mathfrak{n}'}$. So the simultaneous form adds nothing to HD here. [Tem13, Remark 4.1.3] says that the induction for [Tem13, Theorem 1.3.2] forced a descent version. [Tem13, Theorem 4.1.1] proves a simultaneous inseparable log form for valuations of height one. It allows finite purely inseparable extensions, so it gives a descent only up to such extensions. [Tem13, Remark 1.5.2] says that the stronger forms are lost in the induction on the height in [Tem13, Section 4.2]. [Tem13, Theorem 5.5.2] is simultaneous log uniformization for Abhyankar valuations, and part (ii) gives it without an inseparable extension when the residue fields are separable over $k$. In part (i) one point $x_1$ can be made smooth, and the text after the theorem says that one cannot expect all the points to be smooth, by a counterexample of Abhyankar. For the Abhyankar valuation of Example 14.21.11 this gives the descent, in agreement with part 3 of the example.
2. Knaf and Kuhlmann [KK09, Lemma 3.7, part 3] show that $\mathcal{O}_P$ is local-étale over $\mathcal{O}_L$ if and only if $(F, P)$ lies in the absolute inertia field of $(L, P)$. Proposition 14.21.3 is a form of this for affine models, at the center of $\nu'$. [KK09, Theorem 1.2] gives local uniformization after a finite separable extension, which can be chosen Galois. By [KK09, Corollary 1.3], in characteristic 0 the extension can be chosen inside the henselization. These results go up from $F$, and they do not come back down.
3. In Gabber's theorem [ILO14, Exposé VII, Theorem 1.1] (weak local uniformization for the topology of alterations), the proof reduces to the henselian local case [ILO14, Exposé VII, 2.1, through Exposé II, Proposition 4.3.3] and then to the complete case [ILO14, Exposé VII, 2.2, through Exposé III, 6.2]. The proof of [ILO14, Exposé II, Proposition 4.3.3] spreads a solution from the henselization $X_{(x)}$ to a completely decomposed étale neighbourhood of $x$, and it ends with the quasi-compactness of $X$ for the completely decomposed étale topology, which is coarser than the topology of alterations. It never comes back from an étale neighbourhood to a Zariski neighbourhood. By Proposition 14.21.3, $\operatorname{Spec} A'[1/\Delta] \to \operatorname{Spec} A$ is such an étale neighbourhood of $\mathfrak{p}$, with the same residue field at $\mathfrak{p}'$. HD asks for the missing step back down, at one valuation. Gabber's modification theorem [ILO14, Exposé VIII, Theorem 1.1] gives a $G$-equivariant log regular modification for a tame and generically free action of a finite group on a log regular scheme. Its input is already log regular and $G$-stable. Local uniformization on $F'$ gives no $G$-stable model, so the theorem has no input in our problem in general. The introduction of Exposé VIII says that a key ingredient is resolution in characteristic 0 that is functorial for regular morphisms, used there for log regular schemes.
4. Temkin [Tem17, abstract] desingularizes each scheme $X$ of finite type over a quasi-excellent threefold by a $\operatorname{char}(X)$-alteration, and he splits an alteration, after enlarging it, into a tame Galois alteration and a $\operatorname{char}(X)$-alteration. An alteration changes the function field. So these results give models of finite extensions of $F$, and not of $F$.

Status: a remark. It reports what we read. We checked the numbers against the arXiv versions: 0804.1554 for [Tem13], math/0702856 for [KK09], 1207.3648 for [ILO14] and 1508.06255 for [Tem17].

Lean: not in Lean.

### Exercises

1. Let $F'/F$ be Galois. Show with Lemma 14.21.1, part 3, that the decomposition group of $\nu'$ in $\operatorname{Gal}(F'/F)$ is trivial. Deduce with [EP, Theorem 3.2.15] that $\nu$ has exactly $[F' : F]$ extensions to $F'$.
2. In Example 14.21.11, show that $\theta$ has the properties of Lemma 14.21.1, with $Q = T^2 + T - x$, $\Delta = 1 + 2\theta$, $Q(0) = -x$ and $Q'(0) = 1$.
3. In Example 14.21.11 assume $\beta < \gamma$. Put $r = z/(uv)$, and show that $uv = y^2 + xy - x^3 \in A$ and $\sigma(r) = r$. Show that $A'[r] = B_1[r] = k[\theta, y, t, r]$, that this ring is regular at the center of $\nu'$, that it contains $R_1$, and that it is the integral closure in $F'$ of $B = A[r] = k[x, y, t, r]$. The ideal $I = (uv, z)$ of $A$ has $IA' \subseteq \mathfrak{p}' \cap \mathfrak{q}$, so (Iso) fails for $IA'$, and (Ext) holds. Explain how Proposition 14.21.5 applies.
4. In Example 14.21.11 assume $\gamma < \beta < \alpha + \gamma$. Put $\rho = uv/z$. Show that $\sigma(\rho) = \rho$, $v = w\rho$, $u = s\rho$ and $\nu'(\rho) = \beta - \gamma > 0$. Show that $C = A'[w, s, \rho]$ is a $G$-stable affine model of $\nu'$ whose local ring at the center is regular with parameters $(w, s, \rho, t)$. Hint: $C$ is a quotient of $k[\theta, y, t, W, S, R]$ by an ideal that contains $v - WR$ and $u - SR$, and the linear parts of these two elements are independent. Conclude with Proposition 14.21.8 that the local ring descends.

### What this section does not prove

- It does not prove HD($F'/F$) or EqLU($F'/F$) for any extension beyond the cases where local uniformization on $F$ is already known. It does not prove Iso($F'/F$), and it does not prove that HD($F'/F$) implies Iso($F'/F$).
- It does not prove that a regular local model of $\nu'$ gives a $G$-stable model with a regular local ring at the center of $\nu'$.
- It does not prove statement 1 or statement 2 of Remark 14.14.16, DM($F_n$), $\mathrm{D}^{\mathrm{spl}}_4(p)$, $\mathrm{D}^{\mathrm{rat}}_4(p)$ or $\mathrm{D}^{\mathrm{Gal}}_4(p)$.
- It does not use the alteration theorems of [ILO14] and [Tem17] beyond the comparison in Remark 14.21.14. They give models of finite extensions of $F$.
- It does not prove kernel K3, kernel G, kernel P or Target T0.
- Nothing in this section is in Lean.

### Status

- Lemma 14.21.1: proved here, given fact (a) of Section 3.45, Corollary 14.15.4 and [EP, Theorem 3.1.3].
- Lemma 14.21.2: proved here, given Lemma 14.21.1 and [Mat, Theorem 23.7 (i) and (ii)].
- Proposition 14.21.3: proved here, given Lemmas 14.21.1, 14.21.2, 14.13.5 and 14.15.2 and fact (d) of Section 3.45.
- Lemma 14.21.4: proved here, given Lemma 14.13.5.
- Proposition 14.21.5: proved here, given Lemmas 14.13.5, 14.21.2 and 14.21.4, Proposition 14.21.3, Theorem 14.15.6 and [Eis95, Corollary 13.13].
- Definition 14.21.6: definitions. EqLU($F'/F$) is open in general.
- Corollary 14.21.7: proved here, given Lemma 14.13.5, Propositions 14.21.3 and 14.21.5 and [Eis95, Corollary 13.13].
- Proposition 14.21.8: proved here, given Lemma 14.13.5 and [Eis95, Corollary 13.13].
- Corollary 14.21.9: proved here, given Lemma 14.21.1, Propositions 14.21.3 and 14.21.8, Corollary 14.21.7 and Lemma 14.15.2.
- Lemma 14.21.10: proved here.
- Example 14.21.11: elementary, given Lemma 14.21.10, Corollary 14.21.7, Theorem 14.16.3, [EP, Theorem 3.2.15] and [KK05, Theorem 1.1].
- Remarks 14.21.12, 14.21.13 and 14.21.14: remarks.
- An outside expert has not read this section. Nothing is in Lean.

### Notes and references

Lemma 14.21.1 is the classical choice of a generator that is a local parameter at one extension and a unit at the others. Proposition 14.21.3, part 1, is the classical bound of the integral closure by the different of a generator. We do not cite a source for these forms, and the proofs are complete.

- [Mat] H. Matsumura, Commutative Ring Theory (1986). Used: Theorem 23.7 (i) and (ii), flat local maps and regularity, in Lemma 14.21.2.
- [Eis95] D. Eisenbud, Commutative Algebra with a View Toward Algebraic Geometry, Springer, 1995. Used: Corollary 13.13, the finiteness of integral closure, in Proposition 14.21.5, Corollary 14.21.7 and Proposition 14.21.8.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: Theorem 3.1.3 (integral closure), in the setting and Lemma 14.21.1; Theorem 3.2.15 (conjugacy of extensions), in Example 14.21.11. We did not check the numbers against the book. Section 12.18 uses the same numbers.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. ENS (4) 38 (2005), 833-846, arXiv math/0304159. Used: Theorem 1.1, in Example 14.21.11.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), 428-453, arXiv math/0702856. Used: Theorem 1.2, Corollary 1.3 and Lemma 3.7, part 3, in Remark 14.21.14, for comparison only.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), 65-119, arXiv 0804.1554. Used: Section 1.4, Remarks 1.5.2 and 4.1.3, Theorems 1.3.2, 4.1.1 and 5.5.2 and Section 4.2, in Remark 14.21.14, for comparison only.
- [Tem17] M. Temkin, Tame distillation and desingularization by p-alterations, Ann. of Math. 186 (2017), arXiv 1508.06255. Used: the abstract, in Remark 14.21.14, for comparison only.
- [ILO14] L. Illusie, Y. Laszlo and F. Orgogozo (eds.), Travaux de Gabber sur l'uniformisation locale et la cohomologie étale des schémas quasi-excellents, Astérisque 363-364 (2014), arXiv 1207.3648. Used: Exposé II, Proposition 4.3.3; Exposé III, 6.2; Exposé VII, Theorem 1.1, 2.1 and 2.2; Exposé VIII, Theorem 1.1 and its introduction; in Remark 14.21.14, for comparison only.
