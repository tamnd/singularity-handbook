---
title: The case of p-degree at most m
nodes: []
sources: [Kuh-book, Lan02, Mat, Har, Kap42]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The case of p-degree at most m

This section proves part 1 of Theorem 7.1.3. Let $(F, \nu)$ be in the Setting, and assume that $[\hat F : \hat F^p] = p^d$ with $d \le m$. Then HR($F$) holds (Theorem 7.3.12). No open hypothesis enters the proof.

The proof has three parts. In the first part we find $x \in F^m$ with values that are linearly independent over $\mathbb{Q}$, such that $F$ lies in $C_x$, the closure of the algebraic closure of $k(x)$. In the second part a compact group acts on $C_x$, and a counting argument with stabilizers gives one more element $t'$ such that $k(x, t')$ is dense in $F$. In the third part the Krasner step puts $F$ into the henselization of $k(x, t')$. A last part proves the theorem when the henselization is taken inside an algebraic closure $\bar F$ of $F$ in place of the complete field $\Omega$ (Theorem 7.3.22). On the way it proves the last claim of the quoted fact (F6) (Proposition 7.3.18).

The statements restate Lemmas 6.6.1, 6.6.2, 6.6.4, 6.6.6, 6.8.1 and 6.8.2, Theorems 6.6.3, 6.6.7 and 6.8.3, Proposition 6.6.5 and Corollary 6.6.8. Each statement names the statement of Chapter 6 that it restates. The proofs here are complete. They are written again for a student, with more steps than in Chapter 6, and the examples are new. The converse, that $F \subseteq C_z$ for some $z \in F^m$ forces $d \le m$, is Corollary 7.2.13. We use it only in Corollary 7.3.15.

### Why the case d at most m is the easy case

Start with the simplest picture. Let $m = 1$, and let $F$ be a subfield of $k((x))$ that contains $x$, as in Example 7.2.5. Each element of $F$ is a limit of rational functions in $x$. We need one more generator $t'$ only because $F$ has the transcendence degree $2$. If we find $t' \in F$ such that $F$ is finite and separable over $k(x, t')$ and $k(x, t')$ is dense in $F$, then Krasner's lemma (Lemma 3.45.11) puts $F$ into the henselization of $k(x, t')$, and HR($F$) holds. So the question is only how to choose $t'$.

Section 6.3 met a larger class of fields with the same feature, the fields of dense type (Definition 6.3.1). For such a field there are $x$ and a set $S$ of indices such that $\hat F$ is finite and separable over the closure $P_{x,S}$ of the field that $k$, the $x_j$ and all roots $x_i^{1/p^n}$ with $i \in S$ generate. Each of these generators is algebraic over $k(x)$. So $P_{x,S}$ lies in $C_x$, and since $C_x$ is algebraically closed and complete, $\hat F$ lies in $C_x$ too. This property, $F \subseteq C_x$, is what makes the proof work. This section isolates it.

Two questions arise. When does a good $x$ with $F \subseteq C_x$ exist? And how do we find $t'$ when it does? The answers are these. A good $x$ exists exactly when $d \le m$ (Corollary 7.3.15). The element $t'$ can be $a + \lambda t$ for all but finitely many $\lambda \in k$, where $(x, t)$ is a $p$-basis of $F$ and $a$ is a primitive element of $F$ over $k(x, t)$ (Theorem 7.3.4). The second answer is a primitive element theorem in which the finite Galois group of the classical proof is replaced by a compact group that acts on the complete field $C_x$.

### Setting and notation

We use the Setting of Definition 7.1.1 and the notation of Section 7.2: the field $\Omega$, the algebraic closure $\tilde L$ of a subfield $L$ inside $\Omega$, closures inside $\Omega$, the fields $C_z$, the henselization $h_H(E)$ inside a henselian field $H$, and the facts (F1) to (F6). In proofs with differentials we write $\mathrm{d}$ for the differential, and we keep the letter $d$ for the integer with $[\hat F : \hat F^p] = p^d$. For a subset $A$ of a valued field and an element $u$ we say that $u$ is *approximated by* $A$ if $\operatorname{dist}(u, A) = \infty$, that is, if $u$ lies in the closure of $A$. We keep the word *limit* for the limit of a pseudo Cauchy sequence (pCs) in the sense of Definition 3.58.1.

In the first half of the section we fix $x = (x_1, \dots, x_m) \in F^m$ such that $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$. Put $K = k(x)$ and $\Gamma_0 = \mathbb{Z}\nu(x_1) + \dots + \mathbb{Z}\nu(x_m)$.

We collect the facts on $K$ that we need. Two monomials $x^\alpha$ and $x^\beta$ with $\alpha \ne \beta$ in $\mathbb{Z}^m$ have different values, because the values of the $x_i$ are linearly independent. So in a finite sum $\sum_\alpha c_\alpha x^\alpha$ with all $c_\alpha \in k^\times$, one term has a smaller value than all the others, and the sum is not $0$. Hence the $x_i$ are algebraically independent over $k$, and the value of a nonzero polynomial in $x$ is the value of its lowest term. It follows that $\Gamma_K = \Gamma_0$ and that the residue field of $K$ is $k$. The group $\Gamma_F$ has the rational rank $m$, so $\mathbb{Q}\Gamma_0 = \mathbb{Q}\Gamma_F$. By (F6), $C_x$ is algebraically closed, because it is the completion of the algebraically closed field $\tilde K$. Proposition 7.3.18 below proves this part of (F6). The proofs in this section do not use the value group or the residue field of $\Omega$.

The field $\tilde K$ is algebraically closed, so it is henselian. Put $K^h = h_{\tilde K}(K)$ and

$$G = \operatorname{Aut}(\tilde K | K^h).$$

We give $G$ a topology. Let $K^s$ be the set of the elements of $\tilde K$ that are separable over $K^h$. It is a Galois extension of $K^h$, and $\tilde K$ is purely inseparable over $K^s$: for each $y \in \tilde K$ some power $y^{p^e}$ lies in $K^s$. An automorphism $\sigma$ of $\tilde K$ is known once it is known on $K^s$, because $\sigma(y)$ is the only $p^e$-th root of $\sigma(y^{p^e})$ in $\tilde K$. In the same way each automorphism of $K^s$ over $K^h$ extends to $\tilde K$. So restriction is a bijection of $G$ onto the Galois group of $K^s | K^h$. We give $G$ the Krull topology of that group. Then $G$ is compact and Hausdorff [Lan02, Chapter VI, Section 14]. For a finite set $A \subseteq \tilde K$ let $\mathrm{Stab}_G(A)$ be the set of the $\sigma \in G$ that fix each element of $A$. It is an open subgroup, because $\mathrm{Stab}_G(y) = \mathrm{Stab}_G(y^{p^e})$, and these subgroups form a base of the neighbourhoods of $1$. All stabilizers in this section fix points one by one.

### The stabilizer lemma

The classical proof of the primitive element theorem goes like this. Let $L | K_0$ be a finite Galois extension with the group $G$, and let $t, a \in L$. An element $\sigma \in G$ fixes $a + \lambda t$ exactly when $(\sigma a - a) + \lambda(\sigma t - t) = 0$. If $\sigma$ does not fix both $t$ and $a$, this happens for at most one $\lambda$. There are finitely many $\sigma$, so for all but finitely many $\lambda$ the element $a + \lambda t$ has the same stabilizer as the pair $(t, a)$. The next lemma does the same for a compact group. Then $G$ may be infinite, and we need two new ideas. On the part of $G$ where $\sigma t$ stays away from $t$, compactness gives a finite cover. On the part where $\sigma t$ is close to $t$, the equation $f(t, a) = 0$ fixes the ratio of $\sigma a - a$ to $\sigma t - t$ up to a small error, and only one $\lambda$ can fit.

**Lemma 7.3.1 (the stabilizer lemma; Lemma 6.6.1).** Let $(L, \nu)$ be a valued field of rank one, and let $G$ be a compact group that acts on $L$ by field automorphisms, such that the action map $G \times L \to L$, $(\sigma, y) \mapsto \sigma y$, is continuous. Let $K_0 \subseteq L$ be a subfield that each element of $G$ fixes, and let $k \subseteq K_0$ be an infinite subfield on which $\nu$ is trivial. Let $t, a \in L$, and let $f \in K_0[T, Y]$ satisfy $f(t, a) = 0$ and $\frac{\partial f}{\partial Y}(t, a) \ne 0$. Put $H = \mathrm{Stab}_G(t) \cap \mathrm{Stab}_G(a)$. Then only finitely many $\lambda \in k$ have

$$\mathrm{Stab}_G(a + \lambda t) \ne H.$$

Status: a claim with a written proof. This is Lemma 6.6.1. The proof of Lemma 6.6.1 had one line by line check inside the project by a reader of the project who did not write it. The proof below has the same plan with more steps, and this text had no check by a second person. No outside expert has read it. We know no source for the lemma, and this does not show that it is new.

