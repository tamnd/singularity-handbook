---
title: The layered repair of Abhyankar valuations without condition (C)
nodes: [SG000000BV, SG0000001J, SG0000001E]
sources: [KK05, Cut20, Har]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The layered repair of Abhyankar valuations without condition (C)

Section 12.57 leaves Problem 12.57.19 open. There $v$ is an Abhyankar valuation of rank 3 or 4 that fails (C), and the coarsening $w$ has a local ring of dimension $d = 1$ on the input. Proposition 12.57.15 shows that every method through punctual local uniformization fails in the open cases. So a solution must work on projective models and must never ask for $\mathrm{PLU}$ at a model. In this section we give such a method. The valuation $v$ has a chain of coarsenings $v_1, v_2, \dots, v_h = v$, and $w$ is one of them, say $w = v_e$. Theorems 12.18.61, 12.18.66 and 12.18.102 repair a valuation $\nu$ at its center when the center of its finest proper coarsening is good. We read their proofs and show that the center they build is good in the same sense: it has the form of Knaf and Kuhlmann for $\nu$, and its residue field is the residue field of $\nu$. This is the hypothesis of Theorem 12.18.102 for the next layer. So we can repair $v_{e+1}$, then $v_{e+2}$, and so on up to $v$. Each step changes the model only over the closure of the center of $v_{e+1}$, and this closed set lies over the point $s$. So the result passes to the input. The first step needs a condition on the fixed ring $R_w$, and when $d = 1$ this condition always holds. So the case $d = 1$ is closed in every rank.

The results are these.

1. *KK form for each layer.* We define the KK form of a local ring for any valuation $\nu$, with the condition that the residue field is $\kappa_\nu$ (Definition 12.61.1). The centers that the proofs of Theorems 12.18.61, 12.18.66 and 12.18.102 build have this form (Lemma 12.61.4). The proof corrects the sources of the étale element $u$.
2. *Two lemmas on models.* If the center of $v_{i-1}$ has KK form, then the centers of $v_{i-1}$ and $v_i$ are different (Lemma 12.61.2). A modification of $\bar M$ that is an isomorphism off a closed set over $s$ gives $\mathrm{LU}^{\rm rel}(v, Y)$ (Lemma 12.61.3). Neither lemma uses that the morphism $j$ of Proposition 12.47.7 is injective, and Lemma 12.61.3 does not use properness.
3. *The layered repair.* Let $k$ be algebraically closed. Then $\mathrm{LU}^{\rm rel}(v, Y)$ holds, with a center of KK form, when $d = 1$, or when (H$_w$) holds and $e = 1$, or when (H$^+_w$) holds and $e \ge 2$ (Theorem 12.61.5). This is given Theorems 12.18.61, 12.18.66 and 12.18.102, each of which has one internal referee.
4. *Consequences.* The case $d = 1$ is closed in every rank over an algebraically closed field. This solves Problem 12.57.19 there, and Problem 12.47.18, part 2. It also solves Problem 12.47.18, part 3, under (H$_w$) or (H$^+_w$). Theorem 12.61.5 contains Theorem 12.47.11 only when $\eta' = w$ (Corollary 12.61.6).
5. *Examples.* Four inputs with a singular center of $v$ (Examples 12.61.9 to 12.61.12). Two of them are not monomial in common coordinates. Two of them have $d = 2$.
6. *Every field.* A modest generalization of Corollary 12.55.3 to every affine model, every transcendence degree and every ground field (Theorem 12.61.13). The theorem of Cutkosky holds in every rank (Remark 12.61.14). A known obstruction is an instance of Proposition 12.53.11, part 4 (Remark 12.61.15).
7. *Status.* Remark 12.61.16 gives the exact status of the problem after this section.

The external inputs are Theorems 12.18.61, 12.18.66 and 12.18.102, through their proofs, and so [KK05] through Lemma 12.18.54. Theorem 12.61.13 uses [Cut20, Theorems 1.1 and 1.3] through Theorem 12.55.2 and directly. We also use [Har] once. No proof uses [CJS20]. The results come from a research note of this project and a referee report on it. The handbook contains only what the referee accepts, with the referee's fixes. The corrections are listed in the Status.

### Conventions

We keep the Conventions of Sections 12.38, 12.47 and 12.57. So $X$ is an integral regular quasi-projective 4-fold over $k$ with function field $K$, $s \in X$ is a closed point, $A = \mathcal{O}_{X, s}$ with maximal ideal $\mathfrak{m}$, and $X_s = \operatorname{Spec} A$. Inputs $(X, I, s, f \colon Y \to X_s)$, the open set $Y^* = f^{-1}(X_s^*)$ and $\mathrm{LU}^{\rm rel}(v, Y)$ are as in Section 12.38. The set $X_s^*$ does not contain $s$. An admissible blowup of an input, that is, a blowup of a coherent ideal $\mathcal{K}$ with $V(\mathcal{K}) \subseteq f^{-1}(s)$, is again an input. Except in Theorem 12.61.13 and the remarks after it, $k$ is algebraically closed.

Let $v$ be an Abhyankar valuation of $K/k$ centered at $s$ that fails (C), with $\kappa_v = k$, that is, with $\operatorname{rr}(v) = 4$. By Lemma 12.38.2 these valuations decide whether an input is good. We write $h$ for the rank of $v$, as in Section 12.18. Section 12.57 writes $r$. For $i = 1, \dots, h$ let $v_i$ be the coarsening of $v$ of rank $i$, as $\nu_i$ in the Setting before Lemma 12.18.93. So $v_h = v$. Each $v_i$ is an Abhyankar valuation of $K/k$ (Lemma 12.18.93, part 1). Its coarsenings are $v_1, \dots, v_i$, and its finest proper coarsening is $v_{i-1}$.

The coarsening $w$ of Section 12.47 is one of the $v_i$. We let $e$ be the index with $w = v_e$. The research note and its referee report call this index $\ell$. We write $e$, because $\ell$ is the layer index of Definition 12.57.9, which is defined only for $d = 1$. Every coarsening finer than $w$ is centered at $s$, so $v_i$ is centered at $s$ exactly when $i > e$. If $d = 1$, then $R_w = \mathcal{O}_w$ (Lemma 12.57.1, part 1), so $w$ has rank 1 and $e = 1$.

For an input $Y$ we keep $y_w$, $R_w$, $d = \dim R_w$ and $Y_1$ from Section 12.47. We keep $\bar M$, the open set $V \subseteq \bar M$, the morphism $j \colon Y_1 \to V$ and $\bar x = j(c_{Y_1}(v))$ from Proposition 12.47.7. We also keep the affine open set $U = \operatorname{Spec} C$ of $X$ from its proof, with $s \in U$. So $V$ maps to $U$, and $Y_1 = V \times_U X_s$. Conditions (H$_w$) and (H$^+_w$) are those of Theorems 12.47.10 and 12.47.11, read at $R_w$. For a valuation $\mu$ of $K/k$ and a normal projective model $M$ we write $c_M(\mu)$ for the center and $Z_M(\mu)$ for its closure, as in Section 12.18. The letter $Z$ already names the closed set of Definition 12.32.20, so we write $\mathcal{Z}$ for other closed sets. For a valuation $\mu$ we write $\kappa_\mu$ for its residue field, which Section 12.18 writes $\kappa(\mu)$, and $\operatorname{res}_\mu \colon \mathcal{O}_\mu \to \kappa_\mu$ for the residue map.

### KK form for each layer

The KK form of Section 12.47 asks that the center of $v$ is regular and that $v$ is monomial in a regular system of parameters. For the layers $v_i$ with $i < h$ we need one more condition, on the residue field. Theorem 12.18.102 uses this condition twice, and for $h \ge 3$ it is not known to follow from the other two (the remark after Theorem 12.18.102).

**Definition 12.61.1 (KK form for a valuation).** Let $\mu$ be a valuation of $K/k$, let $M$ be an integral scheme with function field $K$ on which $\mu$ has a center $x = c_M(\mu)$, and put $S = \mathcal{O}_{M, x}$. We say that $S$ has *KK form for $\mu$* if:

1. $S$ is regular of dimension $\operatorname{rr}(\mu)$;
2. $S$ has a regular system of parameters whose values under $\mu$ form a $\mathbb{Z}$-basis of $\mu K$;
3. the inclusion $\kappa(x) \subseteq \kappa_\mu$ is an equality.

Status: definition.

Lean: none.

Condition (H$^+_{\eta'}$) of Theorem 12.18.102 says that $\mathcal{O}_{M, x_{\eta'}}$ has KK form for $\eta'$. Condition (H$^+_w$) of Theorem 12.47.11 says that $R_w$ has KK form for $w$. If $\mu$ has rank 1, then parts 1 and 2 imply part 3 by Lemma 12.18.65, part 2, so (H$_w$) and (H$^+_w$) agree when $e = 1$. For $\mu = v$ the definition agrees with the KK form of Section 12.47: there $\operatorname{rr}(v) = 4$, and part 3 holds by itself, because $k \subseteq \kappa(x) \subseteq \kappa_v = k$.