Lean: `Singularity.T3PrimitiveElement.finite_stabilizer_ne_of_continuousSMul` (tamnd/singularity-lean#754), as stated here, for a continuous action $G \times L \to L$. The form `finite_stabilizer_ne` asks only that the orbit maps of $t$ and $a$ are continuous (`OrbitContinuous`). Steps 2 and 3 of the proof are `exists_valuation_sub_le`, and `exists_stabilizer_eq` gives some $\lambda$ with $\mathrm{Stab}_G(a + \lambda t) = H$. No named hypothesis.

The idea. A bad $\lambda$ has a witness $\sigma \notin H$ that fixes $a + \lambda t$, and $\lambda$ is a function $\varphi(\sigma)$ of the witness. Split the witnesses by the value of $\sigma t - t$. The witnesses with a small value form a compact set, on which $\varphi$ is continuous, and a compact subset of $L$ meets $k$ in a finite set. For the witnesses with a large value, a Taylor expansion of $f$ shows that $\lambda$ is close to one fixed element $c_{10}/c_{01}$ of $L$, and two different elements of $k$ cannot both be close to it.

*Proof.* For $\sigma \in G$ put $\varepsilon_\sigma = \sigma t - t$ and $\eta_\sigma = \sigma a - a$. Each element of $H$ fixes $a + \lambda t$, so $H \subseteq \mathrm{Stab}_G(a + \lambda t)$ for each $\lambda$. We call $\lambda \in k$ *bad* if this inclusion is strict. A *witness* for $\lambda$ is an element $\sigma \in G \setminus H$ that fixes $a + \lambda t$. So $\lambda$ is bad exactly when it has a witness. We show that only finitely many $\lambda$ are bad.

Step 0: a witness fixes $\lambda$. An element $\sigma \in G$ fixes $a + \lambda t$ if and only if $\eta_\sigma + \lambda\varepsilon_\sigma = 0$. Let $\sigma$ be a witness for $\lambda$. If $\varepsilon_\sigma = 0$, then also $\eta_\sigma = 0$. Then $\sigma$ fixes $t$ and $a$, so $\sigma \in H$, which is false. So $\varepsilon_\sigma \ne 0$, and $\lambda = \varphi(\sigma)$, where we put

$$\varphi(\sigma) = -\eta_\sigma/\varepsilon_\sigma \quad \text{for each } \sigma \in G \text{ with } \varepsilon_\sigma \ne 0.$$

Step 1: witnesses that move $t$ far. For a real number $N$ put $G_N = \{\sigma \in G : \nu(\varepsilon_\sigma) \le N\}$. We show that $\varphi(G_N) \cap k$ is finite. The map $\sigma \mapsto \sigma t$ is continuous, because the action map is continuous. The ball $\{y \in L : \nu(y - t) > N\}$ is open in $L$, and its preimage is $G \setminus G_N$. So $G_N$ is closed in $G$. A closed subset of a compact space is compact, so $G_N$ is compact. On $G_N$ the element $\varepsilon_\sigma$ is not $0$. The maps $\sigma \mapsto \varepsilon_\sigma$ and $\sigma \mapsto \eta_\sigma$ are continuous, and $y \mapsto 1/y$ is continuous on $L^\times$. So $\varphi$ is continuous on $G_N$, and its image $\varphi(G_N)$ is compact. For $y \in L$ let $U(y) = \{z \in L : \nu(z - y) > 0\}$. The open sets $U(y)$ with $y \in \varphi(G_N)$ cover $\varphi(G_N)$, so finitely many of them, say $U(y_1), \dots, U(y_r)$, cover it. Each $U(y_j)$ contains at most one element of $k$. Indeed, if $c, c' \in k \cap U(y_j)$, then $\nu(c - c') \ge \min(\nu(c - y_j), \nu(y_j - c')) > 0$, and $\nu$ is trivial on $k$, so $c = c'$. Hence $\varphi(G_N) \cap k$ has at most $r$ elements.

Step 2: witnesses that move $t$ little. Expand $f$ at the point $(t, a)$: in the polynomial ring $L[E, Z]$ write

$$f(t + E, a + Z) = \sum_{i, j \ge 0}c_{ij}E^iZ^j, \qquad c_{ij} \in L.$$

The sum is finite. We have $c_{00} = f(t, a) = 0$, $c_{10} = \frac{\partial f}{\partial T}(t, a)$ and $c_{01} = \frac{\partial f}{\partial Y}(t, a) \ne 0$. Let $\beta$ be the least value $\nu(c_{ij})$ over the pairs with $i + j \ge 2$, and put $\beta = 0$ if all these $c_{ij}$ are $0$. Let $\sigma$ be a witness for a bad $\lambda$, and assume that $\nu(\varepsilon_\sigma) \ge 0$. Write $\varepsilon = \varepsilon_\sigma$. Then $\eta_\sigma = -\lambda\varepsilon$ by Step 0. The coefficients of $f$ lie in $K_0$, and $\sigma$ fixes them. So $f(\sigma t, \sigma a) = \sigma(f(t, a)) = 0$, that is,

$$0 = f(t + \varepsilon, a - \lambda\varepsilon) = \varepsilon\,(c_{10} - \lambda c_{01}) + \sum_{i + j \ge 2}c_{ij}(-\lambda)^j\varepsilon^{i + j}.$$

The element $\lambda$ has the value $0$ or $\infty$, and $\nu(\varepsilon) \ge 0$. So each term of the last sum is $0$ or has a value at least $\beta + 2\nu(\varepsilon)$. Hence $\nu(\varepsilon(c_{10} - \lambda c_{01})) \ge \beta + 2\nu(\varepsilon)$. We divide by $\varepsilon \ne 0$ and then by $c_{01} \ne 0$:

$$\nu\Bigl(\lambda - \frac{c_{10}}{c_{01}}\Bigr) \ge \nu(\varepsilon_\sigma) + \beta - \nu(c_{01}).$$

Step 3: the count. Put $N_0 = \max(0, \nu(c_{01}) - \beta)$. Let $\lambda$ be bad. There are two cases. In the first case $\lambda$ has a witness in $G_{N_0}$. Then $\lambda \in \varphi(G_{N_0}) \cap k$, which is a finite set by Step 1. In the second case each witness $\sigma$ of $\lambda$ has $\nu(\varepsilon_\sigma) > N_0 \ge 0$. Then Step 2 gives $\nu(\lambda - c_{10}/c_{01}) > N_0 + \beta - \nu(c_{01}) \ge 0$. At most one $\lambda$ is in the second case. Indeed, if $\lambda \ne \lambda'$ were both in it, then $\nu(\lambda - \lambda') \ge \min(\nu(\lambda - c_{10}/c_{01}), \nu(c_{10}/c_{01} - \lambda')) > 0$, but $\lambda - \lambda'$ is a nonzero element of $k$ and has the value $0$. So there are at most $|\varphi(G_{N_0}) \cap k| + 1$ bad values. $\square$

Three comments on the proof. First, the proof uses only that $\sigma \mapsto \sigma t$ and $\sigma \mapsto \sigma a$ are continuous. It uses no sequences, so $G$ need not be metrizable, and it does not need that $G$ keeps the valuation. Second, an $f$ as in the lemma exists if and only if $a$ is separable algebraic over $K_0(t)$ (Exercise 2). Third, the bad value of the second case of Step 3, if there is one, is the element of $k$ that is closest to $c_{10}/c_{01}$. When $c_{10} = 0$ it can only be $\lambda = 0$. The next example shows that this value really occurs.

**Example 7.3.2 (a finite group and the exceptional value).** Let $p$ be odd, let $K_0 = k((x))$ with $\nu(x) = 1$, and let $L = K_0(s)$ with $s^2 = x$. The group $G = \{1, \sigma\}$ with $\sigma s = -s$ is finite, so it is compact with the discrete topology. Fix $c \in k^\times$, and put $t = s$ and $a = cs + s^4 = cs + x^2$. Then the only bad $\lambda \in k$ is $\lambda = -c$. It falls into the second case of Step 3 of the proof of Lemma 7.3.1, and the bound $|\varphi(G_{N_0}) \cap k| + 1$ of the proof is reached.

Status: elementary. New in this text, with no check by a second person.

This statement is not in Lean.

*Proof.* The field $K_0$ is complete, so by (F1) the valuation has exactly one extension to $L$. The map $\nu \circ \sigma$ is also a valuation of $L$ that extends $\nu$ on $K_0$, so $\nu \circ \sigma = \nu$. Hence $\sigma$ is an isometry, and the action map $G \times L \to L$ is continuous. The element $\sigma$ moves $t$, so $H = \{1\}$. Put $f(T, Y) = Y - cT - T^4 \in K_0[T, Y]$. Then $f(t, a) = cs + s^4 - cs - s^4 = 0$ and $\frac{\partial f}{\partial Y} = 1$. So Lemma 7.3.1 applies.

For $\lambda \in k$ we get $\sigma(a + \lambda t) - (a + \lambda t) = -2(c + \lambda)s$. This is $0$ only for $\lambda = -c$. So $-c$ is the only bad value, with the witness $\sigma$, and $a - ct = x^2 \in K_0$.

Now we follow the proof. We have $\varepsilon_\sigma = -2s$, of value $\frac12$. The Taylor coefficients come from $f(t + E, a + Z) = (a + Z) - c(t + E) - (t + E)^4$. So $c_{01} = 1$, $c_{10} = -c - 4t^3$, and the coefficients with $i + j \ge 2$ are $c_{20} = -6t^2$, $c_{30} = -4t$ and $c_{40} = -1$. (When $p = 3$, $c_{20} = 0$.) So $\beta = 0$ and $N_0 = \max(0, 0 - 0) = 0$. The set $G_0 = \{\tau : \nu(\tau t - t) \le 0\}$ is empty, because $\nu(\sigma t - t) = \frac12$ and the identity gives $\infty$. So Step 1 gives no bad value, and the bad value $-c$ is the one of the second case of Step 3. The inequality of Step 2 reads $\nu(-c - c_{10}/c_{01}) = \nu(4s^3) = \frac32 \ge \frac12 + 0 - 0$. The bound of the proof is $|\varphi(G_0) \cap k| + 1 = 0 + 1 = 1$, and there is exactly one bad value. $\square$

### The group acts on the closure

The stabilizer lemma needs a compact group that acts continuously on a complete field. We now show that $G$ acts in this way on $C_x$. The point is that each element of $G$ keeps the valuation, so it is uniformly continuous and extends to the completion.

**Lemma 7.3.3 (the action on $C_x$; Lemma 6.6.2).** Use the notation of this section.

1. Each $\sigma \in G$ keeps the valuation: $\nu(\sigma y) = \nu(y)$ for each $y \in \tilde K$. Conversely, each automorphism of $\tilde K$ over $K$ that keeps the valuation lies in $G$.
2. Each $\sigma \in G$ has exactly one continuous extension $\hat\sigma \colon C_x \to C_x$. It is a field automorphism that keeps the valuation, and $\widehat{\sigma\tau} = \hat\sigma\hat\tau$. So $G$ acts on $C_x$.
3. The map $G \times C_x \to C_x$, $(\sigma, y) \mapsto \hat\sigma y$, is continuous.
4. Each $\hat\sigma$ fixes each point of the closure of $K^h$.

Status: standard facts on Galois groups and completions. This is Lemma 6.6.2. We give the proof. The proof of Lemma 6.6.2 had one line by line check inside the project by a reader of the project who did not write it. This text had no check by a second person.

Lean: part 1 is `Singularity.T3IsometryGroup.mem_isometryGroup_iff` (tamnd/singularity-lean#817): an automorphism keeps the valuation if and only if it fixes $K^h$. Part 2 is the action `Singularity.T3ClosureAction.instMulSemiringActionFieldClosure` (tamnd/singularity-lean#817), and its uniqueness is `Singularity.T3ActionClosure.eq_of_isApprox` (tamnd/singularity-lean#796). Part 3 is `T3ActionClosure.orbitContinuous_of_isApprox` (tamnd/singularity-lean#796) and `T3ClosureAction.orbitContinuous_fieldClosure` (tamnd/singularity-lean#817). Part 4 is `T3ActionClosure.smul_eq_of_isApprox` (tamnd/singularity-lean#796). No named hypothesis.

The idea. Part 1 is the uniqueness of the extension of a valuation from a henselian field, and the uniqueness of the henselization. Part 2 is the extension of a uniformly continuous map to a completion. For part 3, a point of $C_x$ is close to a point $y_0$ of $\tilde K$, and the open subgroup $\mathrm{Stab}_G(y_0)$ does not move $y_0$ at all.

*Proof.* (1) The field $K^h$ is henselian (Lemma 3.52.1, part 1), and $\tilde K$ is algebraic over it. So the valuation of $K^h$ has exactly one extension to $\tilde K$ (Section 3.45, fact (b)). Let $\sigma \in G$. The map $\nu \circ \sigma$ is a valuation of $\tilde K$, and it agrees with $\nu$ on $K^h$, because $\sigma$ fixes $K^h$. So $\nu \circ \sigma = \nu$.

For the converse, let $\sigma$ be an automorphism of $\tilde K$ over $K$ with $\nu \circ \sigma = \nu$. The field $K^h$, with the inclusion of $K$, is a henselization of $K$ (proof of Lemma 3.52.1). A henselization has this universal property: for each henselian valued field $(H, w)$ that contains $K$, with $w$ extending $\nu$ on $K$, there is exactly one embedding of $K^h$ into $H$ over $K$ that respects the valuations (Section 3.45, fact (a)). Take $H = \tilde K$. Both the inclusion of $K^h$ in $\tilde K$ and the restriction of $\sigma$ to $K^h$ are such embeddings, the second one because $\nu \circ \sigma = \nu$. So they are equal, $\sigma$ fixes $K^h$, and $\sigma \in G$.

(2) Let $\sigma \in G$. By part 1, $\nu(\sigma y - \sigma y') = \nu(y - y')$ for $y, y' \in \tilde K$. So $\sigma$ is uniformly continuous. The field $\tilde K$ is dense in $C_x$, and $C_x$ is complete. So $\sigma$ has exactly one continuous extension $\hat\sigma \colon C_x \to C_x$: for $y \in C_x$ choose $y_n \in \tilde K$ with $\nu(y - y_n) \to \infty$; then $(\sigma y_n)$ is a Cauchy sequence, and $\hat\sigma y$ is its limit, which does not depend on the choice. Sums, products and values are continuous, so $\hat\sigma$ is a ring homomorphism with $\nu(\hat\sigma y) = \nu(y)$. The maps $\hat\sigma \circ \widehat{\sigma^{-1}}$ and $\widehat{\sigma^{-1}} \circ \hat\sigma$ are continuous and are the identity on the dense set $\tilde K$, so they are the identity of $C_x$. So $\hat\sigma$ is bijective. In the same way $\widehat{\sigma\tau}$ and $\hat\sigma\hat\tau$ are continuous and agree on $\tilde K$, so they are equal.

(3) Let $\tau \in G$, $y \in C_x$ and a real number $N$. Choose $y_0 \in \tilde K$ with $\nu(y - y_0) > N$, and let $V = \mathrm{Stab}_G(y_0)$. It is an open subgroup, so $\tau V$ is an open neighbourhood of $\tau$. Let $\sigma \in \tau V$, say $\sigma = \tau v$ with $v y_0 = y_0$, and let $y' \in C_x$ with $\nu(y' - y) > N$. Write

$$\hat\sigma y' - \hat\tau y = \hat\sigma(y' - y_0) + (\sigma y_0 - \tau y_0) + \hat\tau(y_0 - y).$$

The middle term is $\tau(vy_0) - \tau y_0 = 0$. The first term has the value $\nu(y' - y_0) \ge \min(\nu(y' - y), \nu(y - y_0)) > N$, and the last term has the value $\nu(y_0 - y) > N$, because $\hat\sigma$ and $\hat\tau$ keep the valuation. So $\nu(\hat\sigma y' - \hat\tau y) > N$ for all $(\sigma, y')$ in the open set $\tau V \times \{y' : \nu(y' - y) > N\}$. This is the continuity at $(\tau, y)$.

(4) The map $\hat\sigma - \mathrm{id}$ is continuous, and it is $0$ on $K^h$. So it is $0$ on the closure of $K^h$. $\square$

### A primitive element by approximation

**Theorem 7.3.4 (a primitive element by approximation; Theorem 6.6.3).** Let $(F, \nu)$ be in the Setting, and let $x \in F^m$ satisfy three conditions: the values $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$; the family $x$ is $p$-independent in $F$; and $F \subseteq C_x$. Choose $t \in F$ such that $(x, t)$ is a $p$-basis of $F$, and choose $a \in F$ with $F = k(x, t, a)$. Then there is a finite set $\Lambda \subset k$ such that for each $\lambda \in k \setminus \Lambda$ the element $t' = a + \lambda t$ has these properties.