### Two lemmas on models

The first lemma says that a good center of one layer is never the center of the next layer. We need it to apply Theorem 12.18.102, which asks that the center of $\eta'$ is not the center of $\nu$.

**Lemma 12.61.2 (dimension separation).** Let $\nu$ be an Abhyankar valuation of $K/k$ of rank $h \ge 2$, with the coarsenings $\nu_1, \dots, \nu_h = \nu$ of the Setting before Lemma 12.18.93, and let $n = \operatorname{trdeg}_k K$. Let $M$ be a normal projective model, let $2 \le i \le h$, put $R = \mathcal{O}_{M, c_M(\nu_i)}$, and put $P' = \mathfrak{m}_{\nu_{i-1}} \cap R$. Assume that $\mathcal{O}_{M, c_M(\nu_{i-1})}$ has dimension $\operatorname{rr}(\nu_{i-1})$, for example because it has KK form for $\nu_{i-1}$. Then $P' \ne \mathfrak{m}_R$, and $c_M(\nu_{i-1}) \ne c_M(\nu_i)$.

Status: proved here, given Proposition 12.18.8, Lemma 12.18.93 and [Har, Chapter II, Exercise 3.20].

Lean: none.

*Proof.* By Proposition 12.18.8, $R_{P'}$ is the local ring of $M$ at $c_M(\nu_{i-1})$, so $\dim R_{P'} = \operatorname{rr}(\nu_{i-1})$. The scheme $M$ is integral of finite type over $k$ and of dimension $n$, so $\dim R = n - \operatorname{trdeg}_k \kappa(R)$ [Har, Chapter II, Exercise 3.20]. The field $\kappa(R)$ lies in $\kappa_{\nu_i}$. The valuation $\nu_i$ is an Abhyankar valuation (Lemma 12.18.93, part 1), so $\operatorname{trdeg}_k \kappa_{\nu_i} = n - \operatorname{rr}(\nu_i)$. So $\dim R \ge \operatorname{rr}(\nu_i)$. The value group of $\nu_i$ is $\Gamma / \Gamma_i$, of rational rank $r_1 + \dots + r_i$, and $r_i \ge 1$ (Lemma 12.18.93, part 2). So $\operatorname{rr}(\nu_i) > \operatorname{rr}(\nu_{i-1})$, and $\dim R > \dim R_{P'}$. So $P' \ne \mathfrak{m}_R$. The two centers have the local rings $R_{P'}$ and $R$, so they are different. $\square$

The second lemma is Proposition 12.47.7, part 3, with the point $\bar x$ replaced by a closed set over $s$. It shows that $\mathrm{LU}^{\rm rel}(v, Y)$ needs less than $\mathrm{LU}^{\rm iso}(v; \bar M)$: a modification of $\bar M$ that is an isomorphism off a closed set over $s$ is enough.

**Lemma 12.61.3 (transport from $\bar M$).** Let $v$ be centered at $s$ with $\kappa_v$ algebraic over $k$, and let $Y$ be an input. Let $\mathcal{Z} \subseteq \bar M$ be a closed set such that each point of $\mathcal{Z} \cap V$ maps to $s$ in $U$. Let $g \colon W \to \bar M$ be projective and birational, with $W$ a normal projective model, such that $g$ is an isomorphism over $\bar M \setminus \mathcal{Z}$ and $c_W(v)$ is a regular point. Then $\mathrm{LU}^{\rm rel}(v, Y)$ holds, with a morphism $M \to Y$ such that $\mathcal{O}_{M, c_M(v)} = \mathcal{O}_{W, c_W(v)}$.

Status: proved here, given the proof of Proposition 12.47.7, part 3, and Lemma 12.47.6, part 3.

Lean: none.

*Proof.* Put $W_V = g^{-1}(V)$ and $W_1 = W_V \times_V Y_1 = W_V \times_U X_s$. As in the proof of Proposition 12.47.7, part 3, $W_1$ is integral, the morphism $W_1 \to Y_1$ is projective and birational, and the projection $W_1 \to W_V$ preserves local rings. Its image is the set of the points of $W_V$ that map into $\operatorname{Spec} A \subseteq U$.

The morphism $W_V \to V$ is an isomorphism over $V \setminus \mathcal{Z}$. Its base change $W_1 \to Y_1$ is an isomorphism over $j^{-1}(V \setminus \mathcal{Z}) = Y_1 \setminus j^{-1}(\mathcal{Z})$. This equality holds for every map $j$, so we do not need that $j$ is injective. Let $y \in j^{-1}(\mathcal{Z})$. Then $j(y) \in \mathcal{Z} \cap V$ maps to $s$ in $U$. The two maps $Y_1 \to V \to U$ and $Y_1 \to X_s \to U$ agree, so $y$ maps to $s$ in $X_s$. So $j^{-1}(\mathcal{Z})$ lies in the closed fibre of $Y_1 \to X_s$, and $W_1 \to Y_1$ is an isomorphism over the preimage of $Y^*$.

The center $c_W(v)$ maps to $c_{\bar M}(v) = \bar x \in V$, and $\bar x$ maps to $s$ in $U$. So $c_W(v)$ is the image of a point $z \in W_1$ with $\mathcal{O}_{W_1, z} = \mathcal{O}_{W, c_W(v)}$. This ring is dominated by $\mathcal{O}_v$, so $z = c_{W_1}(v)$, and $z$ is a regular point. Lemma 12.47.6, part 3, applied to $W_1 \to Y_1$, gives $\mathrm{LU}^{\rm rel}(v, Y)$ with $M = W_1$. $\square$

### The residue field of the repaired center

Theorems 12.18.61, 12.18.66 and 12.18.102 state only $\mathrm{LU}^{\rm iso}$. Their proofs end in Proposition 12.18.58 or Proposition 12.18.98, which give a center that is regular, with a regular system of parameters whose values form a basis of the value group. No statement records the residue field of this center. We read it from the proofs. The point is the residue of the étale element $u$.

**Lemma 12.61.4 (the residue field of the repaired center).** Let $\nu$ be an Abhyankar valuation of $K/k$ of finite rank $h \ge 2$, and let $M$ be a normal projective model. Assume one of these:

- $h = 2$, and $M$ satisfies the hypothesis of Theorem 12.18.61;
- $h = 2$, and $M$ satisfies the hypotheses of Theorem 12.18.66;
- $M$ satisfies the hypotheses of Theorem 12.18.102.

Let $W$ be the model that the proof of that theorem builds. Then $\mathcal{O}_{W, c_W(\nu)}$ has KK form for $\nu$. In particular $\kappa(c_W(\nu)) = \kappa_\nu$.

Status: proved here, given the proofs of Theorems 12.18.61, 12.18.66 and 12.18.102, Propositions 12.18.58, 12.18.63, 12.18.98 and 12.18.100, Lemmas 12.18.38, 12.18.54 and 12.18.65, part 2. Each of the three theorems has one internal referee. The lemma reads their proofs, not their statements.

Lean: none.

*Proof.* Step 1 (the form of the center). Each of the three proofs ends with Proposition 12.18.58 (the last item of Steps 2 to 5 of the proof of Theorem 12.18.61, and Step 3 of the proof of Theorem 12.18.66) or Proposition 12.18.98 (Step 3 of the proof of Theorem 12.18.102), applied to data $y$, $T$ and $u$ on a model $W_0$. Put $F = k(y)$ and $E = F(T)$, let $\theta$ be the family of the residues of $y$, and let $\mu$ be the minimal polynomial of $u$ over $E$. Both propositions give $\mathcal{O}_{W, c_W(\nu)} = E'$, where $E' = D[u]_{\mathfrak{m}_\nu \cap D[u]}$ and $D = F[T']_{(T')}$. Here $T'$ is a regular system of parameters of $E'$ whose values form a $\mathbb{Z}$-basis of $\nu K$, and $\dim E' = \operatorname{rr}(\nu)$. So parts 1 and 2 of Definition 12.61.1 hold, and we must show part 3.

Step 2 (the residue field of $E'$). The ring $D$ contains the coefficients of $\mu$ (Step 2 of the proof of Proposition 12.18.58, and its replacement in the proof of Proposition 12.18.98). The polynomial $\mu$ is monic, so $u$ is integral over $D$. The elements $T'_k$ have positive values, so the map $D \to \kappa_\nu$ kills $(T') D$, and its image is the image of $F$, which is $k(\theta)$. So the image of $D[u]$ in $\kappa_\nu$ is $k(\theta)[\operatorname{res}_\nu u]$. The field $\kappa_\nu$ is finite over $k(\theta)$, so this ring is a field. So $\mathfrak{m}_\nu \cap D[u]$ is a maximal ideal, and
$$\kappa(E') = k(\theta)(\operatorname{res}_\nu u).$$
So part 3 holds as soon as $\operatorname{res}_\nu u$ generates $\kappa_\nu$ over $k(\theta)$. If $\kappa_\nu = k(\theta)$, there is nothing to show. In the three cases we now find the source of $u$ and its residue.

Step 3 (Theorem 12.18.61). The proof takes $u$ from Lemma 12.18.54, part 3, for $\nu$ itself. That proof chooses $\theta_0 \in \kappa_\nu$ as in the proof of Lemma 12.18.38, part 3: a primitive element of $\kappa_\nu / k(\theta)$ if the degree $f = [\kappa_\nu : k(\theta)]$ is larger than 1, and an element of $k$ if $f = 1$. The Chinese remainder theorem gives $u_0$ with $\operatorname{res}_\nu u_0 = \theta_0$, and $u = u_N = u_0 + T_1^N z$ with $z \in \mathcal{O}_\nu$ and $\nu(T_1) > 0$. So $\operatorname{res}_\nu u = \theta_0$, and it generates $\kappa_\nu$ over $k(\theta)$.

Step 4 (Theorem 12.18.66). The proof takes $u$ from Proposition 12.18.63, (c) implies (a). Let $B$, $B'$ and $\mathfrak{n}$ be as in its setting, and $A = R_P$ as in the theorem. Step 2 of the proof of Theorem 12.18.66 gives $A = B'_{\mathfrak{n}}$, and Lemma 12.18.65, part 2, gives $\kappa(A) = \kappa_\eta$. So $\kappa(\mathfrak{n}) = \kappa_\eta$. Step 1 of the proof of Proposition 12.18.63 applies Lemma 12.18.54 to the restriction of the residue valuation $\bar u$ to $\kappa(\mathfrak{n})$. Here this restriction is $\bar u$ itself, with the residue field $\kappa_\nu$. So Lemma 12.18.54, as in Step 3 above, gives $\vartheta \in \kappa_\eta$ whose residue $\theta_0$ generates $\kappa_\nu$ over $k(\theta)$. Step 1 then replaces $\vartheta$ by $\vartheta + c$ with $c \in k$, and the residue $\theta_0 + c$ still generates $\kappa_\nu$ over $k(\theta)$. Steps 2 and 4 of that proof show that the image of $u$ in $\kappa_\eta$ is $\vartheta$, because $u - u_0 \in (T_S) B' \subseteq \mathfrak{m}_\eta$. So $\operatorname{res}_\nu u = \theta_0 + c$.

Step 5 (Theorem 12.18.102). The proof takes $u$ from Proposition 12.18.100, (c) implies (a). Step 2 of the proof of Theorem 12.18.102 gives $A = B'_{\mathfrak{n}}$ for $A = R_{P'}$, and the last condition of (H$^+_{\eta'}$) gives $\kappa(A) = \kappa_{\eta'}$. So $\kappa(\mathfrak{n}) = \kappa_{\eta'}$, and Step 1 of the proof of Proposition 12.18.100 applies Lemma 12.18.54 to the residue valuation $\bar u'$ of $\kappa_{\eta'}$ itself, with the residue field $\kappa_\nu$. Step 2 gives $u - u_0 \in (T_G) B' \subseteq \mathfrak{m}_{\eta'}$. As in Step 4, $\operatorname{res}_\nu u = \theta_0 + c$ generates $\kappa_\nu$ over $k(\theta)$. $\square$

The equalities $\kappa(\mathfrak{n}) = \kappa_\eta$ and $\kappa(\mathfrak{n}) = \kappa_{\eta'}$ matter. Lemma 12.18.54, applied to a subfield of $\kappa_\eta$, gives an element whose residue generates only the residue field of the restricted valuation, which can be smaller than $\kappa_\nu$. The remark after Theorem 12.18.102 gets $\kappa(A) = \kappa_{\eta'}$ for $h \ge 3$ from the monomialization of Lemma 12.18.105, and Theorem 12.18.106 uses [CJS20] through it. Lemma 12.61.4 gets the residue field from the construction instead, so the chain of the next theorem does not use [CJS20].

### The layered repair

**Theorem 12.61.5 (the layered repair).** Let $k$ be algebraically closed. Let $v$ be an Abhyankar valuation of $K/k$ of rank $h \ge 2$, centered at $s$, that fails (C), with $\kappa_v = k$. Let $Y$ be an input, and let $e$ be the index with $w = v_e$. Assume one of these:

1. $d = 1$;
2. $e = 1$, and $R_w$ satisfies (H$_w$);
3. $e \ge 2$, and $R_w$ satisfies (H$^+_w$), that is, $R_w$ has KK form for $w$.

Then $\mathrm{LU}^{\rm rel}(v, Y)$ holds, and the local ring of the center can be taken of KK form. More precisely, there is a projective birational morphism $g \colon W \to \bar M$, with $W$ a normal projective model, that is an isomorphism over $\bar M \setminus Z_{\bar M}(v_{e+1})$, such that $\mathcal{O}_{W, c_W(v_i)}$ has KK form for $v_i$ for $i = e + 1, \dots, h$. Lemma 12.61.3 gives $M \to Y$ with $\mathcal{O}_{M, c_M(v)} = \mathcal{O}_{W, c_W(v)}$.

Status: proved here, given Theorems 12.18.61, 12.18.66 and 12.18.102, each of which has one internal referee and no outside reader, and given Lemma 12.61.4, which reads their proofs. Case 1 uses Theorem 12.18.61 and, for $h \ge 3$, Theorem 12.18.102. Case 2 uses Theorem 12.18.66 and, for $h \ge 3$, Theorem 12.18.102. Case 3 uses Theorem 12.18.102 only. The proof also uses Proposition 12.47.7, parts 1 and 2, Lemma 12.47.9, part 1, Lemma 12.57.1, part 1, Proposition 12.18.8, Lemma 12.18.93 and Lemmas 12.61.2 and 12.61.3. These theorems use [KK05] through Lemma 12.18.54. Nothing uses [CJS20].

Lean: none.

*Proof.* Step 0 (the model). The field $\kappa_v = k$ is algebraic over $k$, so Proposition 12.47.7 gives $\bar M$, $V$, $j$ and $\bar x$, and its proof gives $U$. We use part 1 of Proposition 12.47.7 only for the equality of local rings, and never that $j$ is injective. Put $M_e = \bar M$. For $i = e + 1, \dots, h$ we build normal projective models $M_i$ and projective birational morphisms $M_i \to M_{i-1}$ with:

- (a$_i$) $M_i \to M_{i-1}$ is an isomorphism over $M_{i-1} \setminus Z_{M_{i-1}}(v_i)$;
- (b$_i$) $\mathcal{O}_{M_i, c_{M_i}(v_i)}$ has KK form for $v_i$.

Step 1 (the layer $v_{e+1}$). Put $\nu = v_{e+1}$. It is an Abhyankar valuation of $K/k$ of rank $e + 1 \ge 2$, and its finest proper coarsening is $w$. Let $R = \mathcal{O}_{\bar M, c_{\bar M}(\nu)}$ and $P' = \mathfrak{m}_w \cap R$. By Proposition 12.18.8, $R_{P'}$ is the local ring of $\bar M$ at $c_{\bar M}(w)$, and this is $R_w$ by Lemma 12.47.9, part 1.

We show $P' \ne \mathfrak{m}_R$ without the injectivity of $j$. By Lemma 12.47.9, part 1, $c_{\bar M}(w) = j(y^1_w)$, where $y^1_w$ is the point of $Y_1$ over $y_w$. So $c_{\bar M}(w)$ maps to the center $\mathfrak{p}_w$ of $w$ in $U$, which is not $s$. The point $c_{\bar M}(\nu)$ is a generization of $\bar x$ (Proposition 12.18.8), and $V$ is open, so it lies in $V$. It maps to the center of $\nu$ on $U$, which is $s$, because $\nu$ is centered at $s$. So the two centers are different, and $P' \ne \mathfrak{m}_R$.

- Case 1. Here $e = 1$ (Conventions), so $\nu = v_2$ has rank 2 and $\eta = w$. We have $\operatorname{ht} P' = \dim R_w = d = 1$. Theorem 12.18.61 for $\nu$ on $\bar M$ gives $M_2$.
- Case 2. Here $\nu = v_2$ has rank 2 and $\eta = w$. The ring $A = R_{P'}$ of Theorem 12.18.66 is $R_w$, so (H$_\eta$) is (H$_w$), as in Lemma 12.47.9, part 3. Theorem 12.18.66 for $\nu$ on $\bar M$ gives $M_2$.
- Case 3. Here $\nu$ has rank $e + 1 \ge 3$ and $\eta' = w$. The ring $A = R_{P'}$ of Theorem 12.18.102 is $R_w$, so (H$^+_{\eta'}$) is (H$^+_w$). Theorem 12.18.102 for $\nu$ on $\bar M$ gives $M_{e+1}$.

In each case $M_{e+1} \to \bar M$ is an isomorphism over $\bar M \setminus Z_{\bar M}(v_{e+1})$, which is (a$_{e+1}$). Lemma 12.61.4 gives (b$_{e+1}$).

Step 2 (the layers $v_i$ with $i \ge e + 2$). Let $e + 2 \le i \le h$, and assume that $M_{i-1}$ satisfies (b$_{i-1}$). Apply Theorem 12.18.102 to $\nu = v_i$, of rank $i \ge 3$, on $M_{i-1}$. Here $\eta' = v_{i-1}$. Condition (H$^+_{\eta'}$) is (b$_{i-1}$). The condition $P' \ne \mathfrak{m}$ holds by Lemma 12.61.2, because the center of $v_{i-1}$ on $M_{i-1}$ has dimension $\operatorname{rr}(v_{i-1})$ by (b$_{i-1}$). The theorem gives $M_i$ with (a$_i$), and Lemma 12.61.4 gives (b$_i$).

The centers in this step need not be closed points. Theorem 12.18.102 allows this. Its Setting asks only that $K/k$ is a function field and $M$ a normal projective model. Lemmas 12.18.36 and 12.18.37, which its proof uses, hold for any local ring of $M$. Step 0 of its proof gives $\dim R_0 = \operatorname{rr}(\nu)$, because $\operatorname{trdeg}_k \kappa(x_0) = \operatorname{trdeg}_k \kappa_\nu$.

Step 3 (the support). Put $W = M_h$, let $g \colon W \to \bar M$ be the composite, let $g_i \colon M_i \to \bar M$ be the partial composites, and put $\mathcal{Z} = Z_{\bar M}(v_{e+1})$. We show by induction on $i$ that $g_i$ is an isomorphism over $\bar M \setminus \mathcal{Z}$. For $i = e + 1$ this is (a$_{e+1}$). Let $i \ge e + 2$. The morphism $g_{i-1}$ is closed and continuous, so it maps $Z_{M_{i-1}}(v_i)$ onto the closure of $g_{i-1}(c_{M_{i-1}}(v_i)) = c_{\bar M}(v_i)$, which is $Z_{\bar M}(v_i)$. The valuation $v_i$ is finer than $v_{e+1}$, so $c_{\bar M}(v_i)$ is a specialization of $c_{\bar M}(v_{e+1})$ (Proposition 12.18.8), and $Z_{\bar M}(v_i) \subseteq \mathcal{Z}$. So $g_{i-1}^{-1}(\bar M \setminus \mathcal{Z})$ does not meet $Z_{M_{i-1}}(v_i)$, and by (a$_i$) and the induction hypothesis $g_i$ is an isomorphism over $\bar M \setminus \mathcal{Z}$.

Each point of $\mathcal{Z} \cap V$ is a specialization of $c_{\bar M}(v_{e+1})$, which maps to $s$ in $U$ (Step 1). The point $s$ is closed in $U$, so each point of $\mathcal{Z} \cap V$ maps to $s$.

Step 4 (the transport). By (b$_h$), $\mathcal{O}_{W, c_W(v)}$ has KK form for $v$. So it is regular of dimension 4, it has a regular system of parameters whose values form a $\mathbb{Z}$-basis of $\Gamma$, and its residue field is $\kappa_v = k$. Lemma 12.61.3, with $\mathcal{Z}$ and $g$, gives $\mathrm{LU}^{\rm rel}(v, Y)$ with $\mathcal{O}_{M, c_M(v)} = \mathcal{O}_{W, c_W(v)}$. This ring has KK form. $\square$

The proof never asks for $\mathrm{PLU}$ at a model, and it never asks for the layer index $\ell$ of Definition 12.57.9. In case 1 the hypothesis on $R_w$ is automatic. In cases 2 and 3 it is a condition on the fixed ring $R_w$, which no admissible modification changes (Lemma 12.47.4).

**Corollary 12.61.6 (what the layered repair settles).** Let $k$ be algebraically closed, and let $v$ and $Y$ be as in Theorem 12.61.5, without its assumptions 1 to 3.

1. If $d = 1$, then $\mathrm{LU}^{\rm rel}(v, Y)$ holds, with a center of KK form, in every rank $h \ge 2$. The proof uses only Theorems 12.18.61 and 12.18.102. This solves Problem 12.57.19 over an algebraically closed field, in all three of its cases, and it solves Problem 12.47.18, part 2.
2. Let $h \ge 3$ and $d \ge 2$. If (H$_w$) holds and $e = 1$, or (H$^+_w$) holds and $e \ge 2$, then $\mathrm{LU}^{\rm rel}(v, Y)$ holds. So these cases of Problem 12.47.18, part 3, are solved.
3. Theorem 12.61.5 contains Theorem 12.47.10, part 2, except its étale form of the center, and Theorem 12.57.13, with a center of KK form. It contains Theorem 12.47.11 only when $\eta' = w$.

Status: proved here, given Theorem 12.61.5. Parts 1 and 2 are given Theorems 12.18.61, 12.18.66 and 12.18.102 (one internal referee each).

Lean: none.

*Proof.* Part 1 is case 1 of Theorem 12.61.5. Problem 12.57.19 asks for $\mathrm{LU}^{\rm rel}(v, Y)$ in some cases with $d = 1$ over an algebraically closed field. Problem 12.47.18, part 2, asks for the same cases over an algebraically closed field of characteristic $p > 0$. Part 2 is cases 2 and 3 of Theorem 12.61.5.

Part 3. In Theorem 12.47.10, part 2, $h = 2$ and $e = 1$, and its hypothesis (H$_w$) is case 2. Theorem 12.57.13 assumes $d = 1$, which is case 1. In Theorem 12.47.11, let $\eta' = w$. Then $e = h - 1 \ge 2$, and the hypothesis of Theorem 12.47.11 says that $R_w$ satisfies (H$^+_w$), which is case 3. Now let $\eta' \ne w$, so $\eta'$ is centered at $s$. Then Theorem 12.47.11 puts its hypothesis at the center of $\eta'$ on $Y_1$, while Theorem 12.61.5 puts it at $R_w$. Neither hypothesis implies the other, and Examples 12.61.9 to 12.61.11 satisfy the hypothesis of Theorem 12.61.5 and not that of Theorem 12.47.11. $\square$

Theorem 12.57.6 also falls under case 1, because $\operatorname{ht}\mathfrak{p}_w = 1$ gives $d = 1$. It says more: it gives the blowup form, and it does not need $\kappa_v = k$.

**Remark 12.61.7 (consistency with Proposition 12.57.15).** Let $d = 1$ and $\ell \ge 3$. Proposition 12.57.15 says that $\mathrm{PLU}(C)$ fails for $v$ at every affine model $C$ above $\bar x$. Theorem 12.61.5 still gives $\mathrm{LU}^{\rm rel}(v, Y)$. There is no contradiction.

1. The proof of Theorem 12.61.5 uses no $\mathrm{PLU}$. It uses $\mathrm{LU}^{\rm iso}$ for $v_{e+1}, \dots, v_h$, each on its own projective model.
2. Each change of model is an isomorphism off $Z_{\bar M}(v_{e+1})$, and this closed set can be larger than $Z_{\bar M}(v) = \{\bar x\}$. So the output need not be $\mathrm{LU}^{\rm iso}(v; \bar M)$. Lemma 12.61.3 shows that it is enough for $\mathrm{LU}^{\rm rel}(v, Y)$.
3. The output is $\mathrm{LU}^{\rm rel}(v, Y)$ with a center of KK form. It is not $\mathrm{PLU}$, and it is not the blowup form.

Status: proved here, given Proposition 12.57.15 and Theorem 12.61.5.

Lean: none.

**Remark 12.61.8 (what the layered repair does not reach).** Theorem 12.61.5 does not reach Problem 12.47.18, part 1 (rank 2, $d \ge 2$, (H$_w$) fails). In ranks 3 and 4 it does not reach the inputs with $d \ge 2$ for which the hypothesis of Theorem 12.61.5 fails, (H$_w$) when $e = 1$ and (H$^+_w$) when $e \ge 2$, and the hypothesis of Theorem 12.47.11 also fails. The reason is the first step. Theorems 12.18.61, 12.18.66 and 12.18.102 all start from the center of the coarsening, and for $v_{e+1}$ this center has the local ring $R_w$. The ring $R_w$ is fixed: every admissible modification keeps it (Lemma 12.47.4). By Proposition 12.47.13, a center of KK form for $v$ forces an étale structure on $R_w$. So these cases need a center of $v$ that is not of KK form, or a new idea at $R_w$.

Status: a summary, given Lemma 12.47.4 and Proposition 12.47.13.

Lean: none.

### Examples

The examples show the cases of Theorem 12.61.5 on explicit inputs whose center of $v$ is singular. They are illustrations only. In each of them we also repair the center by hand, so the examples do not depend on Theorem 12.61.5. We use one input for all four.

Setup for Examples 12.61.9 to 12.61.12.

- Let $k$ be algebraically closed, $X = \mathbb{A}^4_k$, $s$ the origin, $A = k[x_1, \dots, x_4]_{(x_1, \dots, x_4)}$, $I = (x_3, x_4)$ and $Y_0 = \operatorname{Bl}_I X_s$. This is an input (Example 12.38.23, last paragraph). On the chart with $u = x_4 / x_3$ the ring is $k[x_1, x_2, x_3, u]$, and $I \mathcal{O}_{Y_0} = (x_3)$ there.
- In each example $v$ is the monomial valuation of $K = k(x_1, x_2, x_3, u)$ in $x_1, x_2, x_3, u$, with the given values in a group with the lexicographic order. The four values are linearly independent over $\mathbb{Z}$, so $v$ has rational rank 4 and $\kappa_v = k$. The coarsening $v_i$ is read from the first $i$ coordinates. In each example $v(u) > 0$, so $c_{Y_0}(v)$ is the origin of the chart.
- Let $\mathcal{K} \subseteq \mathcal{O}_{Y_0}$ be the ideal generated by the section $T_0 x_2 - T_1 x_1$ of $\mathcal{O}(1)$, with $T_0 \mapsto x_3$ and $T_1 \mapsto x_4$, and by $x_1^2, x_2^2, x_3, x_4$. On the chart, $\mathcal{K} = (y_2, x_1^2, x_3)$ with $y_2 = x_2 - u x_1$. Its zero set is the fibre of $Y_0$ over $s$, so $Y = \operatorname{Bl}_{\mathcal{K}} Y_0$ is an input.
- In each example $y_2$ has the least value among $y_2$, $x_1^2$ and $x_3$. So $c_Y(v)$ lies on the chart where $y_2$ generates. Put $a = x_1^2 / y_2$ and $b = x_3 / y_2$. This chart is $k[x_1, y_2, a, b, u]$, and the map $k[X_1, Y_2, A, B, U] / (A Y_2 - X_1^2) \to K$ is injective: the source is a domain of dimension 4, and the image has transcendence degree 4. So the chart is an $A_1$ singularity times a plane.
- The chart is a hypersurface, and its singular locus is $V(x_1, y_2, a)$ in every characteristic. In characteristic 2 the Jacobian ideal is $(a, y_2, x_1^2)$, with the same radical. This locus has codimension 2, so the chart is normal by the criterion of Serre. It lies over $s$.
- On the chart $I \mathcal{O}_Y = (x_3) = (b y_2)$ is principal. So $Y_1 = Y$ near $c_Y(v)$, and $Y_1$ is singular at $c_{Y_1}(v)$, the origin.
- The repair by hand. The singular locus of $Y_1$ lies over $s$, because $Y_1 \cong Y_0$ over $Y^*$. Let $M$ be the blowup of $Y_1$ along its singular locus, with the reduced structure. Then $M \to Y_1$ is an isomorphism over the preimage of $Y^*$. Near $c_Y(v)$ the center of the blowup is $(x_1, y_2, a)$. If $M$ is regular at $c_M(v)$, then Lemma 12.47.6, part 3, gives $\mathrm{LU}^{\rm rel}(v, Y)$.

The chart relation and the singular locus were also checked by machine, by Gröbner bases over $\mathbb{F}_2$, $\mathbb{F}_3$ and $\mathbb{F}_5$ with sympy, in two independent scripts, one by the author of the note and one by its referee. The scripts also checked the values and determinants below. No proof depends on these checks.

**Example 12.61.9 (rank 3, $d = 1$, $\ell = 3$, not monomial in common coordinates).** Take the values
$$v(x_3) = (1, 0, 0), \quad v(x_1) = (0, 1, 0), \quad v(x_2) = (0, \sqrt 2, 0), \quad v(u) = (0, 0, 1)$$
in $\mathbb{Z} \oplus (\mathbb{Z} + \mathbb{Z}\sqrt 2) \oplus \mathbb{Z}$.

1. The data. We have $v(u x_1) = (0, 1, 1) < v(x_2)$, so $v(y_2) = (0, 1, 1)$, $v(a) = (0, 1, -1)$ and $v(b) = (1, -1, -1)$. The coarsening $v_1$ is positive on $x_3$ and $x_4$ only, so $w = v_1$, $e = 1$ and $\mathfrak{p}_w = (x_3, x_4)$, of height 2. On $Y$ only $b$ has a positive value under $v_1$, so $c_Y(w)$ is the prime $(b)$ and $d = 1$. The coarsening $v_2$ is positive on $x_1$, $y_2$, $a$ and $b$, and zero on $u$. So $c_{Y_1}(v_2)$ is the generic point of the $u$-line $V(x_1, y_2, a, b)$, which lies in the singular locus. So $c_{Y_1}(v_2) \ne c_{Y_1}(v)$, $\ell = 3$, and (H$^+_{v_2}$) fails at $c_{Y_1}(v_2)$.
2. The theorems. This is case 1 of Problem 12.57.19. Theorem 12.57.6 does not apply, because $\operatorname{ht}\mathfrak{p}_w = 2$. Theorem 12.57.13 does not apply, because $\ell = 3$. Theorem 12.47.11 does not apply, because (H$^+_{v_2}$) fails at the center of $\eta' = v_2$. Theorem 12.61.5 applies, by case 1.
3. The repair by hand. The element $a$ has the least value among $x_1$, $y_2$ and $a$, so $c_M(v)$ lies on the chart where $a$ generates. Put $p = x_1 / a$. Then $y_2 / a = p^2$, because $a y_2 = x_1^2$, and the chart is the polynomial ring $k[a, p, b, u]$. We have $x_1 = a p$, $y_2 = a p^2$, $x_3 = a b p^2$ and $x_2 = a p (p + u)$. So $v(p) = (0, 0, 1)$ and $v(p + u) = (0, \sqrt 2 - 1, 0)$. All of $a$, $p + u$, $b$ and $u$ have positive values, so $c_M(v)$ is the origin, with the regular system of parameters $a, p + u, b, u$. In the basis $(1,0,0), (0,1,0), (0,\sqrt 2,0), (0,0,1)$ their values have the coordinates $(0,1,0,-1)$, $(0,-1,1,0)$, $(1,-1,0,-1)$ and $(0,0,0,1)$, with determinant 1. So the center has KK form. The center of $v_2$ on $M$ is the prime $(a, b, p + u)$, with $v_2$-values $(0, 1)$, $(1, -1)$ and $(0, \sqrt 2 - 1)$, determinant $-1$, and residue field $k(u)$.
4. Not monomial in common coordinates. Let $\mathcal{O} = \mathcal{O}_{Y_0, c_{Y_0}(v)}$, a regular local ring with the parameters $x_1, x_2, x_3, u$. We claim: there is no regular system of parameters $z_1, \dots, z_4$ of $\mathcal{O}$ such that $v$ is the monomial valuation in $z$ and $\mathcal{K}\mathcal{O}$ is generated by monomials in $z$. Assume there is one.
   - Two of the $z_i$ lie in $\mathcal{K}$. The image of $\mathcal{K} = (y_2, x_1^2, x_3)$ in $\mathfrak{m}_{\mathcal{O}} / \mathfrak{m}_{\mathcal{O}}^2$ is spanned by the images of $x_2$ and $x_3$, so it has dimension 2. For an ideal generated by monomials in $z$, this image is spanned by the $z_i$ that lie in the ideal.
   - The values $v(z_i)$ are $v(x_1)$, $v(x_2)$, $v(x_3)$ and $v(u)$. The value semigroup $v(\mathcal{O} \setminus 0)$ is generated by the four values $v(x_1), v(x_2), v(x_3), v(u)$, and it is free on them. So these four values are exactly its irreducible elements, and every generating set contains them. The values $v(z_i)$ generate the same semigroup, so they are these four values.
   - Only $v(x_3)$ is the value of an element of $\mathcal{K}$. Let $f = y_2 F + x_1^2 G + x_3 H$ with $F, G, H \in \mathcal{O}$, and expand $f$ in $k[[x_1, x_2, x_3, u]]$. Distinct monomials have distinct values, so $v(f)$ is the value of the least monomial of $f$. If $v(f)$ is $v(x_1)$, $v(x_2)$ or $v(u)$, then that variable is a monomial of $f$, and all other monomials have larger values. The monomial $u$ never occurs, since $\mathcal{K} \subseteq (x_1, x_2, x_3)$. The monomial $x_1$ never occurs, since the linear part of $f$ is $c x_2$ plus a multiple of $x_3$, with $c = F(0)$. The monomial $x_2$ occurs only if $c \ne 0$. Then the monomial $u x_1$ occurs with the coefficient $-c$, because no other term of degree 2 contains it. But $v(u x_1) = (0, 1, 1) < v(x_2)$.
   
   The first two points give two elements of $\mathcal{K}$ with two different values among the four, and the third point allows only one. This contradiction proves the claim. The same argument works in the completion of $\mathcal{O}$.

Status: computed here by hand. The values, the chart relation, the singular locus and the determinant were also checked by machine. No proof depends on the checks.

Lean: none.

**Example 12.61.10 (rank 4, $e = 2$, $d = 2$, the center of $\eta'$ is the center of $v$).** Take the values
$$v(x_3) = e_1, \quad v(x_1) = e_2, \quad v(u) = e_3, \quad v(x_2) = e_3 + e_4$$
in $\mathbb{Z}^4$, where $e_1, \dots, e_4$ is the standard basis.

1. The coarsening $w$. The coarsening $v_1$ is positive on $x_3$ and $x_4 = u x_3$ only, so it is not centered at $s$. The coarsening $v_2$ is positive on $x_1$, $x_3$ and $x_4$, but $v_2(x_2) = 0$. So $v_2$ is not centered at $s$ either. The coarsening $v_3$ is positive on all four $x_i$. So $w = v_2$, $e = 2$, and $\mathfrak{p}_w = (x_1, x_3, x_4)$, of height 3.
2. (H$^+_w$) holds and $d = 2$. On the chart of $Y_0$ the center of $v_2$ is the prime $(x_1, x_3)$, so $R_w = k[x_1, x_2, x_3, u]_{(x_1, x_3)}$ and $d = 2$. This ring is not changed by $Y \to Y_0$, which is an isomorphism over $Y_0^*$. The parameters $x_1, x_3$ have the $v_2$-values $(0, 1)$ and $(1, 0)$, a $\mathbb{Z}$-basis of $v_2 K = \mathbb{Z}^2$. The valuation $v_2$ is the monomial valuation in $x_1, x_3$ over $k(x_2, u)$, so $\kappa_{v_2} = k(x_2, u)$, which is the residue field of $R_w$. So $R_w$ has KK form for $w$, and case 3 of Theorem 12.61.5 applies.
3. The data on $Y$. We have $v(u x_1) = (0, 1, 1, 0) > v(x_2)$, so $v(y_2) = (0, 0, 1, 1)$, $v(a) = (0, 2, -1, -1)$ and $v(b) = (1, 0, -1, -1)$. All five chart generators have positive values under $v_3$, so $c_{Y_1}(v_3) = c_{Y_1}(v)$. Here $\eta' = v_3$, so Theorem 12.47.11 does not apply.
4. The repair by hand. The element $y_2$ has the least value among $x_1$, $y_2$ and $a$. Put $p = x_1 / y_2$. Then $a / y_2 = p^2$, and the chart is the polynomial ring $k[y_2, p, b, u]$. The parameters $y_2, p, b, u$ have the values $(0, 0, 1, 1)$, $(0, 1, -1, -1)$, $(1, 0, -1, -1)$ and $(0, 0, 1, 0)$, with determinant 1. So the center of $v$ has KK form. On this chart $v_3$ is still positive on all four parameters, so $c_M(v_3) = c_M(v)$. On the model of Theorem 12.61.5 the two centers differ, by Lemma 12.61.2. So that model is not this blowup.

The research note and its referee report treat this example as a case with $d = 1$ and layer index 3. That is wrong, because $v_2(x_2) = 0$. The example is a case of Problem 12.47.18, part 3, that Theorem 12.61.5 solves and Theorem 12.47.11 does not.

Status: computed here by hand. The values, the chart relation and the determinant were also checked by machine. No proof depends on the checks.

Lean: none.

**Example 12.61.11 (rank 4, $e = 2$, $d = 2$, (H$^+_{v_3}$) fails).** Take the values
$$v(x_3) = e_1, \quad v(x_1) = e_2, \quad v(x_2) = e_3, \quad v(u) = e_4$$
in $\mathbb{Z}^4$.

1. As in Example 12.61.10, $v_2(x_2) = 0$, so $w = v_2$, $e = 2$, $\mathfrak{p}_w = (x_1, x_3, x_4)$, $R_w = k[x_1, x_2, x_3, u]_{(x_1, x_3)}$ and $d = 2$. The same argument shows that $R_w$ has KK form for $w$. So case 3 of Theorem 12.61.5 applies.
2. The data on $Y$. We have $v(u x_1) = e_2 + e_4 > e_3$, so $v(y_2) = e_3$, $v(a) = 2e_2 - e_3$ and $v(b) = e_1 - e_3$. The coarsening $v_3$ is positive on $x_1$, $y_2$, $a$ and $b$, and zero on $u$. So $c_{Y_1}(v_3)$ is the generic point of the $u$-line, which is singular. Here $\eta' = v_3$, the center of $\eta'$ is not the center of $v$, and (H$^+_{v_3}$) fails at it. So Theorem 12.47.11 does not apply.
3. The repair by hand. As in Example 12.61.10, the chart is $k[y_2, p, b, u]$ with $p = x_1 / y_2$. The parameters have the values $e_3$, $e_2 - e_3$, $e_1 - e_3$ and $e_4$, with determinant $-1$. Their layers are nested: $v_1$ is positive on $b$, $v_2$ on $p, b$, $v_3$ on $y_2, p, b$, and $v_4$ on all four. These are very good parameters in the sense of [Cut20, Definition 4.1]. On $M$ the center of $v_3$ is the prime $(y_2, p, b)$, with residue field $k(u)$, and it has KK form for $v_3$.

The research note and its referee report treat this example as a case with $d = 1$ and layer index 4. That is wrong for the same reason as in Example 12.61.10.

Status: computed here by hand. The values, the chart relation and the determinant were also checked by machine. No proof depends on the checks.

Lean: none.

**Example 12.61.12 (rank 3, $d = 1$, $\ell = 2$, not monomial in common coordinates).** Take the values
$$v(x_3) = (1, 0, 0), \quad v(x_1) = (0, \sqrt 2, 0), \quad v(u) = (0, 1, 0), \quad v(x_2) = (0, 1 + \sqrt 2, 1)$$
in $\mathbb{Z} \oplus (\mathbb{Z} + \mathbb{Z}\sqrt 2) \oplus \mathbb{Z}$.

1. The data. We have $v(u x_1) = (0, 1 + \sqrt 2, 0) < v(x_2)$, so $v(y_2) = (0, 1 + \sqrt 2, 0)$. This is less than $v(x_1^2) = (0, 2\sqrt 2, 0)$ and less than $v(x_3)$. Then $v(a) = (0, \sqrt 2 - 1, 0)$ and $v(b) = (1, -1 - \sqrt 2, 0)$. The coarsening $v_1$ is positive only on $b$, so $w = v_1$, $e = 1$, $\operatorname{ht}\mathfrak{p}_w = 2$ and $d = 1$. The coarsening $v_2$ is positive on all five chart generators, so $c_{Y_1}(v_2) = c_{Y_1}(v)$ and $\ell = 2$.
2. The theorems. Theorem 12.57.13 applies, and so does case 1 of Theorem 12.61.5. Theorem 12.47.11 does not apply, because the center of $\eta' = v_2$ is the center of $v$.
3. The repair by hand. The element $a$ has the least value among $x_1$, $y_2$ and $a$. Put $p = x_1 / a$, of value $(0, 1, 0)$. As in Example 12.61.9, the chart is $k[a, p, b, u]$, with $x_1 = a p$, $y_2 = a p^2$, $x_3 = a b p^2$ and $x_2 = a p (p + u)$. The parameters $a, p + u, b, u$ have the values $(0, \sqrt 2 - 1, 0)$, $(0, 1, 1)$, $(1, -1 - \sqrt 2, 0)$ and $(0, 1, 0)$, with determinant 1 in the basis of Example 12.61.9. So the center has KK form. The element $p + u = x_2 / x_1$ is a translate, not a monomial in the old coordinates.
4. Not monomial in common coordinates. The argument of Example 12.61.9, part 4, applies word for word. The four semigroup generators are $v(x_1)$, $v(u)$, $v(x_3)$ and $v(x_2)$. Only $v(x_3)$ is the value of an element of $\mathcal{K}$, because $c y_2$ brings in $u x_1$ with $v(u x_1) < v(x_2)$.

This example replaces the example B$'$ of the research note. There $y_2 = x_2 - x_1$, and the referee showed that $v$ and $\mathcal{K}$ are then monomial in the common coordinates $x_2, x_2 - x_1, x_3, u$. So B$'$ is toric, and we drop it.

Status: computed here by hand. The values, the chart relation and the determinant were also checked by machine. No proof depends on the checks.

Lean: none.

### Every field

Theorem 12.61.5 needs an algebraically closed field. Under condition (C) at a model, the field plays no role.

**Theorem 12.61.13 (punctual uniformization under (C) at a model).** Let $K_0$ be any field, let $F/K_0$ be a function field of transcendence degree $n$, and let $v$ be an Abhyankar valuation of $F/K_0$ of rank $h \ge 1$. Let $C$ be an affine model of $v$ over $K_0$ with center $\mathfrak{c}$, and assume that the coarsening $v_1$ of rank 1 is centered at $\mathfrak{c}$, that is, $\mathfrak{m}_{v_1} \cap C = \mathfrak{c}$. Then $\mathrm{PLU}(C)$ holds for $v$.

Status: proved here, given Theorem 12.55.2, [Cut20, Theorems 1.1 and 1.3], [KK05, Corollary 2.2], and the proof of Theorem 12.57.4 with Lemmas 12.49.2, 12.53.1, 12.53.3, 12.53.4, 13.5.1, 13.5.2 and 14.13.5, Proposition 13.3.7 and (D1). The referee of the research note checked that these lemmas hold over any field and at any affine model.

Lean: none.

The hypothesis is condition (C) at the model $C$: if $v_1$ is centered at $\mathfrak{c}$, then so is every finer coarsening (Section 12.57, Exercise 1). The theorem is a modest generalization of Corollary 12.55.3, part 1. That corollary is the case $C = B_0$ and $n = 4$. The theorem allows any affine model, any transcendence degree and any ground field, and it replaces the split by the transcendence degree of the residue field $L$ in the proof of Theorem 12.57.4 by one citation of [Cut20].

*Proof.* If $h = 1$, then $v = v_1$, and Theorem 12.55.2 gives $\mathrm{PLU}(C)$. Let $h \ge 2$. Let $\kappa' = \kappa_{v_1}$, and let $\bar v'$ be the valuation of $\kappa'$ induced by $v$, so that $v$ is the composite of $v_1$ and $\bar v'$. Then $\operatorname{rr}(v) = \operatorname{rr}(v_1) + \operatorname{rr}(\bar v')$, and $\kappa_v$ is the residue field of $\bar v'$.

Step 1 ($v_1$ is an Abhyankar valuation). This is Lemma 12.53.2, part 3, read for $F/K_0$. We give the short proof. The inequality of Abhyankar for $v_1$ on $F/K_0$ and for $\bar v'$ on $\kappa'/K_0$ gives
$$\operatorname{rr}(v) + \operatorname{trdeg}_{K_0} \kappa_v \le \operatorname{rr}(v_1) + \operatorname{trdeg}_{K_0} \kappa' \le n.$$
The left side is $n$. So both inequalities are equalities. So $v_1$ is an Abhyankar valuation of $F/K_0$ of rank 1, and $\bar v'$ is an Abhyankar valuation of $\kappa'/K_0$ of rank $h - 1$. In particular $\kappa'$ is finitely generated over $K_0$ [KK05, Corollary 2.2].

Step 2 (the base). The ring $C$ lies in $\mathcal{O}_v \subseteq \mathcal{O}_{v_1}$, and the center of $v_1$ on $C$ is $\mathfrak{c}$. So $C$ is an affine model of $v_1$ with the same center. Theorem 12.55.2 gives $\mathrm{PLU}(C)$ for $v_1$.

Step 3 (the rank reduction). We run the proof of Theorem 12.57.4 with $v' = v_1$, read for $F/K_0$ of transcendence degree $n$. Let $\mathcal{F} \subseteq \mathcal{O}_v$ be finite. That proof calls this set $Z$. Choose generators $g_1, \dots, g_m$ of $\kappa'$ over $K_0$. Replace $g_i$ by $1/g_i$ if $\bar v'(g_i) < 0$. Then each $g_i$ lies in $\mathcal{O}_{\bar v'}$, so it has a lift in $\mathcal{O}_v$. Add these lifts to $\mathcal{F}$.

- Step 1 of that proof applies $\mathrm{PLU}(C)$ for $v_1$ to $\mathcal{F}$. It gives a regular ring $T = C'_{\mathfrak{q}}$ that contains $\mathcal{F}$, with $L = \kappa(\mathfrak{q}) \subseteq \kappa'$. The lifts lie in $T$, so their residues $g_i$ lie in $L$. So $L = \kappa'$.
- Step 2 of that proof needs local uniformization of $\bar v'$ restricted to $L$. Here $L = \kappa'$, and $\bar v'$ is an Abhyankar valuation of $\kappa'/K_0$. A local ring of $\kappa'$ essentially of finite type over $K_0$ and dominated by $\bar v'$ is an algebraic local ring in the sense of [Cut20, Section 2]. So [Cut20, Theorem 1.3] gives a regular algebraic local ring of $\kappa'$ that dominates it and is dominated by $\bar v'$. To include given elements of $\mathcal{O}_{\bar v'}$, we first adjoin them to the local ring. This replaces Lemma 13.6.1, Proposition 13.6.2 and Theorems 13.6.5 and 13.6.6, so no bound on $\operatorname{trdeg}_{K_0} L$ is needed. Proposition 13.3.7 and Lemma 13.5.1 hold as before.
- Steps 3 and 4 of that proof use Lemmas 13.5.2, 12.53.3, 12.53.4 and 12.49.2. They hold over any field and at any affine model, as the proof of Theorem 12.57.4 notes, and the referee checked that they do not use that $K_0$ is perfect or that $C$ is regular. The hypothesis $\mathfrak{c} = \mathfrak{m}_{v_1} \cap C$ replaces (C) in Lemma 12.53.4.

So $\mathrm{PLU}(C)$ holds for $v$. $\square$

**Remark 12.61.14 (the theorem of Cutkosky holds in every rank).** [Cut20, Theorem 1.1] holds for an algebraic function field over any field and for an Abhyankar valuation of any rank $t$. Its regular system of parameters comes in layers: for each $j$, the values of the $j$-th layer under the $j$-th coarsening form a $\mathbb{Z}$-basis of the corresponding quotient of value groups, and the residue fields of the centers of the coarsenings are the residue fields of the coarsenings. Cutkosky numbers the coarsenings so that $\nu_1 = \nu$, which is the opposite of our order. [Cut20, Theorem 1.3] gives such a ring above any algebraic local ring dominated by $\nu$. These are local statements: they give a regular local ring that dominates a given one, and not a modification of $\bar M$ that is an isomorphism off a given closed set. So they give no $\mathrm{LU}^{\rm iso}$ and no $\mathrm{LU}^{\rm rel}$, and they do not replace Theorems 12.18.61, 12.18.66 and 12.18.102 in Theorem 12.61.5. The referee report on Section 12.57 called [Cut20] a result of rank 1, and Remark 12.57.18, item 3, repeated this. That was wrong, and we have corrected the remark.

Status: a claim about the literature as cited here, checked by the referee of the research note.

Lean: none.

**Remark 12.61.15 (an instance of Proposition 12.53.11, part 4).** Let $k$ be any field and $C = k[x_1, \dots, x_4]$. Let $v_1$ be the monomial valuation in $x_3, x_4$ over $k(x_1, x_2)$ with the weights $1$ and $\sqrt 2$. Its residue field is $k(x_1, x_2)$. Let $\bar v$ be the monomial valuation of $k(x_1, x_2)$ in $x_1, x_2$ with the weights $1$ and $\sqrt 3$, and let $v$ be the composite of $v_1$ and $\bar v$. Then $v$ has rank 2 and rational rank 4, and its center on $C$ is the origin $\mathfrak{c}$. The center of $v_1$ is $(x_3, x_4) \ne \mathfrak{c}$, and $\mathcal{O}_{v_1}$ is not a discrete valuation ring, because $v_1$ has rational rank 2. So Proposition 12.53.11, part 2, shows that $\mathrm{PLU}(C)$ fails for $v$. This is an instance of Proposition 12.53.11, part 4, in the case $\operatorname{ht}\mathfrak{p}_w \ge 2$, which also recovers Remark 14.42.5. It is not a new result. It holds over every field, because the proof of Proposition 12.53.11, parts 1 and 2, does not use the field (the proof of Proposition 12.57.15).

Status: proved here, given Proposition 12.53.11, part 2.

Lean: none.

**Remark 12.61.16 (the exact status).** Let $k$ be algebraically closed, and let $v$ be an Abhyankar valuation of $K/k$ centered at $s$ that fails (C), with $\kappa_v = k$. After this section the status of $\mathrm{LU}^{\rm rel}(v, Y)$ is as follows.

1. $d = 1$. Closed in every rank $h \ge 2$, in the form $\mathrm{LU}^{\rm rel}$ with a center of KK form (Corollary 12.61.6, part 1). This is given Theorems 12.18.61 and 12.18.102, one internal referee each, and the reading of their proofs in Lemma 12.61.4.
2. $d \ge 2$, rank 2. Closed when (H$_w$) holds (Theorem 12.47.10). Open when (H$_w$) fails.
3. $d \ge 2$, ranks 3 and 4. Closed when (H$_w$) holds and $e = 1$, or (H$^+_w$) holds and $e \ge 2$ (Theorem 12.61.5), or when the hypothesis of Theorem 12.47.11 holds. Open when the hypothesis of Theorem 12.61.5 fails, (H$_w$) when $e = 1$ and (H$^+_w$) when $e \ge 2$, and the hypothesis of Theorem 12.47.11 also fails.
4. Over an imperfect field, Theorem 12.61.5 is open. Its inputs use [KK05] through Lemma 12.18.54, which needs a perfect infinite field, and Proposition 12.47.7 needs $\kappa_v$ algebraic over $k$. Section 12.62 proves Theorem 12.61.5 over every infinite field when $\kappa_v = k$ (Theorem 12.62.8). The other cases over an imperfect field stay open.
5. Problem 12.47.18. Part 1 is open. Part 2 is solved, given Theorem 12.61.5. The cases of part 3 under (H$_w$) with $e = 1$ or (H$^+_w$) with $e \ge 2$ are solved by Theorem 12.61.5, and the cases under the hypothesis of Theorem 12.47.11 by that theorem. We restate part 3 as the rest: ranks 3 and 4, $d \ge 2$, the hypothesis of Theorem 12.61.5 fails ((H$_w$) when $e = 1$, (H$^+_w$) when $e \ge 2$), and the hypothesis of Theorem 12.47.11 also fails. In this form part 3 is open.

Status: a summary of the results above and of Sections 12.47 and 12.57.

Lean: none.

### Exercises

1. Show that $d = 1$ implies $e = 1$. Hint: by Lemma 12.57.1, part 1, $R_w = \mathcal{O}_w$, a discrete valuation ring, so $w$ has rank 1.
2. Let $\mu$ be a valuation of rank 1. Show that parts 1 and 2 of Definition 12.61.1 imply part 3. Hint: $\mu$ dominates the local ring, and Lemma 12.18.65, part 2, applies.
3. In Example 12.61.12, show that the hypothesis of Lemma 12.61.2 holds for $i = 2$ and fails for $i = 3$ on $Y_1$, and that the conclusion fails for $i = 3$. Hint: $c_{Y_1}(v_1)$ is the prime $(b)$, of height $1 = \operatorname{rr}(v_1)$. The local ring of $Y_1$ at $c_{Y_1}(v_2) = c_{Y_1}(v)$ has dimension 4, and $\operatorname{rr}(v_2) = 3$.
4. In Example 12.61.9, check that $x_2 = a p (p + u)$ and that $v(p + u) = (0, \sqrt 2 - 1, 0)$. Hint: $x_2 = y_2 + u x_1 = a p^2 + u a p$, and $v(p + u) = v(x_2) - v(a) - v(p)$.
5. In Example 12.61.10, show directly on $A$ that $v_2$ is not centered at $s$. Hint: $v(x_2) = (0, 0, 1, 1)$, so $v_2(x_2) = (0, 0)$.
6. Show that the hypothesis of Theorem 12.61.13 implies that every nontrivial coarsening of $v$ is centered at $\mathfrak{c}$. Hint: a finer coarsening has a larger maximal ideal, as in Section 12.57, Exercise 1.
7. In Remark 12.61.15, show that $v$ is an Abhyankar valuation and that $v_1$ is not discrete. Hint: $\operatorname{rr}(v) = 2 + 2 = 4$ and $\kappa_v = k$; the value group of $v_1$ is $\mathbb{Z} + \mathbb{Z}\sqrt 2$.
8. In the proof of Theorem 12.61.5, Step 3, show that $c_{\bar M}(v_i)$ is a specialization of $c_{\bar M}(v_{e+1})$ for $i \ge e + 1$. Hint: Proposition 12.18.8 for $\nu = v_i$ and its coarsening $v_{e+1}$.

### What this section does not prove

- It does not prove $\mathrm{LU}^{\rm rel}(v, Y)$ in rank 2 with $d \ge 2$ when (H$_w$) fails (Problem 12.47.18, part 1).
- It does not prove $\mathrm{LU}^{\rm rel}(v, Y)$ in ranks 3 and 4 with $d \ge 2$ when the hypothesis of Theorem 12.61.5 fails and the hypothesis of Theorem 12.47.11 also fails (Problem 12.47.18, part 3, as restated).
- It does not prove Theorem 12.61.5 over a field that is not algebraically closed. Over an imperfect field this is open. So is the case of rank 2 with $v_1$ a discrete valuation not centered at the center of the model, over an imperfect field.
- It does not give the blowup form, and it does not give $\mathrm{LU}^{\rm iso}(v; \bar M)$. The modification of $\bar M$ is an isomorphism only off $Z_{\bar M}(v_{e+1})$.
- It does not change the statements of Theorems 12.18.61, 12.18.66 and 12.18.102. Lemma 12.61.4 reads their proofs. These theorems have one internal referee each and no outside reader.
- It does not show that Examples 12.61.10 and 12.61.11 are not toric.
- Nothing in this section is in Lean.

### Status

- Definition 12.61.1: definition.
- Lemma 12.61.2: proved here.
- Lemma 12.61.3: proved here, given the proof of Proposition 12.47.7, part 3.
- Lemma 12.61.4: proved here, from the proofs of Theorems 12.18.61, 12.18.66 and 12.18.102.
- Theorem 12.61.5: proved here, given Theorems 12.18.61, 12.18.66 and 12.18.102 (one internal referee each) and Lemma 12.61.4.
- Corollary 12.61.6: proved here, given Theorem 12.61.5.
- Remark 12.61.7: proved here, given Proposition 12.57.15 and Theorem 12.61.5.
- Remark 12.61.8: a summary.
- Examples 12.61.9 to 12.61.12: computed here by hand; also checked by machine; illustrations.
- Theorem 12.61.13: proved here, given Theorem 12.55.2, [Cut20] and the proof of Theorem 12.57.4.
- Remark 12.61.14: a claim about the literature.
- Remark 12.61.15: proved here, given Proposition 12.53.11; not new.
- Remark 12.61.16: a summary.
- The results come from a research note of this project and a referee report on it. The handbook contains only what the referee accepts. While we wrote this section we made these corrections. (1) The note took the étale element $u$ of Theorems 12.18.66 and 12.18.102 from Lemma 12.18.54 alone. It comes from Propositions 12.18.63 and 12.18.100, and its residue generates $\kappa_\nu$ only because $\kappa(\mathfrak{n})$ is the whole residue field of the coarsening (Lemma 12.61.4, Steps 4 and 5). (2) The KK form now includes the residue field (Definition 12.61.1). (3) Lemmas 12.61.2 and 12.61.3 and Step 1 of Theorem 12.61.5 do not use that $j$ is injective, and Step 3 does not use properness beyond the closedness of $g_{i-1}$. (4) Theorem 12.61.5 contains Theorem 12.47.11 only when $\eta' = w$. (5) Example B$'$ of the note is toric, and Example 12.61.12 replaces it. (6) The note and the referee report treat Examples 12.61.10 and 12.61.11 as cases with $d = 1$. In both, $v_2(x_2) = 0$, so $w = v_2$, $e = 2$ and $d = 2$, and they are cases of Problem 12.47.18, part 3, under (H$^+_w$). (7) Proposition 5.1 of the note is an instance of Proposition 12.53.11, part 4, and we state it as a remark.
- An outside expert has not read this section. Nothing is in Lean.

### Notes and references

The section repairs an Abhyankar valuation one layer at a time. The layers above $w$ are centered at $s$, and each of them is repaired on a projective model by Theorem 12.18.61, 12.18.66 or 12.18.102. These theorems need a good center of the coarsening, and their proofs produce a good center of the valuation. So they chain. The first link is the fixed ring $R_w$, and this is where the open cases lie. The method passes through no $\mathrm{PLU}$, so the obstruction of Proposition 12.57.15 does not apply to it. The results are results of this project, not in a journal. A referee of this project checked them.

- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. (4) 38 (2005), 833 to 846, arXiv math/0304159. Used: through Lemma 12.18.54, in Theorems 12.18.61, 12.18.66 and 12.18.102, and so in Lemma 12.61.4 and Theorem 12.61.5. Corollary 2.2, in Theorem 12.61.13.
- [Cut20] S. D. Cutkosky, Local uniformization of Abhyankar valuations, Michigan Math. J. 71 (2022), 859 to 891, arXiv:2003.06374. Used: Theorems 1.1 and 1.3, and the definitions of Section 2, in Theorem 12.61.13. Cited in Example 12.61.11 (Definition 4.1) and in Remark 12.61.14.
- [Har] R. Hartshorne, Algebraic Geometry, Graduate Texts in Mathematics 52, Springer, 1977. Used: Chapter II, Exercise 3.20, in Lemma 12.61.2.