1. $(x, t')$ is a $p$-basis of $F$, and $F$ is a finite separable extension of $k(x, t')$.
2. $k(x, t')$ is dense in $F$.
3. $F$ embeds in $k(x, t')^h$ over $k(x, t')$, and the embedding respects the valuations.

So HR($F$) holds with $x$ and $t'$.

Status: a claim with a written proof. This is Theorem 6.6.3. The proof of Theorem 6.6.3 had one line by line check inside the project by a reader of the project who did not write it, and the repairs of that check, made in Chapter 6, are kept in the proof below. The proof below adds steps, and this text had no check by a second person. No outside expert has read it. We know no source for the theorem, and this does not show that it is new.

Lean: parts 1 to 3 are `Singularity.T3DenseGenerator.exists_finite_forall_mem_henselizationOver` (tamnd/singularity-lean#817), and parts 1 and 2 are `exists_finite_forall_isApprox`. Part 1 alone, for all $\lambda$ but at most one, is `Singularity.T3PrimitiveElement.exists_forall_ne_isPBasis` (tamnd/singularity-lean#754). Step 0 of the proof is `T3ActionClosure.finite_stabilizer_ne_of_isApprox` (tamnd/singularity-lean#796) and `T3ClosureAction.finite_stabilizer_ne_closure` (tamnd/singularity-lean#817), and Step C is `valuation_algEquiv_apply`. The fact (F2) that Step C uses is `valuation_eq_of_isConjRoot_of_isApprox` (tamnd/singularity-lean#824). That PR removed the named hypothesis `CompleteIsHenselian`, so the theorem has no named hypothesis.

The elements $t$ and $a$ exist. The family $x$ is $p$-independent, and $[F : F^p] = p^{m+1}$ by (F3). So (F3), part 3, extends $x$ to a $p$-basis $(x, t)$. By (F3), part 2, $F$ is finite and separable over $k(x, t)$, so the primitive element theorem gives $a$.

The idea. Part 1 is linear algebra over $F^p$: at most one $\lambda$ puts $a + \lambda t$ into $F^p(x)$. Part 2 is the heart of the proof. Let $D$ be the closure of $k(x, t')$. Then $\hat F$ is generated over $D$ by one separable element $a'$. If $a' \notin D$, an automorphism $\tau$ of the algebraic closure of $D$ moves $a'$ to another root $a''$ of its minimal polynomial. Since $D$ is complete, $\tau$ keeps the valuation, so $\tau$ comes from an element of $G$. This element fixes $t'$. For good $\lambda$ the stabilizer lemma then says that it fixes $t$ and $a$, so it fixes $F$ and $a'$. This contradicts $\tau a' = a''$. Part 3 is the Krasner step.

*Proof.* Step 0: the stabilizer lemma applies. Let $\mu$ be the minimal polynomial of $a$ over $k(x, t)$. It is separable, so $\mu'(a) \ne 0$. Its coefficients lie in $K(t)$. Let $q \in K[T]$, $q \ne 0$, be a common denominator, written as a polynomial in a variable $T$ in place of $t$. Then there is $f \in K[T, Y]$ with $f(t, Y) = q(t)\mu(Y)$. So $f(t, a) = 0$ and $\frac{\partial f}{\partial Y}(t, a) = q(t)\mu'(a) \ne 0$. The field $C_x$ is closed and contains $F$, so $\hat F \subseteq C_x$. By Lemma 7.3.3 the compact group $G$ acts on $C_x$ by field automorphisms, the action map is continuous, and each $\hat\sigma$ fixes $K$. So Lemma 7.3.1 applies with $L = C_x$, $K_0 = K$ and the infinite field $k$. It gives a finite set $\Lambda_1 \subset k$ such that

$$\mathrm{Stab}_G(a + \lambda t) = H = \mathrm{Stab}_G(t) \cap \mathrm{Stab}_G(a) \quad \text{for each } \lambda \in k \setminus \Lambda_1.$$

For $\sigma \in H$ the map $\hat\sigma$ fixes $K$, $t$ and $a$, so it fixes each element of $F = K(t, a)$.

(1) The family $x$ is $p$-independent, so $[F^p(x) : F^p] = p^m$ (Lemma 7.2.2, part 3). If $t$ were in $F^p(x)$, then $F = F^p(x, t) = F^p(x)$ would have the degree $p^m$ over $F^p$, not $p^{m+1}$. So $t \notin F^p(x)$. Assume that $a + \lambda t$ and $a + \lambda' t$ both lie in $F^p(x)$, with $\lambda \ne \lambda'$ in $k$. Their difference $(\lambda - \lambda')t$ lies in $F^p(x)$. The element $\lambda - \lambda'$ is a nonzero element of $k = k^p \subseteq F^p$, so $t \in F^p(x)$, which is false. So at most one $\lambda_0 \in k$ has $a + \lambda_0t \in F^p(x)$. Put $\Lambda = \Lambda_1 \cup \{\lambda_0\}$, or $\Lambda = \Lambda_1$ if there is no such $\lambda_0$.

Fix $\lambda \in k \setminus \Lambda$, and put $t' = a + \lambda t$. Then $t' \notin F^p(x)$. By Lemma 7.2.2, part 3, the family $(x, t')$ is $p$-independent in $F$, so $[F^p(x, t') : F^p] = p^{m+1} = [F : F^p]$. Hence $F = F^p(x, t')$. By (F3), part 2, $(x, t')$ is a $p$-basis of $F$, and $F$ is finite and separable over $k(x, t')$.

(2) We go in five steps.

Step A: $\hat F$ is generated over $D$ by one separable element. Let $D$ be the closure of $k(x, t')$. By part 1 and the primitive element theorem there is $a' \in F$, separable over $k(x, t')$, with $F = k(x, t')(a')$. The field $D(a')$ is finite over the complete field $D$, so by (F1) it is complete, and so it is closed in $\Omega$. It contains $F$, so it contains $\hat F$. Conversely, $D \subseteq \hat F$ and $a' \in \hat F$, so $D(a') \subseteq \hat F$. Hence $\hat F = D(a')$. The minimal polynomial of $a'$ over $D$ divides its minimal polynomial over $k(x, t')$, which has distinct roots. So $a'$ is separable over $D$.

Step B: an automorphism over $D$ that moves $a'$. Assume that $a' \notin D$. Then the minimal polynomial of $a'$ over $D$ has a degree at least $2$ and distinct roots, so it has a root $a'' \ne a'$ in $\Omega$. Let $\tilde D$ be the algebraic closure of $D$ in $\Omega$. The isomorphism $D(a') \to D(a'')$ over $D$ that maps $a'$ to $a''$ extends to an embedding $\tau \colon \tilde D \to \tilde D$ [Lan02, Chapter V, Theorem 2.8]. An embedding of an algebraic extension into itself over the base field is onto, so $\tau$ is an automorphism of $\tilde D$ over $D$.

Step C: $\tau$ keeps the valuation. The field $D$ is complete of rank one, so it is henselian by (F2). So $\nu$ has exactly one extension from $D$ to $\tilde D$ (Section 3.45, fact (b)). The map $\nu \circ \tau$ is such an extension. So $\nu \circ \tau = \nu$.

Step D: $\tau$ comes from $G$. Since $K \subseteq D$, each element of $\Omega$ that is algebraic over $K$ is algebraic over $D$, so $\tilde K \subseteq \tilde D$. The map $\tau$ fixes $K$, so it maps a root of a polynomial over $K$ to a root of the same polynomial. Hence $\tau(\tilde K) \subseteq \tilde K$, and the same holds for $\tau^{-1}$. So $\sigma = \tau|_{\tilde K}$ is an automorphism of $\tilde K$ over $K$, and it keeps the valuation by Step C. By Lemma 7.3.3, part 1, $\sigma \in G$.

Step E: $\hat\sigma = \tau$ on $\tilde D$. We have $D \subseteq \hat F \subseteq C_x$, and $C_x$ is algebraically closed, so $\tilde D \subseteq C_x$. Let $y \in \tilde D$. The field $\tilde K$ is dense in $C_x$, so there are $y_n \in \tilde K$ with $\nu(y - y_n) \to \infty$. For each $n$ we have $\tau y_n = \sigma y_n = \hat\sigma y_n$. Both $\tau$ and $\hat\sigma$ keep the valuation, so $\nu(\tau y - \tau y_n) = \nu(y - y_n)$ and $\nu(\hat\sigma y - \hat\sigma y_n) = \nu(y - y_n)$. So $\nu(\tau y - \hat\sigma y) \ge \nu(y - y_n)$ for each $n$, and $\tau y = \hat\sigma y$.

Now we reach the contradiction. The map $\tau$ fixes $D$, so $\hat\sigma t' = \tau t' = t'$, and $\sigma \in \mathrm{Stab}_G(t') = \mathrm{Stab}_G(a + \lambda t)$. Since $\lambda \notin \Lambda_1$, this stabilizer is $H$. So $\hat\sigma$ fixes each element of $F$, and in particular $\hat\sigma a' = a'$. But Step E gives $\hat\sigma a' = \tau a' = a'' \ne a'$. So the assumption $a' \notin D$ is false. Hence $\hat F = D$, that is, $k(x, t')$ is dense in $\hat F$. By Lemma 3.45.5, part 3, it is dense in $F$.

(3) By parts 1 and 2, $F$ is a finite separable extension of $k(x, t')$, and $k(x, t')$ is dense in $F$. Lemma 3.45.11 gives an embedding of $F$ into $k(x, t')^h$ over $k(x, t')$ that respects the valuations. The values of $x_1, \dots, x_m$ are linearly independent over $\mathbb{Q}$. So this is HR($F$) in the sense of Definition 7.1.1, part 4. $\square$

What each hypothesis does. The inclusion $F \subseteq C_x$ lets $G$ act on $F$ and on $\hat F$; without it the automorphism $\tau$ of Step D could not be compared with $F$. The $p$-independence of $x$ gives $t$ and part 1. The field $k$ is infinite, so $k \setminus \Lambda$ is not empty. The rational rank and the residue field are used only to read the result as HR($F$). The theorem does not use the integer $d$. Part 1 cannot be dropped: density alone does not give HR, as the next example shows.

**Example 7.3.5 (a perfect completion, a trivial action and the value $\lambda_0$).** Let $F = k(x, u)$ be the field of Example 7.2.6, with $m = 1$, $\Gamma_F = \mathbb{Z}[1/p]$ and $\hat F = P$, the closure of the perfect closure of $K = k(x)$. Then:

1. $x$ satisfies the three conditions of Theorem 7.3.4, and $(x, u)$ is a $p$-basis of $F$;
2. each $\hat\sigma$ with $\sigma \in G$ fixes each point of $P$, so $H = G$ for all $t, a \in F$, and Lemma 7.3.1 gives $\Lambda_1 = \emptyset$;
3. for $t = u$ and $a = u + xu^p$ we get $\lambda_0 = -1$ and $\Lambda = \{-1\}$;
4. for $\lambda = -1$ the field $k(x, t') = k(x, u^p)$ is dense in $F$, but $F$ is purely inseparable of degree $p$ over it, so $F$ does not embed in its henselization;
5. for $\lambda \ne -1$ the field $k(x, t')$ is dense in $F$, and $u$ is a simple root of a polynomial over it, as Theorem 7.3.4 says.

Status: elementary, from Example 7.2.6. New in this text, with no check by a second person.

This statement is not in Lean.

*Proof.* (1) The value $\nu(x) = 1$ is not $0$, so the family $(\nu(x))$ is linearly independent over $\mathbb{Q}$. Since $k = k^p$, we have $F = F^p(x, u)$, so $(x, u)$ is a $p$-basis of $F$ by (F3), and $x$ is $p$-independent. The perfect closure $k(x^{1/p^n} : n \ge 0)$ is algebraic over $K$, so it lies in $\tilde K$, and its closure $P$ lies in $C_x$. So $F \subseteq \hat F = P \subseteq C_x$.

(2) Let $y$ lie in the perfect closure of $K$, say $y^{p^n} \in K$. For $\sigma \in G$ we get $(\sigma y - y)^{p^n} = \sigma(y^{p^n}) - y^{p^n} = 0$, so $\sigma y = y$. The map $\hat\sigma$ is continuous, so it fixes the closure $P$ of the perfect closure. Hence each $\sigma \in G$ fixes $t$ and $a$, $H = G$, and no $\lambda$ is bad in Lemma 7.3.1.

(3) We have $F = k(x, u) = k(x, t, a)$. The monomials $1, u, \dots, u^{p-1}$ are a basis of $F$ over $F^p(x)$, because $(x, u)$ is a $p$-basis. In this basis $a + \lambda t = xu^p + (1 + \lambda)u$ has the coordinate $1 + \lambda$ at $u$, and $xu^p \in F^p(x)$. So $a + \lambda t \in F^p(x)$ exactly when $\lambda = -1$.

(4) For $\lambda = -1$ we get $t' = xu^p$ and $k(x, t') = k(x, u^p)$. The Frobenius map $y \mapsto y^p$ of $\Omega$ is a bijection that multiplies values by $p$, so it maps the closure of a set onto the closure of its image. It maps $k(x, u)$ onto $k(x^p, u^p)$ and $P$ onto $P^p = P$. So $k(x^p, u^p)$ is dense in $P$, and so is the larger field $k(x, u^p)$. But $u \notin F^p(x) \supseteq k(x, u^p)$ and $u^p \in k(x, u^p)$, so $F = k(x, u^p)(u)$ is purely inseparable of degree $p$ over $k(x, u^p)$. A henselization is separable over its base field (F2), so $F$ does not embed in $k(x, u^p)^h$ over $k(x, u^p)$.

(5) Let $\lambda \ne -1$, and put $e = 1 + \lambda \ne 0$. Then $u$ is a root of $g(U) = xU^p + eU - t'$, and $g'(U) = e \ne 0$, so $u$ is a simple root. We show directly that $u$ lies in the closure of $k(x, t')$. Put $U_0 = 0$ and $U_{n+1} = (t' - xU_n^p)/e \in k(x, t')$. Since $u = (t' - xu^p)/e$, we get $u - U_{n+1} = -x(u - U_n)^p/e$, so $\nu(u - U_{n+1}) = 1 + p\,\nu(u - U_n)$. We start with $\nu(u - U_0) = \nu(u) = 1 - 1/p > 0$, so $\nu(u - U_n) \to \infty$. Hence the closure of $k(x, t')$ contains $u$, and so it contains $k(x, u)$ and $P$. $\square$

So in this example the stabilizer lemma excludes nothing, and only the linear algebra of part 1 excludes a value. Part 4 shows why that value must be excluded.

### When F lies in the closure

We now come to the first part of the proof: we show that $F \subseteq C_x$ as soon as some of the $x_i$ form a $p$-basis of $\hat F$. The tool is a bound for the distance from an element $u$ to the field $E(u^p)$. Part 1 of the next lemma gives it over an algebraically closed field $E$, with a short argument. Part 2 is the form of Chapter 6, which uses Kaplansky's lemma in the form of Lemma 3.58.3. The proof of Proposition 7.3.7 uses only part 1.

**Lemma 7.3.6 (the distance to $E(u^p)$; Lemma 6.6.4).** Let $(L, \nu)$ be a valued field of characteristic $p$, let $E \subseteq L$ be a subfield, and let $u \in L$.

1. Assume that $E$ is algebraically closed. Then for each $r \in E(u^p)$ there is $c \in E$ with $\nu(u - c) \ge \nu(u - r)$.
2. Let $(c_\rho)$ be a pCs in $E$ of transcendental type (Definition 3.58.1) with the limit $u$, and put $\gamma_\rho = \nu(u - c_\rho)$. Then for each $r \in E(u^p)$ there is an index $\rho_0$ with $\nu(u - r) < \gamma_\rho$ for each $\rho \ge \rho_0$.

Status: part 1 is elementary, and its proof is new in this text, with no check by a second person. We know no source for it in this form, and this does not show that it is new. Part 2 is Lemma 6.6.4, a claim with a written proof. It is derived from Lemma 3.58.3, as in Chapter 6. That proof had no check by a second person, and neither had this text. We did not compare it with [Kap42].

Lean: part 2 is `Singularity.T3PthPowerDistance.exists_valuation_sub_lt` (tamnd/singularity-lean#818). No named hypothesis. Part 1 is not in Lean.

The idea. An element $r$ of $E(u^p)$ is a quotient $f(u^p)/h(u^p)$. Then $u - r$ is $g(u)/h(u^p)$ for the polynomial $g(X) = Xh(X^p) - f(X^p)$, and the derivative of $g$ is just $h(X^p)$, because the other terms are polynomials in $X^p$. So $1/(u - r)$ is the value of the logarithmic derivative $g'/g$ at $u$. In part 1 the polynomial $g$ splits over $E$, and $g'/g$ is the sum of the terms $1/(X - c_j)$ over its roots $c_j$. The ultrametric inequality then gives a root $c_j$ that is at least as close to $u$ as $r$. In part 2, Kaplansky's lemma says that the value of a polynomial at $u$ is its eventual value along the pCs, and that the value of $g$ is eventually smaller than the value of its first Hasse derivative plus $\gamma_\rho$. Dividing gives the claim. Both parts say that a $p$-th power cannot help to approximate $u$.

*Proof.* (1) Let $r \in E(u^p)$. If $u$ is algebraic over $E$, then $u \in E$, because $E$ is algebraically closed, and $c = u$ works. Now let $u$ be transcendental over $E$. Then $u^p$ is transcendental over $E$ too, so we can write $r = f(u^p)/h(u^p)$ with $f, h \in E[Z]$ and $h \ne 0$. Then $h(u^p) \ne 0$. Put $g(X) = X\,h(X^p) - f(X^p) \in E[X]$. The derivative of a polynomial in $X^p$ is $0$ in characteristic $p$, so the formal derivative of $g$ is $g'(X) = h(X^p)$. This is not $0$, so $g$ has a degree $n \ge 1$. We have $g(u) = h(u^p)(u - r)$. The polynomial $g$ is not $0$ and $u$ is transcendental over $E$, so $g(u) \ne 0$, and hence $u \ne r$. The field $E$ is algebraically closed, so $g = e\prod_{j=1}^n(X - c_j)$ with $e \in E^\times$ and $c_j \in E$. The product rule gives the identity $g'/g = \sum_{j=1}^n1/(X - c_j)$ in the field $E(X)$. No $c_j$ equals $u$, because $u \notin E$. So we can evaluate the identity at $u$:

$$\frac{1}{u - r} = \frac{h(u^p)}{g(u)} = \frac{g'(u)}{g(u)} = \sum_{j=1}^n\frac{1}{u - c_j}.$$

By the ultrametric inequality, $-\nu(u - r) \ge \min_j\bigl(-\nu(u - c_j)\bigr)$. So some $j$ has $\nu(u - c_j) \ge \nu(u - r)$, and $c = c_j$ works.

(2) Step 1. By Lemma 3.58.3, part 3, $u$ is transcendental over $E$. So $u^p$ is transcendental over $E$, and we can write $r = f(u^p)/h(u^p)$ with $f, h \in E[Z]$, $h \ne 0$ and $h(u^p) \ne 0$.

Step 2. Put $g(X) = X\,h(X^p) - f(X^p) \in E[X]$. We compute its first Hasse derivative (Definition 3.58.1, part 4). In $E[X, Y]$ we have $(X + Y)^p = X^p + Y^p$. So $h(X^p + Y^p) = h(X^p) + Y^pA$ and $f(X^p + Y^p) = f(X^p) + Y^pB$ with $A, B \in E[X, Y]$. Hence

$$g(X + Y) = (X + Y)\bigl(h(X^p) + Y^pA\bigr) - f(X^p) - Y^pB = g(X) + Y\,h(X^p) + Y^p(\dots).$$

So the coefficient of $Y$ is $g^{[1]}(X) = h(X^p)$. It is not $0$. A constant polynomial has $g^{[1]} = 0$, so $g$ has a degree $n \ge 1$.

Step 3. Let $\beta_0$ and $\beta_1$ be the eventual values of $\nu(g(c_\rho))$ and of $\nu(g^{[1]}(c_\rho))$. Lemma 3.58.3, part 3, applied to $g$, gives $\nu(g(u)) = \beta_0$. The same part, applied to the nonzero polynomial $g^{[1]}$, gives $\nu(g^{[1]}(u)) = \beta_1$, that is, $\nu(h(u^p)) = \beta_1$. (If $g^{[1]}$ is a constant, this is clear.)

Step 4. Lemma 3.58.3, part 4, with $i = 1$, gives $\rho_0$ such that $\beta_0 = \nu(g(c_\rho)) < \nu(g^{[1]}(c_\rho)) + \gamma_\rho = \beta_1 + \gamma_\rho$ for each $\rho \ge \rho_0$.

Step 5. We have $g(u) = u\,h(u^p) - f(u^p) = h(u^p)(u - r)$. So $\nu(u - r) = \beta_0 - \beta_1 < \gamma_\rho$ for each $\rho \ge \rho_0$. $\square$

Part 1 uses no completeness, no condition on the rank, and no pCs. Part 2 has force only when the family $(\gamma_\rho)$ is bounded. If $\gamma_\rho \to \infty$, it says only that $r \ne u$.

**Proposition 7.3.7 (a $p$-basis among the $x_i$ puts $F$ in $C_x$; Proposition 6.6.5).** Let $(F, \nu)$ be in the Setting, and let $x \in F^m$ have values that are linearly independent over $\mathbb{Q}$. Assume that some subset $B$ of $\{x_1, \dots, x_m\}$ is a $p$-basis of $\hat F$. (When $\hat F$ is perfect, $B = \emptyset$.) Then $\hat F \subseteq C_x$.

Status: a claim with a written proof. This is Proposition 6.6.5. An earlier proof had one line by line check inside the project by a reader of the project who did not write it. That proof, and the proof in Chapter 6, used Lemma 7.3.6, part 2, and Lemma 3.58.4 in the steps after Step 1. Step 2 below replaces these steps by Lemma 7.3.6, part 1. This text had no check by a second person. No outside expert has read it.

Lean: `Singularity.T3PBasisClosure.topologicalClosure_subset_closure_algClosure` (tamnd/singularity-lean#836). Step 1 is `pow_mem_topologicalClosure` and `mem_topologicalClosure_adjoin_pow`, with Lemma 6.2.3, part 1, as `isPBasisIn_of_le`. Lean proves the rest by the earlier route, with Lemma 7.3.6, part 2, and Lemma 3.58.4: `Singularity.T3PthPowerDistance.mem_fieldClosure_of_isApprox_adjoin` (tamnd/singularity-lean#818). That route needs the value group $\mathbb{Q}\Gamma_F$ and the residue field $k$ of $\Omega$. Step 2 in the form below is not in Lean. The fact (F1) is `isClosed_closure_union`. The conditions of the Setting enter as hypotheses. No named hypothesis.

The idea. Take $u \in F$ that is transcendental over $K$. Since $B$ is a $p$-basis and $B \subseteq x$, the element $u$ is approximated by $k(x, u^p)$, and so by the larger field $\tilde K(u^p)$. By Lemma 7.3.6, part 1, each element of $\tilde K(u^p)$ is at most as close to $u$ as some element of $\tilde K$. So $u$ is approximated by $\tilde K$, and $u \in C_x$.

*Proof.* The field $C_x$ is closed, so it is enough to show that $F \subseteq C_x$. Let $u \in F$. If $u$ is algebraic over $K$, then $u \in \tilde K \subseteq C_x$. From now on let $u$ be transcendental over $K$.

Step 1: $u$ is approximated by $k(x, u^p)$. The field $k(x, u)$ has the transcendence degree $m + 1$ over $k$, so $F$ is finite over it, say $F = k(x, u)(y_1, \dots, y_r)$. Let $D$ be the closure of $k(x, u)$. The field $D(y_1, \dots, y_r)$ is finite over the complete field $D$, so it is complete and closed by (F1). It contains $F$, so it contains $\hat F$, and it lies in $\hat F$. So $\hat F = D(y_1, \dots, y_r)$ is finite over $D$. The set $B$ lies in $D$. By Lemma 6.2.3, part 1, $B$ is a $p$-basis of $D$. (If $B = \emptyset$, this says that $D$ is perfect; this follows also from Lemma 6.2.1.) So

$$D = \sum_\alpha b^\alpha D^p,$$

where $b^\alpha$ runs over the monomials in the elements of $B$ with exponents less than $p$. Next we identify $D^p$. The field $\Omega$ is perfect, so the Frobenius map $\phi(y) = y^p$ is a bijection of $\Omega$, and $\nu(\phi(y)) = p\nu(y)$. So $\phi$ and $\phi^{-1}$ are continuous, and $\phi$ maps the closure of a set onto the closure of its image. Since $k = k^p$, it maps $k(x, u)$ onto $k(x^p, u^p)$. So $D^p$ is the closure of $k(x^p, u^p)$. Now write $u = \sum_\alpha b^\alpha d_\alpha$ with $d_\alpha \in D^p$. For each $n$ choose $r_{\alpha,n} \in k(x^p, u^p)$ with $\nu(d_\alpha - r_{\alpha,n}) > n$, and put $r_n = \sum_\alpha b^\alpha r_{\alpha,n}$. The $b^\alpha$ lie in $k(x)$, so $r_n \in k(x, u^p)$, and $\nu(u - r_n) \ge \min_\alpha(\nu(b^\alpha) + n) \to \infty$. So $\operatorname{dist}(u, k(x, u^p)) = \infty$.

Step 2: $u$ lies in $C_x$. By Step 1 there are $r_n \in k(x, u^p)$ with $\nu(u - r_n) \to \infty$. Each $r_n$ lies in $\tilde K(u^p)$, and $\tilde K$ is algebraically closed. Lemma 7.3.6, part 1, with $L = \Omega$ and $E = \tilde K$, gives $c_n \in \tilde K$ with $\nu(u - c_n) \ge \nu(u - r_n)$. So $\nu(u - c_n) \to \infty$, and $u$ lies in the closure $C_x$ of $\tilde K$. $\square$

The proof does not use the value group or the residue field of $\Omega$, and it uses no pCs. The argument of Step 2 works in each valued field that contains $\tilde K$ and $u$.

**Example 7.3.8 (the bound of Lemma 7.3.6 at work).** Let $\ell \ne p$ be a prime, and let $F = k(x, u)$ with $u = \sum_{i \ge 1}x^{1 - \ell^{-i}}$ be the field of Example 7.2.22, with $m = 1$, $s = 1$ and $d = 2$. Work in the completion $\Omega_H$ of an algebraic closure of $H = k((x^{\mathbb{Q}}))$, and let $\tilde K$ be the algebraic closure of $K = k(x)$ in $\Omega_H$. Then each $r \in \tilde K(u^p)$ has $\nu(u - r) < 1$. In particular $u$ is not approximated by $k(x, u^p)$, and $\{x\}$ is not a $p$-basis of $\hat F$.

Status: a claim with a written proof, from Example 7.2.22, Lemma 6.10.24 and Lemma 7.3.6, part 1. New in this text, with no check by a second person.

This statement is not in Lean.

*Proof.* By Lemma 6.10.24 (quoted in the proof of Example 7.2.22), each $\alpha \in \tilde K$ has $\nu(u - \alpha) < 1$. The field $\tilde K$ is algebraically closed. Let $r \in \tilde K(u^p)$. Lemma 7.3.6, part 1, with $L = \Omega_H$ and $E = \tilde K$, gives $c \in \tilde K$ with $\nu(u - r) \le \nu(u - c) < 1$. The field $k(x, u^p)$ lies in $\tilde K(u^p)$, so $\operatorname{dist}(u, k(x, u^p)) \le 1$. If $\{x\}$ were a $p$-basis of $\hat F$, Step 1 of the proof of Proposition 7.3.7, with $B = \{x\}$, would give $\operatorname{dist}(u, k(x, u^p)) = \infty$. $\square$

This agrees with $d = 2$: no single element is a $p$-basis of $\hat F$. In this field the proof of Proposition 7.3.7 fails at Step 1, and the argument of Step 2 still holds. The bound $1$ is the distance $\Lambda_0$ of Theorem 7.2.15. Lemma 6.10.24 also shows that the truncations $\sum_{i < n}x^{1 - \ell^{-i}} \in \tilde K$ have the values $\nu(u - \cdot) = 1 - \ell^{-n}$. So $\operatorname{dist}(u, \tilde K) = \operatorname{dist}(u, \tilde K(u^p)) = 1$, and the bound $1$ cannot be made smaller.

### Choosing x

It remains to find an $x$ for Proposition 7.3.7. We need values that are linearly independent over $\mathbb{Q}$, a $p$-basis of $\hat F$ among the $x_i$, and $p$-independence in $F$ for Theorem 7.3.4. The first lemma gives a $p$-basis of $\hat F$ with good values. The trick is that a $p$-basis stays a $p$-basis when we multiply its elements by nonzero $p$-th powers, and this moves each value freely inside its class modulo $p\Gamma_F$.

**Lemma 7.3.9 (a $p$-basis of $\hat F$ with independent values; Lemma 6.8.1).** Let $(F, \nu)$ be in the Setting with $d \le m$. Then there are $b_1, \dots, b_d \in F$ that form a $p$-basis of $\hat F$, such that $\nu(b_1), \dots, \nu(b_d)$ are linearly independent over $\mathbb{Q}$.

Status: a claim with a written proof. This is Lemma 6.8.1. The proof of Lemma 6.8.1 had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. This text had no check by a second person. No outside expert has read it.

Lean: `Singularity.T3PBasisChoice.exists_isPBasis_completion_linearIndependent` (tamnd/singularity-lean#843), for the completion `UniformSpace.Completion F`. Steps 1 to 3 are `Singularity.T3PBasisValues.exists_isPBasis_linearIndependent` (tamnd/singularity-lean#796). The step in the value group is `Singularity.exists_linearIndependent_add_nsmul_real` (on `main`): real numbers $c_1, \dots, c_d$ can be moved inside their cosets $c_i + p\Gamma$ to numbers that are linearly independent over $\mathbb{Q}$, when the subgroup $\Gamma$ of $\mathbb{R}$ has $m \ge d$ such numbers. No named hypothesis.

The idea. Lemma 7.2.3 gives a $p$-basis $c_1, \dots, c_d$ of $\hat F$ inside $F$, but its values can be dependent, or even $0$. Each class $\nu(c_i) + p\Gamma_F$ is a translate of $p\Gamma_F$, which has the rational rank $m$. A $\mathbb{Q}$-subspace of dimension less than $m$ cannot contain such a class. So we can choose the values one by one.

*Proof.* If $d = 0$, the empty family is a $p$-basis of $\hat F$. Let $d \ge 1$. By (F3) the field $F$ has a $p$-basis $z$ with $m + 1$ elements. By Lemma 7.2.3, part 2, some subfamily $c = (c_1, \dots, c_d)$ of $z$ is a $p$-basis of $\hat F$.

Step 1: rescaling keeps a $p$-basis. Let $w_1, \dots, w_d \in F^\times$. Each $w_i^p$ is a nonzero element of $\hat F^p$, so $\hat F^p(c_1w_1^p, \dots, c_dw_d^p) = \hat F^p(c) = \hat F$. A family of $d$ elements that generates $\hat F$ over $\hat F^p$ has $p^d$ monomials that span $\hat F$, and $[\hat F : \hat F^p] = p^d$. So these monomials are a basis, and $(c_iw_i^p)$ is again a $p$-basis of $\hat F$. Its values are $\nu(c_i) + p\nu(w_i)$, and $\nu(w_i)$ can be any element of $\Gamma_F$.

Step 2: the choice of the values. We choose $\gamma_i \in \nu(c_i) + p\Gamma_F$ for $i = 1, \dots, d$, one after the other, such that $\gamma_1, \dots, \gamma_i$ are linearly independent over $\mathbb{Q}$. Let $1 \le i \le d$, assume that $\gamma_1, \dots, \gamma_{i-1}$ are chosen, and let $V \subseteq \mathbb{R}$ be the $\mathbb{Q}$-subspace that they span. Its dimension is $i - 1 \le d - 1 < m$, because $d \le m$. Assume that the whole class $\nu(c_i) + p\Gamma_F$ lies in $V$. Then the differences of its elements lie in $V$. These differences are exactly the elements of $p\Gamma_F$. So $p\Gamma_F \subseteq V$. But $p\Gamma_F$ is isomorphic to $\Gamma_F$, so it contains $m$ elements that are linearly independent over $\mathbb{Q}$, and $\dim V < m$. This is a contradiction. So the class contains some $\gamma_i \notin V$, and then $\gamma_1, \dots, \gamma_i$ are linearly independent over $\mathbb{Q}$.

Step 3. For each $i$ take $w_i \in F^\times$ with $p\nu(w_i) = \gamma_i - \nu(c_i)$, and put $b_i = c_iw_i^p$. Then $\nu(b_i) = \gamma_i$, and $(b_1, \dots, b_d)$ is a $p$-basis of $\hat F$ by Step 1. $\square$

The next lemma completes the family to $m$ elements. The new elements need values that keep the independence, and they must not spoil $p$-independence in $F$. A small perturbation by elements of larger value keeps the values, and a generic choice of the perturbation gives $p$-independence. We test $p$-independence with differentials.

**Lemma 7.3.10 (a good $x$ when $d \le m$; Lemmas 6.8.2 and 6.6.6).** Let $(F, \nu)$ be in the Setting with $d \le m$.

1. There is $x \in F^m$ with values that are linearly independent over $\mathbb{Q}$, $p$-independent in $F$, such that $\{x_1, \dots, x_d\}$ is a $p$-basis of $\hat F$.
2. If $d = s$, then $x$ can be chosen such that, in addition, the classes of $\nu(x_1), \dots, \nu(x_s)$ are a basis of $\Gamma_F/p\Gamma_F$.

Status: a claim with a written proof. Part 1 is Lemma 6.8.2, and part 2 is Lemma 6.6.6. The proofs of both had one line by line check inside the project by a reader of the project who did not write them, and no false step was found. This text had no check by a second person. No outside expert has read it.

Lean: part 1 is `Singularity.T3PBasisChoice.exists_good_family`, and part 2 is `exists_good_family_of_isIndependentModP` (tamnd/singularity-lean#843). Steps 3 to 5 of the proof of part 1 are `Singularity.T3PBasisExchange.exists_isPBasis_add_mul_family` (tamnd/singularity-lean#818), with no use of differentials. The rational rank enters as $m$ values of $F$ that are linearly independent over $\mathbb{Q}$, and $d \le m$ is a hypothesis. No named hypothesis.

The idea. Start from a $p$-basis $y_1, \dots, y_d$ of $\hat F$ with good values, and add $y_{d+1}, \dots, y_m$ with values that keep the independence. The $y_i$ with $i > d$ may be $p$-dependent on the others. So we replace $y_i$ by $y_i + \lambda_iz_i$, where $z_i$ is an element of a $p$-basis of $F$ with a larger value. The values do not change. The family is $p$-independent exactly when the wedge product of the differentials is not $0$, and this wedge product depends on $\lambda$ through a nonzero polynomial.

*Proof.* (1) Step 1: the values. Let $b$ be as in Lemma 7.3.9, and put $y_i = b_i$ and $\gamma_i = \nu(b_i)$ for $i \le d$. The group $\Gamma_F$ has the rational rank $m$, so we can add $\gamma_{d+1}, \dots, \gamma_m \in \Gamma_F$ such that $\gamma_1, \dots, \gamma_m$ are linearly independent over $\mathbb{Q}$. For $d < i \le m$ take $y_i \in F$ with $\nu(y_i) = \gamma_i$.

Step 2: a $p$-basis of $F$ around $y_1, \dots, y_d$. The family $(y_1, \dots, y_d)$ is $p$-independent in $\hat F$, and $F^p \subseteq \hat F^p$, so it is $p$-independent in $F$. By (F3), part 3, it extends to a $p$-basis $(y_1, \dots, y_d, z_{d+1}, \dots, z_{m+1})$ of $F$. For $d < i \le m$ take $w_i \in F^\times$ with $\nu(z_i) + p\nu(w_i) > \gamma_i$, and replace $z_i$ by $z_iw_i^p$. The field $F^p(y_1, \dots, y_d, z)$ does not change, so we still have a $p$-basis of $F$, and now $\nu(z_i) > \gamma_i$ for $d < i \le m$.

Step 3: the family $x(\lambda)$. For $\lambda = (\lambda_{d+1}, \dots, \lambda_m) \in k^{m-d}$ put $x_i = y_i$ for $i \le d$ and $x_i = y_i + \lambda_iz_i$ for $d < i \le m$. Each $\lambda_i$ has the value $0$ or $\infty$, so $\nu(\lambda_iz_i) > \gamma_i$, and $\nu(x_i) = \gamma_i$. So for each $\lambda$ the values of $x$ are linearly independent over $\mathbb{Q}$, and $\{x_1, \dots, x_d\} = \{y_1, \dots, y_d\}$ is a $p$-basis of $\hat F$.

Step 4: the test with differentials. Let $\Omega_{F/k}$ be the $F$-vector space of Kähler differentials. By the proof of Lemma 3.55.5, Steps 2 and 3, the differentials of the elements of a $p$-basis of $F$ are a basis of $\Omega_{F/k}$, and $\mathrm{d}$ vanishes on $F^p$. So $\mathrm{d}y_1, \dots, \mathrm{d}y_d, \mathrm{d}z_{d+1}, \dots, \mathrm{d}z_{m+1}$ is a basis of $\Omega_{F/k}$, and the wedge products of $m$ distinct elements of this basis are a basis of $\bigwedge^m\Omega_{F/k}$. We claim: if $\mathrm{d}x_1 \wedge \dots \wedge \mathrm{d}x_m \ne 0$, then $x$ is $p$-independent in $F$. Indeed, assume that $x$ is not $p$-independent. Then $[F^p(x) : F^p] < p^m$ by Lemma 7.2.2, part 3. In the chain $F^p \subseteq F^p(x_1) \subseteq \dots \subseteq F^p(x_1, \dots, x_m)$ each step has the degree $1$ or $p$, because $x_i^p \in F^p$. So some step has the degree $1$: $x_i \in F^p(x_1, \dots, x_{i-1})$. This field is algebraic over $F^p$, so it equals the ring $F^p[x_1, \dots, x_{i-1}]$, and $x_i = Q(x_1, \dots, x_{i-1})$ for a polynomial $Q$ with coefficients in $F^p$. The differential kills these coefficients, so $\mathrm{d}x_i = \sum_{j < i}\frac{\partial Q}{\partial X_j}(x)\,\mathrm{d}x_j$, and the wedge product is $0$.

Step 5: a good $\lambda$. For $i > d$ we have $\mathrm{d}x_i = \mathrm{d}y_i + \lambda_i\,\mathrm{d}z_i$, because $\lambda_i \in k$ and $\mathrm{d}$ is $k$-linear. Expand $\mathrm{d}x_1 \wedge \dots \wedge \mathrm{d}x_m$ by choosing, for each $i > d$, either $\mathrm{d}y_i$ or $\lambda_i\,\mathrm{d}z_i$. Let $P(\lambda) \in F$ be the coordinate of the result at the basis vector $\omega = \mathrm{d}y_1 \wedge \dots \wedge \mathrm{d}y_d \wedge \mathrm{d}z_{d+1} \wedge \dots \wedge \mathrm{d}z_m$. Then $P$ is a polynomial over $F$ in $\lambda_{d+1}, \dots, \lambda_m$, of degree at most $1$ in each variable. A choice in which $\mathrm{d}y_i$ is taken for the indices $i$ of a set $I \ne \emptyset$ gives a multiple of $\prod_{i \notin I}\lambda_i$, which is not the monomial $\lambda_{d+1}\cdots\lambda_m$. The choice of $\lambda_i\,\mathrm{d}z_i$ for each $i > d$ gives exactly $\lambda_{d+1}\cdots\lambda_m\,\omega$. So the coefficient of $\lambda_{d+1}\cdots\lambda_m$ in $P$ is $1$, and $P \ne 0$. A nonzero polynomial in $m - d$ variables over a field does not vanish on all of $k^{m-d}$ when $k$ is infinite. So there is $\lambda$ with $P(\lambda) \ne 0$. For this $\lambda$ the wedge product is not $0$, and by Step 4 the family $x$ is $p$-independent in $F$. (If $d = m$, there is no $\lambda$, and the wedge product is $\omega$ itself.)

(2) Let $d = s$. Take $\gamma_1, \dots, \gamma_s \in \Gamma_F$ whose classes are a basis of $\Gamma_F/p\Gamma_F$, and take $y_i \in F$ with $\nu(y_i) = \gamma_i$. By Lemma 3.55.6, part 1, the $\gamma_i$ are linearly independent over $\mathbb{Z}$, so over $\mathbb{Q}$. Let $\alpha \ne \alpha'$ in $\{0, \dots, p - 1\}^s$. Then $\sum_i(\alpha_i - \alpha'_i)\gamma_i \notin p\Gamma_F$, because the classes are independent over $\mathbb{F}_p$ and some $\alpha_i - \alpha'_i$ is not divisible by $p$. So the $p^s$ monomials $y^\alpha$ have values in pairwise different classes modulo $p\Gamma_F$. The value group of $\hat F^p$ is $p\Gamma_{\hat F} = p\Gamma_F$ by (F4). So in a sum $\sum_\alpha e_\alpha y^\alpha$ with $e_\alpha \in \hat F^p$ the nonzero terms have pairwise different values, and the sum is $0$ only if all $e_\alpha$ are $0$. So the monomials are linearly independent over $\hat F^p$. There are $p^s = p^d$ of them, so $(y_1, \dots, y_s)$ is a $p$-basis of $\hat F$ with values that are linearly independent over $\mathbb{Q}$. Now run the proof of part 1 with this family in place of the family $b$ of Lemma 7.3.9. $\square$

**Example 7.3.11 (the values must be moved).** Let $F = k(x, u)$ with $u = \sum_{n \ge 1}x^{n!}$ be the field of Example 7.2.5, with $m = d = 1$ and $\hat F = k((x))$. The pair $z = (1 + x, u)$ is a $p$-basis of $F$. The proof of Lemma 7.3.9 can pick $c_1 = 1 + x$ from $z$, with the value $0$. It then moves the value to $\gamma_1 = p$ and gives $b_1 = x^p(1 + x)$. Lemma 7.3.10 gives $x_1 = b_1$, Proposition 7.3.7 gives $F \subseteq C_{x_1}$, and Theorem 7.3.4 applies with $x_1$, $t = u$ and $a = x$, with $\lambda_0 = 0$.

Status: elementary. New in this text, with no check by a second person.

This statement is not in Lean.

*Proof.* We have $F^p(1 + x, u) = F^p(x, u) = F$, so $z$ is a $p$-basis of $F$ by (F3). The element $1 + x$ is not a $p$-th power in $k((x))$, because its series has a nonzero coefficient at $x^1$. So $(1 + x)$ is $p$-independent in $\hat F$. Since $d = 1$, it is a maximal $p$-independent subfamily of $z$ in $\hat F$, and so a $p$-basis of $\hat F$ (Lemma 7.2.3, part 2). Its value is $0$, and a family with the value $0$ is not linearly independent over $\mathbb{Q}$. In Step 2 of the proof of Lemma 7.3.9 we have $V = \{0\}$ and the class $0 + p\mathbb{Z}$, which contains $\gamma_1 = p \notin V$. With $w_1 = x$ we get $b_1 = (1 + x)x^p$. Since $d = m$, Lemma 7.3.10 adds nothing, and $x_1 = b_1$. Now $F^p(x_1) = F^p(x)$, so $x_1$ is $p$-independent in $F$, and $(x_1, u)$ is a $p$-basis of $F$. Proposition 7.3.7 with $B = \{x_1\}$ gives $\hat F \subseteq C_{x_1}$. Here this is also clear directly: $x$ is a root of $X^p(1 + X) - x_1$, so $x \in \widetilde{k(x_1)}$ and $k((x)) \subseteq C_{x_1}$. Finally $F = k(x_1, u, x)$, and $x + \lambda u \in F^p(x_1) = F^p(x)$ holds exactly for $\lambda = 0$, because $u \notin F^p(x)$. $\square$

We do not compute the finite set $\Lambda_1$ of this example. Lemma 7.3.1 says only that it is finite.

### The theorem

**Theorem 7.3.12 (the case $d \le m$; Theorem 6.8.3).** Let $(F, \nu)$ be in the Setting with $d \le m$, that is, $[\hat F : \hat F^p] \le p^m$. Then there is $x \in F^m$ with values that are linearly independent over $\mathbb{Q}$ and $p$-independent in $F$, such that $F \subseteq C_x$. For each such $x$, each $t$ with $(x, t)$ a $p$-basis of $F$ and each $a$ with $F = k(x, t, a)$, all but finitely many $\lambda \in k$ give an element $t' = a + \lambda t$ such that $F | k(x, t')$ is finite and separable, $k(x, t')$ is dense in $F$, and $F$ embeds in $k(x, t')^h$ over $k(x, t')$, respecting the valuations. So HR($F$) holds.

Status: a claim with a written proof. This is Theorem 6.8.3, without the claim on M($F$), which is Corollary 7.3.14 here. The proof of Theorem 6.8.3 had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. This text had no check by a second person. HR($F$) here does not depend on Theorem 3.47.2. No outside expert has read it.

Lean: for the wild fields, the named hypothesis `Singularity.T3Assembly.HRSmall p r` (on `main`, tamnd/singularity-lean#720). Lean states $d \le m$ as the negation of `Singularity.T3Assembly.IsAnalyticCompletion p r V`. A later module proves the theorem in another setting: `Singularity.T3CaseDAtMostM.caseDAtMostM` (tamnd/singularity-lean#882). It gives $x$ with $F \subseteq C_x$ and $t$ such that the family has the HR property of the definition `IsHRFamily`. The choice of $x$ is `exists_good_x` (Lemmas 7.3.9 and 7.3.10 with Proposition 7.3.7), `forall_mem_fieldClosure_of_good_family` applies Proposition 7.3.7, and `isHRFamily_of_forall_mem` applies Theorem 7.3.4. It has no named hypothesis. The Setting enters as ordinary hypotheses on a field $\Omega$: $\Omega$ is complete and algebraically closed, its values lie in $\mathbb{Q}\Gamma_F$, and its residue field is $k$. These are the facts (F3) and (F6) of Section 7.2. The named hypothesis `HRSmall` uses a valuation subring $V$ and an algebraic $\Omega$, and Theorem 7.3.22 is the theorem in that form. The bridge from the setting of `caseDAtMostM` to that of `HRSmall` is the boxes B3a, B6a, B6b and B6d of tamnd/singularity-lean#673 (Proposition 7.3.21, Lemma 7.3.17, Proposition 7.3.19 and Theorem 7.3.22). This bridge is in the module `T3HRSmall` (tamnd/singularity-lean#945). There `Singularity.T3HRSmall.hrSmall` proves `HRSmall` from the named hypothesis `Singularity.T3HRSmall.CompletionIsAlgClosed` (Proposition 7.3.18). So `HRSmall` is proved in Lean up to this one named hypothesis. `Singularity.T3CompletionAlgClosed.completionIsAlgClosed_holds` (tamnd/singularity-lean#997) proves `CompletionIsAlgClosed`, and `Singularity.T3CompletionAlgClosed.hrSmall_holds` (tamnd/singularity-lean#997) proves `HRSmall` with no named hypothesis. `Singularity.T3Main.hasRationalHenselianSubfield_of_not_isAnalyticCompletion_holds` (tamnd/singularity-lean#2994) states the theorem in the form of `HRSmall`, with fact (F6) supplied, with no named hypothesis.

This theorem is part 1 of Theorem 7.1.3. It holds in the tame case $s = m$ too.

*Proof.* Lemma 7.3.10, part 1, gives $x$ with values that are linearly independent over $\mathbb{Q}$ and $p$-independent in $F$, such that $B = \{x_1, \dots, x_d\}$ is a $p$-basis of $\hat F$. If $d = 0$, then $B = \emptyset$ and $\hat F$ is perfect. Proposition 7.3.7 gives $\hat F \subseteq C_x$, so $F \subseteq C_x$. Theorem 7.3.4 applies to each $x$ with these properties, and it gives the rest. $\square$

The proof uses $d \le m$ only in Lemma 7.3.9, to find enough room for independent values. Proposition 7.3.7 needs only that some $x_i$ form a $p$-basis of $\hat F$, and Theorem 7.3.4 does not use $d$ at all.

**Corollary 7.3.13 (no inseparable defect; Theorem 6.6.7).** Let $(F, \nu)$ be in the Setting with $d = s$. Then there is $x$ as in Theorem 7.3.12 such that the classes of $\nu(x_1), \dots, \nu(x_s)$ are a basis of $\Gamma_F/p\Gamma_F$, and HR($F$) holds. In particular HR($F$) holds when $\hat F$ is perfect, and then $s = d = 0$.

Status: a claim with a written proof. This is Theorem 6.6.7. Its proof had one line by line check inside the project, in its form in Section 6.6, by a reader of the project who did not write it. This text had no check by a second person. No outside expert has read it.

Lean: `Singularity.T3NoInseparableDefect.noInseparableDefect` (tamnd/singularity-lean#908), from Theorem 7.3.12 in the form `caseDAtMostM`. The last claim, for a perfect $\hat F$, is `perfectCompletion`. The bound $s \le m$ of Lemma 3.55.6, part 1, is `card_le_of_isIndependentModP` and `card_le_rank_of_isIndependentModP`. No named hypothesis. The Setting enters as in Theorem 7.3.12.

*Proof.* By Lemma 3.55.6, part 1, $s \le m$, so $d = s \le m$. Lemma 7.3.10, part 2, gives $x$ with the extra property on the classes, and the proof of Theorem 7.3.12 applies to this $x$. If $\hat F$ is perfect, then $d = 0$, and $s \le d$ by Lemma 7.2.3, part 3, so $s = 0$. $\square$

**Corollary 7.3.14 (the property M; Corollary 6.6.8).** In Theorems 7.3.4 and 7.3.12 and in Corollary 7.3.13, M($F$) holds, $F$ has a good ring, and $\nu$ has local uniformization on $F$.

Status: a claim with a written proof, with quoted input of the project: Proposition 3.50.7 and, through it, Theorem 3.47.2, part 3, and Lemma 3.45.8. This is Corollary 6.6.8. When $\Gamma_F$ is not finitely generated, and so in each case with $s < m$, the proof uses Theorem 3.47.2 in case (a), for which the project knows no literature support. The proof had one line by line check inside the project, in its form in Section 6.6, and no outside reading.

Lean: for the wild fields with $d \le m$, `Singularity.T3Assembly.localUniformization_of_pDegree_le` (on `main`, tamnd/singularity-lean#720) gives M($F$) and local uniformization from the named hypotheses `Singularity.T3Assembly.RationalM p r` and `Singularity.T3Assembly.HRSmall p r`. The hypothesis `HRSmall` is proved by `Singularity.T3HRSmall.hrSmall` (tamnd/singularity-lean#945) from the named hypothesis `CompletionIsAlgClosed` (Theorem 7.3.22). The good ring is not in Lean.

*Proof.* HR($F$) is statement 3 of Proposition 3.50.7, and that proposition gives M($F$) and a good ring. Lemma 3.45.6 gives local uniformization. The field $k(x, t')$ is dense in $F$, so it has the value group $\Gamma_F$ (Lemma 3.45.5, part 2). If $\Gamma_F$ is not finitely generated, the proof of Proposition 3.50.7 is in case (a) of Theorem 3.47.2, part 1. This happens when $s < m$. Indeed, if $\Gamma_F$ were finitely generated, then $\Gamma_F \cong \mathbb{Z}^m$ by Lemma 3.55.6, part 4, and $\Gamma_F/p\Gamma_F \cong \mathbb{F}_p^m$, so $s = m$. $\square$

**Corollary 7.3.15 (a good $x$ exists exactly when $d \le m$).** Let $(F, \nu)$ be in the Setting. These conditions are equivalent.

1. $d \le m$.
2. There is $x \in F^m$ with values that are linearly independent over $\mathbb{Q}$, $p$-independent in $F$, such that $F \subseteq C_x$.
3. There is $z \in F^m$ with $F \subseteq C_z$.

Status: a claim with a written proof. This is the part of Corollary 6.8.14 with items 1 to 3, and items 1 to 3 of Corollary 7.2.18. The proof of item 1 to item 2 is now in this chapter. No outside expert has read it.

Lean: the step from item 1 to item 2 is `Singularity.T3CaseDAtMostM.exists_good_x` (tamnd/singularity-lean#882), and the step from item 3 to item 1 is Corollary 7.2.13, `Singularity.T3ClosurePDegree.finiteDimensional_and_pDegree_closure_le_of_subset` (tamnd/singularity-lean#811). Lean does not join them in one statement. No named hypothesis.

*Proof.* Item 1 gives item 2 by Theorem 7.3.12. Item 2 gives item 3 with $z = x$. Item 3 gives item 1 by Corollary 7.2.13. $\square$

So with Corollary 7.2.18, all five conditions of that corollary give HR($F$), and each step of the proof is now in Sections 7.2 and 7.3.

**Remark 7.3.16 (what this section changes in the proofs of Chapter 6).** We read the proofs of Lemmas 6.6.1, 6.6.2, 6.6.4, 6.6.6, 6.8.1 and 6.8.2, Theorem 6.6.3 and Proposition 6.6.5 again line by line while we wrote this section. We found no false step. We changed these points.

1. The earlier proof of Theorem 6.6.3 asserted the automorphism $\tau$ of $\tilde D$ and the equality $\hat\sigma = \tau$ on $\tilde D$ in one sentence each. Steps B to E of the proof of Theorem 7.3.4 write them out: the extension of the isomorphism $D(a') \to D(a'')$, the fact that $\tau$ maps $\tilde K$ onto $\tilde K$, and the limit argument for $\hat\sigma = \tau$.
2. The earlier proof of Proposition 6.6.5 used the word "limit" in two senses: for approximation by a set in Step 1, and for the limit of a pCs in Step 3. Here the first sense is called "approximated by". In Step 1 we use the Frobenius map of $\Omega$, which is a bijection, in place of the map from $\hat F$ to $\hat F^p$; this makes the identification of $D^p$ with the closure of $k(x^p, u^p)$ immediate.
3. The earlier proof of Lemma 6.6.2 called the compactness of $G$ standard. We give the reduction to the Galois group of $K^s | K^h$ and a source.
4. Lemma 6.6.6 is now part 2 of Lemma 7.3.10, so the argument with differentials is written once.
5. Theorem 6.8.3 states HR($F$) and M($F$) together. Here HR($F$) is Theorem 7.3.12, which does not use Theorem 3.47.2, and M($F$) is Corollary 7.3.14, which does. This is the same separation as in Remark 7.2.17.
6. Example 7.3.5 shows that part 1 of Theorem 7.3.4 is needed: a dense subfield over which $F$ is inseparable does not give HR.
7. The earlier proof of Proposition 6.6.5 used Lemma 6.6.4 and Kaplansky's construction of a pCs (Lemmas 3.58.3 and 3.58.4) after Step 1, and it needed the value group and the residue field of $\Omega$. Here Step 2 of the proof of Proposition 7.3.7 uses Lemma 7.3.6, part 1, which needs none of these. Lemma 6.6.4 is kept as Lemma 7.3.6, part 2.

None of these changes a statement of Chapter 6.

Status: a remark on the proofs. New in this text, with no check by a second person.

This statement is not in Lean.

### Theorem 7.3.12 inside an algebraic closure

Theorem 7.3.12 and its proof live in the field $\Omega$ of Section 7.2, which is complete. The data of HR often come in another form: an algebraically closed field $\bar F$ that is algebraic over $F$, and a valuation ring $W$ of $\bar F$ that lies over the valuation ring $\mathcal{O}_F$ of $\nu$. Then the field $\bar F$ is not complete, and $W$ is a ring, not a valuation with real values. The henselization in HR is then the henselization inside $\bar F$. This part shows that Theorem 7.3.12 holds in this form too (Theorem 7.3.22). On the way it proves the last claim of (F6), that the completion of an algebraically closed field of rank one is algebraically closed (Proposition 7.3.18). It also writes the condition $d = m + 1$ as a property of complete fields (Proposition 7.3.21).

The plan has three steps. First, $W$ gets real values (Lemma 7.3.17). Second, the completion $\Omega'$ of $\bar F$ is a field $\Omega$ in the sense of Section 7.2 (Proposition 7.3.19), so Theorem 7.3.12 applies inside $\Omega'$. Third, Theorem 7.3.12 gives two facts that concern $F$ alone: $F$ is separable over $R = k(x, t')$, and $R$ is dense in $F$. Krasner's argument inside $\bar F$ turns them into $F \subseteq h_{\bar F}(R)$. We do not compare the henselization of $R$ inside $\bar F$ with the henselization of $R$ inside $\Omega'$. The proof does not need it.

**Lemma 7.3.17 (real values on an algebraic extension).** Let $(L, \nu)$ be a valued field with real values, with the valuation ring $\mathcal{O}_L$ and the residue field $\kappa_L$. Let $L'$ be an algebraic extension field of $L$, and let $W$ be a valuation ring of $L'$ with $W \cap L = \mathcal{O}_L$.

1. There is exactly one valuation $\nu'$ of $L'$ with real values that has the valuation ring $W$ and extends $\nu$.
2. For each $y \in L'^\times$ some integer $n \ge 1$ has $n\nu'(y) \in \Gamma_L$. So $\Gamma_{L'} \subseteq \mathbb{Q}\Gamma_L$. If $L'$ is algebraically closed, then $\Gamma_{L'} = \mathbb{Q}\Gamma_L$.
3. The residue field of $W$ is algebraic over $\kappa_L$.
4. Let $\Gamma$ be a nonzero subgroup of $\mathbb{R}$, and let $\psi \colon \Gamma \to \mathbb{R}$ be a homomorphism with $\psi(\gamma) < \psi(\delta)$ whenever $\gamma < \delta$. Then there is a real number $c > 0$ with $\psi(\gamma) = c\gamma$ for each $\gamma \in \Gamma$.

Status: standard facts of valuation theory [Kuh-book]. We give the proofs. The text is new, with no check by a second person.

Lean: box B6a of tamnd/singularity-lean#673, in the module `T3HRSmall` (tamnd/singularity-lean#945). There part 1 has another proof: `Singularity.T3HRSmall.mulArchimedean_of_comap_eq` and `isNontrivial_of_comap_eq` show that the value group of $W$ is archimedean and not trivial, and `exists_valuation_nnreal` embeds it in the real numbers by the theorem of Hölder. Parts 2 and 3 are `Singularity.exists_pow_valuation_eq_algebraMap` and `Singularity.ResidueSurjective.of_isAlgebraic` (on `main`). Part 4 is not in Lean in this form. No named hypothesis.

The idea. An algebraic relation of $y$ over $L$ is a sum that is $0$. In such a sum two terms must have the same size for $W$. This says that a power $y^n$ is an element of $L$ times a unit of $W$. So $\nu'(y)$ must be $\nu(a)/n$, and this formula defines $\nu'$.

*Proof.* We use two facts on the valuation ring $W$. Its group of units is $W^\times$, and its maximal ideal is $\mathfrak{m}_W = W \setminus W^\times$. For $a, b \in L'^\times$, at least one of $a/b$ and $b/a$ lies in $W$. Since $W \cap L = \mathcal{O}_L$, an element $a \in L^\times$ lies in $W^\times$ if and only if $a$ and $a^{-1}$ lie in $\mathcal{O}_L$, that is, if and only if $\nu(a) = 0$. In the same way $\mathfrak{m}_W \cap L$ is the maximal ideal of $\mathcal{O}_L$.

Step 1: a power of $y$ is an element of $L$ times a unit. Let $y \in L'^\times$. It is algebraic over $L$, so $\sum_{i \in I}a_iy^i = 0$ for a finite nonempty set $I$ of integers $i \ge 0$ and elements $a_i \in L^\times$. Put $z_i = a_iy^i$. Any two of the $z_i$ have a quotient in $W$ in one order, so there is $j \in I$ with $z_i/z_j \in W$ for each $i \in I$. If $z_i/z_j \in \mathfrak{m}_W$ for each $i \ne j$, then $0 = \sum_iz_i/z_j \in 1 + \mathfrak{m}_W$, which is false, because $1 + \mathfrak{m}_W \subseteq W^\times$. So some $i \ne j$ has $z_i/z_j = (a_i/a_j)y^{i-j} \in W^\times$. Put $n = |i - j| \ge 1$. Then $y^n/a \in W^\times$ for $a = (a_j/a_i)^{\pm 1} \in L^\times$, with the sign of $i - j$.

Step 2: the definition of $\nu'$. For $y \in L'^\times$ choose $n \ge 1$ and $a \in L^\times$ with $y^n/a \in W^\times$, and put $\nu'(y) = \nu(a)/n$. Put $\nu'(0) = \infty$. The value does not depend on the choice. Indeed, let also $y^{n'}/a' \in W^\times$. Then $y^{nn'}/a^{n'}$ and $y^{nn'}/a'^n$ lie in $W^\times$, so their quotient $a'^n/a^{n'}$ lies in $W^\times \cap L$. So $\nu(a'^n) = \nu(a^{n'})$, that is, $\nu(a')/n' = \nu(a)/n$. For $y \in L^\times$ we can take $n = 1$ and $a = y$, so $\nu'$ extends $\nu$.

Step 3: $\nu'$ is a valuation with the ring $W$. Let $y, z \in L'^\times$ with $y^n/a$ and $z^{n'}/b$ in $W^\times$. Then $(yz)^{nn'}/(a^{n'}b^n) \in W^\times$, so $\nu'(yz) = \nu'(y) + \nu'(z)$. Next, $y \in W$ if and only if $y^n \in W$: if $y \notin W$, then $y^{-1} \in \mathfrak{m}_W$, so $y^{-n} \in \mathfrak{m}_W$ and $y^n \notin W$. And $y^n \in W$ if and only if $a \in W \cap L = \mathcal{O}_L$, that is, $\nu(a) \ge 0$. So $y \in W$ if and only if $\nu'(y) \ge 0$. Now let $y \ne 0$ and $\nu'(y) \le \nu'(z)$. Then $\nu'(z/y) \ge 0$, so $z/y \in W$ and $1 + z/y \in W$. If $y + z \ne 0$, then $\nu'(y + z) = \nu'(y) + \nu'(1 + z/y) \ge \nu'(y)$. So $\nu'$ satisfies the ultrametric inequality, and it is a valuation with the valuation ring $W$.

Step 4: uniqueness. Let $\nu''$ be a valuation of $L'$ with real values, with the ring $W$, that extends $\nu$. It is $0$ on $W^\times$. So $y^n/a \in W^\times$ gives $n\nu''(y) = \nu''(a) = \nu(a)$, and $\nu''(y) = \nu'(y)$. This proves part 1.

(2) In Step 2, $n\nu'(y) = \nu(a) \in \Gamma_L$. If $L'$ is algebraically closed, let $a \in L^\times$ and $n \ge 1$, and take $y \in L'$ with $y^n = a$. Then $\nu'(y) = \nu(a)/n$. So each element of $\mathbb{Q}\Gamma_L$ is a value of $L'$.

(3) Let $y \in W$. Take a relation $\sum_ia_iy^i = 0$ with $a_i \in L$, not all $0$. Divide it by a coefficient $a_j$ of the least value. Then all coefficients lie in $\mathcal{O}_L$, and the coefficient at $y^j$ is $1$. Reduce the relation modulo $\mathfrak{m}_W$. Since $\mathfrak{m}_W \cap L$ is the maximal ideal of $\mathcal{O}_L$, the residues of the coefficients lie in $\kappa_L$, and the residue at $y^j$ is $1$. So the residue of $y$ is a root of a nonzero polynomial over $\kappa_L$.

(4) Take $\gamma_0 \in \Gamma$ with $\gamma_0 > 0$, and put $c = \psi(\gamma_0)/\gamma_0$. Then $c > 0$, because $\psi(\gamma_0) > \psi(0) = 0$. Let $\gamma \in \Gamma$, and let $a, b$ be integers with $b > 0$. Since $\psi$ is additive and strictly increasing, $b\gamma < a\gamma_0$ holds if and only if $b\psi(\gamma) < a\psi(\gamma_0) = ac\gamma_0$. So for each rational number $q = a/b$ we have $\gamma/\gamma_0 < q$ if and only if $\psi(\gamma)/(c\gamma_0) < q$. Two real numbers with the same rational numbers above them are equal. So $\psi(\gamma) = c\gamma$. $\square$

Part 4 says that a valuation with real values is fixed by its valuation ring up to a positive factor. Proposition 7.3.21 uses this.

**Proposition 7.3.18 (the completion of an algebraically closed field).** Let $(A, \nu)$ be a valued field of rank one that is algebraically closed, and let $(\Omega', \nu)$ be its completion. Then $\Omega'$ is algebraically closed. The field $A$ is dense in $\Omega'$, so $\Omega'$ has the value group and the residue field of $A$.

Status: a standard fact [Kuh-book]. It is the last claim of (F6), which Section 7.2 quotes. We give the proof. The text is new, with no check by a second person.

Lean: box B6b of tamnd/singularity-lean#673, in the module `T3HRSmall` (tamnd/singularity-lean#945). There the first claim is the named hypothesis `Singularity.T3HRSmall.CompletionIsAlgClosed`. `Singularity.T3CompletionAlgClosed.completionIsAlgClosed_holds` (tamnd/singularity-lean#997) proves it. The density, the value group and the residue field are `Singularity.T3HRSmall.exists_valuation_sub_coe_lt`, `exists_coe_valuation_eq` and `denseSubfield_completion`.

The idea. Approximate a monic polynomial $f$ over $\Omega'$ by monic polynomials $f_r$ over $A$. Each $f_r$ has all its roots in $A$. A root of $f_r$ is close to some root of $f_{r+1}$, because the product of the distances to all roots of $f_{r+1}$ is the small value $f_{r+1}(b) = f_{r+1}(b) - f_r(b)$. So we can choose roots $b_r$ of $f_r$ that form a Cauchy sequence. Its limit is a root of $f$.

*Proof.* The last claim is Lemma 3.45.5, part 2, because $A$ is dense in its completion. Let $f = X^n + a_{n-1}X^{n-1} + \dots + a_0 \in \Omega'[X]$ with $n \ge 1$. We show that $f$ has a root in $\Omega'$. Then each nonconstant polynomial over $\Omega'$ has a root, after we divide it by its leading coefficient, and $\Omega'$ is algebraically closed. Choose a real number $\mu \ge 0$ with $\nu(a_j) > -\mu$ for each $j < n$.

Step 1: the polynomials $f_r$. For each integer $r \ge 1$ and each $j < n$ choose $a_{j,r} \in A$ with $\nu(a_j - a_{j,r}) > r$ (Lemma 3.45.5, part 4). Then $\nu(a_{j,r}) \ge \min(\nu(a_j), \nu(a_j - a_{j,r})) > -\mu$. Put $f_r = X^n + \sum_{j<n}a_{j,r}X^j \in A[X]$ and $\varepsilon_r = \min_{j<n}\nu(a_{j,r+1} - a_{j,r})$. Then $\varepsilon_r \ge \min_j\min(\nu(a_{j,r+1} - a_j), \nu(a_j - a_{j,r})) > r$.

Step 2: the roots of $f_r$ are bounded. Let $b \in \Omega'$ with $f_r(b) = 0$. We show $\nu(b) \ge -\mu$. Assume that $\nu(b) < -\mu$. Then $\nu(b) < 0$, and for $j < n$ we get $\nu(a_{j,r}b^j) > -\mu + j\nu(b) > (j + 1)\nu(b) \ge n\nu(b)$. So the term $b^n$ has a smaller value than each other term of $f_r(b)$, and $f_r(b) \ne 0$. This is false.

Step 3: a sequence of roots. The field $A$ is algebraically closed. Let $b_1 \in A$ be a root of $f_1$. Let $r \ge 1$, and let $b_r \in A$ be a root of $f_r$. Write $f_{r+1} = \prod_{l=1}^n(X - c_l)$ with $c_l \in A$. Then

$$f_{r+1}(b_r) = f_{r+1}(b_r) - f_r(b_r) = \sum_{j<n}(a_{j,r+1} - a_{j,r})b_r^j.$$

By Step 2, $\nu(b_r) \ge -\mu$, and $\mu \ge 0$. So the $j$-th term has a value at least $\varepsilon_r - j\mu \ge \varepsilon_r - (n - 1)\mu$. Hence $\sum_l\nu(b_r - c_l) = \nu(f_{r+1}(b_r)) \ge \varepsilon_r - (n - 1)\mu$, and some $l$ has $\nu(b_r - c_l) \ge (\varepsilon_r - (n - 1)\mu)/n$. Put $b_{r+1} = c_l$. Then $\nu(b_{r+1} - b_r) > (r - (n - 1)\mu)/n$.

Step 4: the limit is a root. For $s > r$ the ultrametric inequality gives $\nu(b_s - b_r) \ge \min_{r \le i < s}\nu(b_{i+1} - b_i) > (r - (n - 1)\mu)/n$. So $(b_r)$ is a Cauchy sequence. The field $\Omega'$ is complete, so the sequence has a limit $b$, and $\nu(b - b_r) \ge (r - (n - 1)\mu)/n$ for each $r$. For large $r$ this is larger than $-\mu$, so $\nu(b) \ge \min(\nu(b_r), \nu(b - b_r)) \ge -\mu$. Put $a_n = a_{n,r} = 1$. Then

$$f(b) = f(b) - f_r(b_r) = \sum_{j \le n}\bigl(a_j(b^j - b_r^j) + (a_j - a_{j,r})b_r^j\bigr).$$

We have $b^j - b_r^j = (b - b_r)\sum_{i<j}b^ib_r^{j-1-i}$, so $\nu(b^j - b_r^j) \ge \nu(b - b_r) - (n - 1)\mu$. Hence each term has a value at least $\min\bigl(\nu(b - b_r) - n\mu, r - (n - 1)\mu\bigr)$. This bound tends to $\infty$ as $r \to \infty$, and $f(b)$ does not depend on $r$. So $f(b) = 0$. $\square$

The proof uses only the ultrametric inequality, completeness and the density of $A$. It does not use (F1) to (F6).

**Proposition 7.3.19 (the Setting inside an algebraic closure).** Let $(F, \nu)$ be in the Setting, with the valuation ring $\mathcal{O}_F$. Let $\bar F$ be an algebraically closed field that is algebraic over $F$, and let $W$ be a valuation ring of $\bar F$ with $W \cap F = \mathcal{O}_F$. Let $\bar\nu$ be the valuation of $\bar F$ that Lemma 7.3.17, part 1, gives, and let $\Omega'$ be the completion of $(\bar F, \bar\nu)$.

1. The valuation $\bar\nu$ has the value group $\mathbb{Q}\Gamma_F$ and the residue field $k$.
2. The field $\Omega'$ is complete and algebraically closed, and $\bar F$ is a dense subfield of it, with the restriction of the valuation of $\Omega'$. The value group of $\Omega'$ is $\mathbb{Q}\Gamma_F$, and its residue field is $k$.
3. The closure $\hat F'$ of $F$ in $\Omega'$ is a completion of $(F, \nu)$. So $[\hat F' : \hat F'^p] = p^d$.
4. The algebraic closure $A'$ of $\hat F'$ in $\Omega'$ is an algebraic closure of $\hat F'$, with the extension of $\nu$, and $\Omega'$ is its completion. So we may take $\Omega = \Omega'$ and $\hat F = \hat F'$ in Section 7.2, and the results of Sections 7.2 and 7.3 hold inside $\Omega'$.

Status: a claim with a written proof, from Lemma 7.3.17, Proposition 7.3.18 and standard facts on completions. New in this text, with no check by a second person.

Lean: box B6b of tamnd/singularity-lean#673, in the module `T3HRSmall` (tamnd/singularity-lean#945). There $\Omega'$ is the completion `UniformSpace.Completion` of $\bar F$, part 2 takes algebraic closedness from the named hypothesis `CompletionIsAlgClosed`, and the value group and the residue field are proved as the hypotheses of `Singularity.T3CaseDAtMostM.caseDAtMostM`. Part 4 is not stated in Lean, because Lean states Theorem 7.3.12 for an abstract complete field.

*Proof.* (1) The value group $\Gamma_F$ is not zero, because its rational rank is $m \ge 1$. By Lemma 7.3.17, part 2, the value group of $\bar\nu$ is $\mathbb{Q}\Gamma_F$, because $\bar F$ is algebraically closed. By part 3 of that lemma, the residue field of $W$ is algebraic over $k$. The field $k$ is algebraically closed, so the residue field is $k$.

(2) By part 1, $(\bar F, \bar\nu)$ is a valued field of rank one, and it is algebraically closed. Proposition 7.3.18 gives the claims.

(3) A Cauchy sequence of $\hat F'$ has a limit in the complete field $\Omega'$, and the limit lies in $\hat F'$, because $\hat F'$ is closed. So $\hat F'$ is complete. The field $F$ is dense in its closure $\hat F'$, and the valuation of $\Omega'$ restricts to $\nu$ on $F$. So $\hat F'$ is a completion of $(F, \nu)$. The completion is unique up to an isomorphism of valued fields over $F$ (Definition 7.1.1). A field isomorphism $\hat F' \to \hat F$ maps $\hat F'^p$ onto $\hat F^p$, so $[\hat F' : \hat F'^p] = [\hat F : \hat F^p] = p^d$.

(4) The field $\Omega'$ is algebraically closed, so $A'$ is algebraically closed. It is algebraic over $\hat F'$, so it is an algebraic closure of $\hat F'$. The field $\hat F'$ is complete of rank one, so it is henselian by (F2), and $\nu$ has exactly one extension from $\hat F'$ to $A'$ (Section 3.45, fact (b)). So the valuation of $A'$ is the extension of $\nu$. Each element of $\bar F$ is algebraic over $F \subseteq \hat F'$, so $\bar F \subseteq A'$. Since $\bar F$ is dense in $\Omega'$, the larger field $A'$ is dense in $\Omega'$ (Lemma 3.45.5, part 3). The field $\Omega'$ is complete, so it is a completion of $A'$. Section 7.2 fixes some algebraic closure of $\hat F$ with the extension of $\nu$ and takes its completion. By part 3 we may identify $\hat F$ with $\hat F'$, and then $A'$ and $\Omega'$ are such a choice. The results of Sections 7.2 and 7.3 hold for each choice, so they hold inside $\Omega'$. $\square$

Part 4 shows that the field $\Omega$ of Section 7.2 can be built from any $\bar F$ and $W$ as in the proposition. In Lean the field $\Omega'$ is the completion of $\bar F$, and part 4 explains why Theorem 7.3.12 may be applied there.

**Definition 7.3.20 (an analytic completion).** Let $(F, \nu)$ be in the Setting, with the valuation ring $\mathcal{O}_F$. An *analytic completion* of $F$ is a complete valued field $(L, w)$ of rank one with a field embedding $\iota \colon F \to L$ such that the valuation $w \circ \iota$ of $F$ has the valuation ring $\mathcal{O}_F$, the field $\iota(F)$ is dense in $L$, and $[L : L^p] = p^{m+1}$.

Status: a definition, new in this text. It is the form of the condition $d = m + 1$ that only uses the valuation ring of $\nu$.

Lean: `Singularity.T3Assembly.IsAnalyticCompletion p r V` with $r = m$ (on `main`, tamnd/singularity-lean#720), as in Definition 7.9.4, part 2. Lean asks that $w \circ \iota$ is equivalent to the valuation of $V$, which is the condition on the valuation ring.

**Proposition 7.3.21 (the analytic completion and $d$).** Let $(F, \nu)$ be in the Setting. Then $F$ has an analytic completion if and only if $d = m + 1$. So $F$ has no analytic completion if and only if $d \le m$.

Status: elementary, from Lemma 7.3.17, part 4, the uniqueness of the completion and Lemma 7.2.3. New in this text, with no check by a second person.

Lean: box B3a of tamnd/singularity-lean#673. The direction that the proof of Theorem 7.3.22 uses, from $d = m + 1$ to an analytic completion, is `Singularity.T3HRSmall.le_of_not_isAnalyticCompletion` (tamnd/singularity-lean#945). No named hypothesis. It states the contrapositive: if `IsAnalyticCompletion p r V` is false, then $d \le m$. The other direction is not in Lean.

*Proof.* Let $d = m + 1$. Then $(\hat F, \nu)$ with the inclusion of $F$ is an analytic completion of $F$. Conversely, let $(L, w)$ with $\iota$ be an analytic completion. The valuations $\nu$ and $w \circ \iota$ of $F$ have the same valuation ring $\mathcal{O}_F$. So for $a, b \in F^\times$ we have $\nu(a) \le \nu(b)$ if and only if $b/a \in \mathcal{O}_F$, if and only if $w(\iota a) \le w(\iota b)$. So $\psi(\nu(a)) = w(\iota a)$ defines a strictly increasing homomorphism $\psi \colon \Gamma_F \to \mathbb{R}$. By Lemma 7.3.17, part 4, there is $c > 0$ with $w \circ \iota = c\nu$. Then $(L, c^{-1}w)$ is a complete valued field of rank one, $c^{-1}w \circ \iota = \nu$, and $\iota(F)$ is dense in it. So it is a completion of $(F, \nu)$. By the uniqueness of the completion (Definition 7.1.1), $L$ is isomorphic to $\hat F$ as a field. So $p^{m+1} = [L : L^p] = [\hat F : \hat F^p] = p^d$, and $d = m + 1$. The last claim follows, because $d \le m + 1$ by Lemma 7.2.3. $\square$

**Theorem 7.3.22 (the case $d \le m$ inside an algebraic closure).** Let $(F, \nu)$ be in the Setting with $d \le m$, that is, $F$ has no analytic completion (Proposition 7.3.21). Let $\bar F$, $W$ and $\bar\nu$ be as in Proposition 7.3.19. The field $\bar F$ is algebraically closed, so it is henselian, and $h_{\bar F}(E)$ denotes the henselization of a subfield $E$ inside $\bar F$ (Lemma 3.52.1). Then there are $x \in F^m$ with values that are linearly independent over $\mathbb{Q}$ and $t' \in F$ such that

$$F \subseteq h_{\bar F}(k(x, t')).$$

So HR($F$) holds, with the henselization of $k(x, t')$ taken inside $\bar F$.

Status: a claim with a written proof, from Theorem 7.3.12 and Proposition 7.3.19. New in this text, with no check by a second person. No outside expert has read it.

Lean: box B6d of tamnd/singularity-lean#673, in the module `T3HRSmall` (tamnd/singularity-lean#945). There `Singularity.T3HRSmall.hasRationalHenselianSubfield_of_not_isAnalyticCompletion` proves the theorem from `Singularity.T3CaseDAtMostM.caseDAtMostM` (tamnd/singularity-lean#882), applied in $\Omega'$, and `Singularity.T3HRSmall.hrSmall` proves the named hypothesis `Singularity.T3Assembly.HRSmall p r` from it. Steps 2 and 3 of the proof are `Singularity.T4HenselianRational.mem_henselization_of_isSeparable` (on `main`). The only named hypothesis is `CompletionIsAlgClosed`, which is Proposition 7.3.18, and `Singularity.T3CompletionAlgClosed.hrSmall_holds` (tamnd/singularity-lean#997) removes it. `Singularity.T3Main.hasRationalHenselianSubfield_of_not_isAnalyticCompletion_holds` (tamnd/singularity-lean#2994) is the theorem with it supplied, with no named hypothesis. Box B6c of tamnd/singularity-lean#673, the comparison of the henselizations in $\bar F$ and in $\Omega'$, is not needed.

The idea. Theorem 7.3.12 gives $x$ and $t'$ with two properties: $F$ is finite and separable over $R = k(x, t')$, and $R$ is dense in $F$. Both properties concern only the field $F$ and the valuation $\nu$, so they do not depend on the field in which the proof runs. An element $y \in F$ outside $h_{\bar F}(R)$ would have a conjugate $y' \ne y$ over $h_{\bar F}(R)$. An element $r \in R$ closer to $y$ than $y'$ is would also be that close to $y'$, because the conjugation keeps the valuation and fixes $r$. This is impossible.

*Proof.* Step 1: two facts from Theorem 7.3.12. By Proposition 7.3.19, part 4, we may run Theorem 7.3.12 and its proof inside $\Omega'$. Theorem 7.3.12 gives $x \in F^m$ with values that are linearly independent over $\mathbb{Q}$, and $t' \in F$, such that $F$ is finite and separable over $R = k(x, t')$ and $R$ is dense in $F$. The density means: for each $y \in F$ and each real number $N$ there is $r \in R$ with $\nu(y - r) > N$ (Lemma 3.45.5, part 4). This is a statement on elements of $F$ and on $\nu$ only. The valuation of $\Omega'$ and the valuation $\bar\nu$ of $\bar F$ both extend $\nu$, so the statement holds in $\bar F$ with $\bar\nu$.

Step 2: the henselization in $\bar F$. Put $H = h_{\bar F}(R)$. By Lemma 3.52.1, part 1, $H$ is henselian. The field $\bar F$ is algebraic over $F$, and $F$ is finite over $R \subseteq H$, so $\bar F$ is algebraic over $H$. So the valuation of $H$ has exactly one extension to $\bar F$ (Section 3.45, fact (b)). Let $\tau$ be an automorphism of $\bar F$ over $H$. Then $\bar\nu \circ \tau$ is a valuation of $\bar F$ with real values that extends the valuation of $H$. Its valuation ring $\tau^{-1}(W)$ lies over the valuation ring of $H$, so it is $W$ by the uniqueness of the extension. By Lemma 7.3.17, part 1, a valuation with real values that has the ring $W$ and extends $\nu$ is unique, so $\bar\nu \circ \tau = \bar\nu$.

Step 3: $F \subseteq H$. Let $y \in F$. It is separable algebraic over $R$, so it is separable algebraic over $H$. Assume that $y \notin H$. Then the minimal polynomial of $y$ over $H$ has a degree at least $2$ and distinct roots, so it has a root $y' \ne y$ in $\bar F$. The isomorphism $H(y) \to H(y')$ over $H$ that maps $y$ to $y'$ extends to an embedding $\tau \colon \bar F \to \bar F$ [Lan02, Chapter V, Theorem 2.8]. It is onto, because $\bar F$ is algebraic over $H$, so $\tau$ is an automorphism of $\bar F$ over $H$. Put $\delta = \bar\nu(y - y')$, a real number. By Step 1 there is $r \in R$ with $\nu(y - r) > \delta$. The map $\tau$ fixes $r$, because $R \subseteq H$. By Step 2, $\bar\nu(y' - r) = \bar\nu(\tau(y - r)) = \bar\nu(y - r) > \delta$. So $\bar\nu(y - y') \ge \min(\bar\nu(y - r), \bar\nu(r - y')) > \delta$, which is false. Hence $y \in H$, and $F \subseteq H$.

Step 4: HR($F$). The field $H$ with the inclusion of $R$ is a henselization of $R$ (Lemma 3.52.1). The valuations of $F$ and $H$ are both restrictions of $\bar\nu$, so the inclusion $F \subseteq H$ is an embedding of $F$ in $R^h$ over $R$ that respects the valuations. The values of $x_1, \dots, x_m$ are linearly independent over $\mathbb{Q}$. This is HR($F$) in the sense of Definition 7.1.1, part 4. $\square$

Steps 3 and 4 repeat the proof of Lemma 3.45.11 inside $\bar F$ in place of $\hat F$. The theorem does not use that $F$ is wild. The proof takes from $\Omega'$ only the density of $R$ in $F$; the separability of $F$ over $R$ is algebra. It does not compare $H$ with the henselization of $R$ inside $\Omega'$.

### Exercises

1. Let $G$ be a finite group that acts on a field $L$ by automorphisms and fixes a subfield $K_0$, and let $k \subseteq K_0$ be infinite. Let $t, a \in L$ and $H = \mathrm{Stab}_G(t) \cap \mathrm{Stab}_G(a)$. Show without valuations that at most $|G| - |H|$ values $\lambda \in k$ have $\mathrm{Stab}_G(a + \lambda t) \ne H$. Hint: Step 0 of the proof of Lemma 7.3.1; each $\sigma \notin H$ is a witness for at most one $\lambda$.
2. In Lemma 7.3.1, show that an $f$ with $f(t, a) = 0$ and $\frac{\partial f}{\partial Y}(t, a) \ne 0$ exists if and only if $a$ is separable algebraic over $K_0(t)$. Hint: in one direction clear the denominators of the minimal polynomial, as in Step 0 of the proof of Theorem 7.3.4; in the other, $f(t, Y)$ is a nonzero polynomial over $K_0(t)$ with the simple root $a$, and the minimal polynomial divides it.
3. In Example 7.3.2, replace $a$ by $a = (c + x)s$. Show that $f = Y - cT - T^3$ works, that no $\lambda \in k$ is bad, and that $\lambda = -c$ still satisfies the inequality of Step 2. So Step 2 gives a necessary condition only. Hint: $\sigma(a + \lambda t) - (a + \lambda t) = -2(c + x + \lambda)s$, and $c_{10}/c_{01} = -c - 3x$.
4. Let $p \ne 2$ and $K = k(x)$ with the valuation $\nu(x) = 1$. Show that $1 + x$ has a square root $w \in K^h$ with residue $1$. Show that an automorphism of $\tilde K$ over $K$ that maps $w$ to $-w$ exists, does not lie in $G$, and does not keep the valuation. So the converse in Lemma 7.3.3, part 1, needs the valuation. Hint: Hensel's lemma for $Y^2 - (1 + x)$ at the simple residue root $1$; compare $\nu(w - 1)$ and $\nu(-w - 1)$.
5. In Example 7.3.5, take $t = u$ and $a = u^2$. Show that no $\lambda_0$ exists when $p$ is odd, and that $\lambda_0 = 0$ when $p = 2$. Hint: $1, u, \dots, u^{p-1}$ is a basis of $F$ over $F^p(x)$.
6. In Lemma 7.3.6, part 2, take $r = u^p/(1 + u^p)$. Write down $f$, $h$ and $g$, and check by a direct expansion of $(X + Y)^{p+1}$ that $g^{[1]} = 1 + X^p$. Hint: $g(X) = X + X^{p+1} - X^p$; the binomial coefficients $\binom{p+1}{j}$ with $2 \le j \le p - 1$ are divisible by $p$.
7. Where does the proof of Lemma 7.3.9 break when $d = m + 1$? Show that no $m + 1$ elements of $\Gamma_F$ are linearly independent over $\mathbb{Q}$. Hint: the rational rank of $\Gamma_F$ is $m$.
8. Let $m = 2$ and $d = 1$. Let $(y_1, z_2, z_3)$ be a $p$-basis of $F$, and let $y_2 \in F$ with $\mathrm{d}y_2 = \alpha\,\mathrm{d}y_1 + \beta\,\mathrm{d}z_2 + \gamma\,\mathrm{d}z_3$. For $x = (y_1, y_2 + \lambda z_2)$ compute $\mathrm{d}x_1 \wedge \mathrm{d}x_2$ and $P(\lambda)$. Show that at most one $\lambda \in k$ fails to give a $p$-independent pair. Hint: $\mathrm{d}x_1 \wedge \mathrm{d}x_2 = (\beta + \lambda)\,\mathrm{d}y_1 \wedge \mathrm{d}z_2 + \gamma\,\mathrm{d}y_1 \wedge \mathrm{d}z_3$.
9. Use Corollary 7.3.15 to show that in Example 7.2.22 no $z \in F$ has $F \subseteq C_z$. Hint: $d = 2 > m$.

### What this section does not prove

- It does not prove HR($F$) when $d = m + 1$. That case needs (UP$_m$), which is proved in Theorem 7.14.1, part 2, a result of this project that no outside expert has read. The Lean form of (UP$_m$) is proved in Lean (tamnd/singularity-lean#1035). Section 7.4 treats it.
- It does not prove Target T3, local uniformization in characteristic $p$ in dimension 4 or more, or $\mathrm{Res}(p, 4)$.
- It does not remove the cited input of Proposition 3.50.7, and so of Theorem 3.47.2 in case (a), from M($F$) in Corollary 7.3.14. HR($F$) in Theorem 7.3.12 does not need it.
- It does not compute the finite set $\Lambda$ of Theorem 7.3.4 in general, and it gives no bound for its size in terms of $F$.
- It does not prove the converse direction, item 3 to item 1 of Corollary 7.3.15. That is Corollary 7.2.13 of Section 7.2.
- It does not restate Corollary 6.6.9 on the dense type or Examples 6.6.10 to 6.6.12.
- It does not check again the quoted facts (F1) to (F5), the first two claims of (F6), Lemmas 3.45.11, 3.52.1 and 3.58.3, or the facts on differentials in Lemma 3.55.5. It proves the last claim of (F6) (Proposition 7.3.18). Lemma 3.58.3 enters only through Lemma 7.3.6, part 2, which the proof of Theorem 7.3.12 does not use.
- It does not prove that the henselization of $k(x, t')$ inside $\bar F$ and inside $\Omega'$ agree. Theorem 7.3.22 does not need it.

### Status

- Lemma 7.3.3, Examples 7.3.2, 7.3.5 and 7.3.11, part 1 of Lemma 7.3.6, Lemma 7.3.17 and Propositions 7.3.18 and 7.3.21 are standard or elementary, with proofs. Definition 7.3.20 is a definition. Proposition 7.3.19 and Theorem 7.3.22 are claims with written proofs, new in this text. The other numbered statements are claims of this project with written proofs, taken from Sections 6.6 and 6.8. Theorem 7.3.12 is part 1 of Theorem 7.1.3.
- In their form in Chapter 6, the proofs of Lemmas 7.3.1, 7.3.3, 7.3.9 and 7.3.10, Theorem 7.3.4, Theorem 7.3.12 and Corollaries 7.3.13 and 7.3.14 had one line by line check inside the project by a reader who did not write them. The proof of Lemma 7.3.6, part 2, through Lemma 3.58.3 had no check by a second person in Chapter 6 either. Step 2 of the proof of Proposition 7.3.7 is new in this text.
- The text of this section, Examples 7.3.2, 7.3.5, 7.3.8 and 7.3.11, Remark 7.3.16, Lemma 7.3.6, part 1, Statements 7.3.17 to 7.3.22 and the exercises are new and had no check by a second person.
- We found no false step in the proofs of Chapter 6 that this section restates. Remark 7.3.16 lists the points where this text adds steps or separates dependences.
- M($F$) in Corollary 7.3.14 depends on Proposition 3.50.7, Theorem 3.47.2 in case (a) and Lemma 3.45.8.
- No outside expert has read this section. On `main`, Lean proves only the step in the value group of Lemma 7.3.9. In the Lean assembly on `main` (tamnd/singularity-lean#720), Theorem 7.3.12 is a named hypothesis, and Corollary 7.3.14 is proved from named hypotheses. Section 7.9 describes it. Later Lean work proves Lemmas 7.3.1, 7.3.3, 7.3.6, 7.3.9 and 7.3.10, Theorem 7.3.4 and Proposition 7.3.7, with no named hypothesis (tamnd/singularity-lean#754, tamnd/singularity-lean#796, tamnd/singularity-lean#817, tamnd/singularity-lean#818, tamnd/singularity-lean#824, tamnd/singularity-lean#836, tamnd/singularity-lean#843). It also proves Theorem 7.3.12 (tamnd/singularity-lean#882) and Corollary 7.3.13 (tamnd/singularity-lean#908), with no named hypothesis, for a complete algebraically closed $\Omega$. The bridge to the named hypothesis `HRSmall` of the assembly, Statements 7.3.17 to 7.3.22, is the boxes B3a, B6a, B6b and B6d of tamnd/singularity-lean#673. It is in Lean (tamnd/singularity-lean#945), with Proposition 7.3.18 as the named hypothesis `CompletionIsAlgClosed`. So `HRSmall` is proved in Lean up to this named hypothesis. Lemma 7.3.6, part 1, and Step 2 of Proposition 7.3.7 in the form here are not in Lean.

### Notes and references

Theorem 7.3.4 is a primitive element theorem in which a compact group takes the place of a finite Galois group. The classical proof for a finite group is in [Lan02, Chapter V, Section 4]. The compactness argument of Lemma 7.3.1 and the use of the closure $C_x$ are, as far as we know, new in this form. We did not search the literature in full, so this does not show that they are new. Lemma 7.3.6, part 2, is a consequence of Kaplansky's lemma [Kap42] in the form of Lemma 3.58.3. The earlier proof of Proposition 7.3.7 in Chapter 6 used Kaplansky's construction of a pCs for an immediate transcendental element in the form of Lemma 3.58.4 [KV]. Part 1 of Lemma 7.3.6, with the logarithmic derivative, replaces both in the proof here. Proposition 7.3.18 is a standard fact [Kuh-book]; the proof by approximation of roots is the usual one.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: through Lemma 3.58.3, in Lemma 7.3.6, part 2, and through Lemma 3.58.4 in the proof of Proposition 6.6.5.
- [KV] F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014), arXiv 1304.0200. Used: through Definition 3.58.2 and Lemma 3.58.4, in the proof of Proposition 6.6.5 that Proposition 7.3.7 replaces.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions, henselizations and algebraic closures, through (F1), (F2), (F4) and (F6). Lemma 7.3.17 and Proposition 7.3.18 are standard facts from it, with proofs here.
- [Lan02] S. Lang, Algebra, revised third edition, Springer, 2002. Used: Chapter V, Theorem 2.8 (extension of embeddings into an algebraic closure) in Theorems 7.3.4 and 7.3.22, Chapter V, Section 4 (the primitive element theorem) in Theorem 7.3.4, and Chapter VI, Section 14 (the Krull topology) in the setting of this section.
- [Mat] H. Matsumura, Commutative Ring Theory. Used: Section 26 ($p$-bases), through (F3).
- [Har] R. Hartshorne, Algebraic Geometry. Used: Chapter II, Theorem 8.6A, through Lemma 3.55.5, in Lemma 7.3.10.
