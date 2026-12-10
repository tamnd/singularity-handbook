---
title: The property HR after a purely inseparable extension of the base
nodes: []
sources: [Tem13, KK05, Kuh-book, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The property HR after a purely inseparable extension of the base

After Section 6.8, the property HR($F$) is open only for the fields of the Setting with $d = m + 1$, that is, with $\hat F$ separable over $F$ (Corollary 6.8.14). Problem 6.8.16 states this open case in henselian form. This section proves HR after a purely inseparable extension of the base of a given form. Let $x \in F^m$ have values that are linearly independent over $\mathbb{Q}$, and put $K = k(x)$. If $F | K$ is separable, then there is $n_0$ such that HR($F(x^{1/p^n})$) and HR($K.F^{p^n}$) hold for each $n \ge n_0$ (Theorem 6.9.9). The field $K.F^{p^n}$ is a subfield of $F$. If $F | K$ is not separable, the same holds for all large $n$ after a first step (Corollary 6.9.10). The section also shows that the descent from $K.F^{p^n}$ to $F$ is a chain of steps of degree $p$, that each step of degree $p$ of this kind has the same form (Proposition 6.9.13), and it gives a criterion for HR($F$) (Proposition 6.9.14).

The core of the proof is the proof of Temkin for transcendence defect one [Tem13], together with a theorem of Knaf and Kuhlmann [KK05] and the perturbation theorem of Section 3.52. We quote three theorems from the literature (Theorems 6.9.2, 6.9.3 and 6.9.4). This section does not prove HR($F$) when $d = m + 1$. It does not solve Problem 6.8.16 or Problem 6.1.2. It does not prove local uniformization in characteristic $p$ in dimension 4 or more.

### The idea

Let $K = k(x)$ as above, and assume that $F | K$ is separable. Then $F$ is the function field of a smooth curve over $K$, and the valuation gives a point of the analytic curve over the completion $\hat K$. This point is terminal in the sense of Temkin. A theorem of Temkin (Theorem 6.9.2) says that after a finite purely inseparable extension $k'$ of $\hat K$, a neighbourhood of the point becomes a disc over a finite separable extension $l$ of $k'$. Each such $k'$ lies in the completion of $K_n = k(x^{1/p^n})$ for some $n$, by the Frobenius map. So the completion of $F_n = F(x^{1/p^n})$ is the closure of $l(T)$ for a coordinate $T$ (Proposition 6.9.5).

Then we move everything into the fields that we know. Krasner's lemma moves $l$ to the closure of a finite separable extension $l_0$ of $K_n$. A $p$-basis argument moves $T$ to an element $T'$ of $F_n$ (Lemma 6.9.6 and Proposition 6.9.8). The field $l_0$ is algebraic over $K_n$, so it has an Abhyankar valuation, and the theorem of Knaf and Kuhlmann puts it in the henselization of $k(y)$ for some $y$ with independent values (Lemma 6.9.7). This gives HR for a finite extension of $F_n$ inside its henselization. The perturbation theorem of Section 3.52 moves $y$ into $F_n$ (Theorem 6.9.9). Last, the map $a \mapsto a^{p^n}$ maps $F_n$ onto $K.F^{p^n}$, and it keeps the property HR (Lemma 6.9.1).

### The setting of this section

We use the notation of Section 6.1, the facts (F1) to (F5), the setting of Section 6.6 with the fact (F6), and the notation of Section 6.8. So $\Omega$ is the completion of an algebraic closure of $\hat F$, for a subfield $L \subseteq \Omega$ we write $\tilde L$ for the algebraic closure of $L$ in $\Omega$, and closures are taken in $\Omega$. The field $\Omega$ is complete of rank one, so it is henselian by (F5). For a subfield $E \subseteq \Omega$ we write $h_\Omega(E)$ for the henselization of $E$ in $\Omega$ (Lemma 3.52.1). We write $F^h = h_\Omega(F)$. For a field $L$ in the Setting we write $d(L)$ for the integer with $[\hat L : \hat L^p] = p^{d(L)}$ (Lemma 6.1.3), and $d = d(F)$. For a subset $A$ of $\Omega$ and $c \in \Omega$ we put $\operatorname{dist}(c, A) = \sup_{a \in A}\nu(c - a)$.

For a field $L$ in the Setting, HR($L$) is statement 3 of Proposition 3.50.7, as in Section 6.1. We say that HR($L$) holds with $(y, t)$ if $y \in L^m$ and $t \in L$, the values $\nu(y_1), \dots, \nu(y_m)$ are linearly independent over $\mathbb{Q}$, and $k(y, t) \subseteq L \subseteq k(y, t)^h$, that is, there is an embedding of $L$ in $k(y, t)^h$ over $k(y, t)$ that respects the valuations.

As in Section 6.6, let $x = (x_1, \dots, x_m) \in F^m$ have values that are linearly independent over $\mathbb{Q}$, and put $K = k(x)$. By Section 6.6, the $x_i$ are algebraically independent over $k$, the value group of $K$ is $\Gamma_0 = \sum_i\mathbb{Z}\nu(x_i)$, the residue field of $K$ is $k$, and $\Gamma_F/\Gamma_0$ is a torsion group. The field $C_x$ is the closure of $\tilde K$, and it is algebraically closed. So $\operatorname{trdeg}_KF = 1$. We say that $F | K$ is *separable* if $F$ is separably generated over $K$ (Definition 3.45.1, part 4). Since $\operatorname{trdeg}_KF = 1$, this means that there is $t \in F$, transcendental over $K$, such that $F | K(t)$ is finite and separable.

The field $\Omega$ is algebraically closed, so it is perfect, and each element of $\Omega$ has exactly one $p^n$-th root in $\Omega$. For $n \ge 0$ we put

$$u = x^{1/p^n} = (x_1^{1/p^n}, \dots, x_m^{1/p^n}), \quad K_n = k(u), \quad F_n = F(u) = F.K_n, \quad E_n = F^{p^n}(x) = K.F^{p^n},$$

and $\varphi_n(a) = a^{p^n}$ for $a \in \Omega$. When $n$ is fixed, $u$ always means $x^{1/p^n}$. So $K_0 = K$ and $F_0 = E_0 = F$. Since $F^{p^n} \subseteq F$ and $x \in F^m$, we have $E_n \subseteq F$. Also $K_r \subseteq K_n$ and $F_r \subseteq F_n$ for $r \le n$, because $x^{1/p^r} = (x^{1/p^n})^{p^{n - r}}$.

### The Frobenius map

**Lemma 6.9.1 (the Frobenius map).** Let $n \ge 0$.

1. The map $\varphi_n$ is an automorphism of the field $\Omega$ with $\nu \circ \varphi_n = p^n\nu$, and it is a homeomorphism. It maps $K_n$ onto $K$ and $F_n$ onto $E_n$. If $L \subseteq \Omega$ is a field in the Setting, then so is $\varphi_n(L)$. The fields $F_n$ and $E_n$ are in the Setting, and $\Omega$ is the completion of an algebraic closure of $\hat F_n$ and of $\hat E_n$. We have $\hat K_n = \hat K(u)$, $\hat F_n = \hat F(u)$, $\varphi_n(\hat K_n) = \hat K$, $\varphi_n(\hat F_n) = \hat E_n$, and $d(F_n) = d(E_n) = d$.
2. Let $H \subseteq \Omega$ be a henselian subfield, and let $E \subseteq H$ be a subfield. Then $h_H(E) = h_\Omega(E)$. For each subfield $E \subseteq \Omega$ we have $\varphi_n(h_\Omega(E)) = h_\Omega(\varphi_n(E))$.
3. Let $L \subseteq \Omega$ be a field in the Setting, and let $y \in L^m$ and $t \in L$. Then HR($L$) holds with $(y, t)$ if and only if $\nu(y_1), \dots, \nu(y_m)$ are linearly independent over $\mathbb{Q}$ and $L \subseteq h_\Omega(k(y, t))$.
4. Let $L$, $y$ and $t$ be as in part 3. Then HR($L$) holds with $(y, t)$ if and only if HR($\varphi_n(L)$) holds with $(\varphi_n(y), \varphi_n(t))$. In particular, HR($F_n$) holds if and only if HR($E_n$) holds.
5. Let $t \in F$ be such that $F | K(t)$ is finite and separable. Then $F_n | K_n(t)$ is finite and separable, and $E_n | K(t^{p^n})$ is finite and separable. So if $F | K$ is separable, then $F_n | K_n$ and $E_n | K$ are separable.

Status: a claim with a written proof. The first three claims of part 1, part 4 and part 5 come from an argument that had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. The other claims of part 1, the rescaling of the valuation in part 2, and part 3 are written here, and they had no check by a second person. No outside expert has read it, and it is not in a journal.

Lean: as for Lemma 7.4.12. Parts 1 to 4 are in the module `T3FrobeniusLink` (tamnd/singularity-lean#832), with `Singularity.T3FrobeniusLink.hrWith_frobenius_iff` for part 4. Part 5 for $E_n$ is `Singularity.T3SeparableTower.IsSeparatingWith.towerField_isSeparable` (tamnd/singularity-lean#794). No named hypothesis. The other claims of part 1 are not in Lean.

*Proof.* See Lemma 7.4.12, which gives the full proof. Its part 2 proves a fact that the earlier proof of part 2 here used without proof (Remark 7.4.34, item 1). $\square$

### Three quoted theorems

We quote two statements of Temkin [Tem13]. The page numbers are those of the arXiv version of [Tem13]. In the quotes the letters $k$, $x$, $g$, $C$, $\overline C$, $n$ and $l_i$ are those of the paper, and they are not the letters of this handbook. We first quote the notions that the statements use. In [Tem13, p. 9] an analytic field is a field that is complete with respect to a real valuation, written as an absolute value $|\cdot|$. For a valued field of rank one in this handbook we take $|a| = e^{-\nu(a)}$. An extension $l/k$ of analytic fields is transcendentally immediate if the extension of the residue fields is algebraic and $|l^\times|/|k^\times|$ is a torsion group [Tem13, p. 9]. For a point $x$ of an analytic curve, $\mathcal{H}(x)$ is its completed residue field. On terminal points [Tem13, p. 38]: "$x \in C$ is a terminal point if it is either of type 4 or of type 1. Thus, $x$ is terminal if and only if $\mathcal{H}(x)/k$ is transcendentally immediate." In Definition 3.1.2 [Tem13, p. 32], "the number $\min_{x \in X}[\mathcal{H}(x) : k]$" is the $k$-degree of $X$, and "$X$ is called split if its degree is 1, i.e. $X$ has a $k$-point". An $l$-split disc is a disc that is "(i.e. is defined over $l$ and split)" [Tem13, p. 33].

**Theorem 6.9.2 (Temkin [Tem13, Theorem 3.2.6], quoted).** "Let $k$ be an equicharacteristic analytic field, $g : \overline C \to C$ be a morphism of rig-smooth $k$-analytic curves and $x \in C$ be a terminal point with a finite fiber $g^{-1}(x) = \{x_1, \dots, x_n\}$. Then there exists a finite purely inseparable extension $k'/k$, finite separable $k'$-fields $l_1, \dots, l_n$ and an affinoid neighborhood $C'$ of $x$ such that each $C'_i \otimes_k k'$ is isomorphic to an $l_i$-split disc, where $C'_i$ is the connected component of $g^{-1}(C')$ that contains $x_i$." [Tem13, p. 42]

Status: quoted. A reader of the project who did not write this text compared the quote with the paper, and checked line by line that the hypotheses hold in the proof of Proposition 6.9.5. The proof in the paper was not checked line by line.

Lean: not proved. It enters Lean as the named hypothesis `Singularity.T3QuotedInputs.TemkinSplitDisc` (tamnd/singularity-lean#849), as for Theorem 7.4.13.

The theorem in [Tem13] has two more sentences. The first one is on points that are not critical. The second one says that $k'$ can be chosen inside a given dense subfield of the completed perfection. We do not quote them, and we do not use them. Step 2 of the proof of Proposition 7.4.15 (Proposition 6.9.5) puts $k'$ in a field of our form without the second sentence.

**Theorem 6.9.3 (Temkin, Step 2 of the proof of [Tem13, Theorem 3.3.1], quoted).** Section 3.3 of [Tem13] has these hypotheses [Tem13, p. 44]: "Throughout this section $k$ is a valued field of height 1 and positive characteristic $p$, and $S = \operatorname{Spec}(k^\circ)$ ... Let $K/k$ be a finitely generated extension of valued fields of transcendence degree one ... We assume that $K$ is of height one and that the extension $K/k$ is transcendentally immediate." Step 2 of the proof of Theorem 3.3.1 says [Tem13, p. 45]: "Since $k^{1/p^\infty}$ is dense in $(\hat k)^{1/p^\infty}$, Theorem 3.2.6 also states that we can choose $\bar l$ of the form $\hat l$ for a finite purely inseparable extension $l/k$".

Status: quoted. A reader of the project who did not write this text compared the quote with the paper. It is not used in the proofs.

This statement is not in Lean.

So the extension of the base in this step of Temkin is already finite and purely inseparable. Proposition 6.9.5 follows this step for the extension $F | K$, and it gives the extension of the base in the form $\hat K_n$.

**Theorem 6.9.4 (Knaf and Kuhlmann [KK05, Theorem 3.4], quoted).** "Assume that $(F|K, P)$ is a valued function field without transcendence defect such that $FP|KP$ is a separable extension, $(K, P)$ is a defectless field and $v_PF/v_PK$ is torsion-free. Then $(F|K, P)$ is inertially generated, by which we mean that there is a transcendence basis $T = \{x_1, \dots, x_\rho, y_1, \dots, y_\tau\}$ such that a) $v_PF = v_PK \oplus \mathbb{Z}v_Px_1 \oplus \dots \oplus \mathbb{Z}v_Px_\rho$, b) $y_1P, \dots, y_\tau P$ is a separating transcendence basis of $FP|KP$, c) $(F, P)$ lies in the absolute inertia field of $(K(T), P)$."

Status: quoted. It is Theorem 2.6.5 of this handbook. The paper adds that c) holds for each $T$ with a) and b). A reader of the project who did not write this text compared the quote with the paper. The proof in the paper was not checked line by line.

Lean: not proved without a named hypothesis. It enters Lean as the named hypothesis `Singularity.T3QuotedInputs.KnafKuhlmannTrivialBase` (tamnd/singularity-lean#849), as for Theorem 7.4.14. As there, `Singularity.T3KnafKuhlmannFromStability.knafKuhlmannTrivialBase_of_abhyankarDefectless` (tamnd/singularity-lean#974) proves it from the named hypothesis `AbhyankarDefectless`, which is proved for a valuation of rank one (tamnd/singularity-lean#993). The case of higher rank stays the named hypothesis `AbhyankarDefectlessHigherRank`.

The text after Theorem 2.6.5 says: "If the residue field is algebraically closed, then the absolute inertia field of $K(T)$ is its henselization." We use the notions of a defectless field and of a valued function field without transcendence defect of Volume 5, Section 2.2. There a trivially valued field is defectless.

### Standard facts on analytic curves

The proof of Proposition 6.9.5, given as Proposition 7.4.15, uses these standard facts of the theory of analytic spaces and of fields. We state them in the form that we use. We do not prove them, and we did not check them against a textbook. Let $F | K$ be separable, and let $n \ge 0$.

- (A1) There is a $K$-algebra $A \subseteq F$ of finite type with fraction field $F$ such that $X = \operatorname{Spec}A$ is smooth over $K$ of relative dimension 1.
- (A2) For $X$ as in (A1), the analytic space $C = (X \otimes_K \hat K)^{\mathrm{an}}$ is a rig-smooth $\hat K$-analytic curve.
- (A3) The map $A \otimes_K \hat K \to \hat F$, $a \otimes c \mapsto ac$, together with the absolute value $|b| = e^{-\nu(b)}$ of $\hat F$, gives a point $x_\nu$ of $C$, and $\mathcal{H}(x_\nu) = \hat F$ as a field over $\hat K$. An affinoid domain of $C$ that contains $x_\nu$ gives the same field $\mathcal{H}(x_\nu)$.
- (A4) Let $D$ be an affinoid domain of $C$ that contains $x_\nu$. Then $D \otimes_{\hat K}\hat K_n$ has exactly one point $x'$ over $x_\nu$, and $\mathcal{H}(x')$ is isomorphic to $\hat F_n = \hat F(u)$ over $\hat K_n$. If $\hat K \subseteq k' \subseteq \hat K_n$, then $D \otimes_{\hat K}\hat K_n = (D \otimes_{\hat K}k') \otimes_{k'}\hat K_n$.
- (A5) Let $k'$ be a field with $\hat K \subseteq k' \subseteq \hat K_n$, and let $l'$ be a finite separable field extension of $k'$. Then $l = l' \otimes_{k'}\hat K_n$ is a field, finite and separable over $\hat K_n$, and the base change by $k' \to \hat K_n$ of an $l'$-split disc is an $l$-split disc.
- (A6) Let $D$ be an $l$-split disc with the coordinate $T$, seen as a $\hat K_n$-analytic space, and let $x'$ be a point of $D$. Then $l$ embeds in $\mathcal{H}(x')$ over $\hat K_n$, and $\mathcal{H}(x')$ is the closure of $l(T(x'))$, where $T(x')$ is the image of $T$ in $\mathcal{H}(x')$.

### The split disc

**Proposition 6.9.5 (the split disc).** Let $F | K$ be separable, and assume that $F \not\subseteq C_x$. Then there is $n_0 \ge 0$ with this property. For each $n \ge n_0$ there are a field $l$ with $\hat K_n \subseteq l \subseteq \hat F_n$ that is finite and separable over $\hat K_n$, and an element $T \in \hat F_n$ that is transcendental over $l$, such that $\hat F_n$ is the closure of $l(T)$ and $\operatorname{dist}(T, \tilde l) < \infty$.

Status: a claim with a written proof, with the quoted input of Theorem 6.9.2 and the standard facts (A1) to (A6). It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. Step 2 of the proof follows a remark of that check, and it is written here with no check by a second person. No outside expert has read it, and it is not in a journal.

Lean: as for Proposition 7.4.15, `Singularity.T3SplitDisc.exists_splitDisc` (tamnd/singularity-lean#873), with the named hypothesis `Singularity.T3QuotedInputs.TemkinSplitDisc`.

*Proof.* See Proposition 7.4.15, which gives the full proof. $\square$

### Moving the coordinate and the field of constants

**Lemma 6.9.6 (moving the coordinate).** Let $l \subseteq \Omega$ be a subfield, let $T \in \Omega$ with $\rho = \operatorname{dist}(T, \tilde l) < \infty$, and let $L$ be the closure of $l(T)$. Let $T' \in L$ with $\nu(T' - T) > \rho$. Then $T$ and $T'$ are transcendental over $l$, the closure of $l(T')$ is $L$, and $\operatorname{dist}(T', \tilde l) = \rho$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

Lean: as for Lemma 7.4.16, `Singularity.T3MoveCoordinate.closure_adjoin_eq` (tamnd/singularity-lean#896). No named hypothesis.

*Proof.* See Lemma 7.4.16, which gives the full proof. $\square$

**Lemma 6.9.7 (Abhyankar subfields).** Let $n \ge 0$, and let $l_0 \subseteq \Omega$ be a field that is finite over $K_n$. Then there is $y \in l_0^m$ such that $y$ is algebraically independent over $k$, the values $\nu(y_1), \dots, \nu(y_m)$ are linearly independent over $\mathbb{Q}$, and $l_0 \subseteq h_\Omega(k(y))$.

Status: a claim with a written proof, with the quoted input of Theorem 6.9.4 and of the text after Theorem 2.6.5. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

Lean: as for Lemma 7.4.17, `Singularity.T3AbhyankarSubfield.exists_free_basis_henselization` (tamnd/singularity-lean#871), with the named hypothesis `Singularity.T3QuotedInputs.KnafKuhlmannTrivialBase`. In rank one, `Singularity.T3Main.exists_free_basis_henselization_holds` (tamnd/singularity-lean#2994) has no named hypothesis.

*Proof.* See Lemma 7.4.17, which gives the full proof. $\square$

### HR after a finite extension inside the henselization

**Proposition 6.9.8 (HR for a finite extension of $F_n$).** Let $F | K$ be separable, and let $n \ge 0$. Let $l$ be a field with $\hat K_n \subseteq l \subseteq \hat F_n$ that is finite and separable over $\hat K_n$, and let $T \in \hat F_n$ with $\rho = \operatorname{dist}(T, \tilde l) < \infty$, such that $\hat F_n$ is the closure of $l(T)$. Let $B$ be a field with $F \subseteq B \subseteq F_n$ such that $T$ lies in the closure of $B$, and put $H = h_\Omega(F_n)$. Then there are $T' \in B$ with $\nu(T' - T) > \rho$, a field $F'$ with $F_n \subseteq F' \subseteq H$ and $[F' : F_n] < \infty$, and $y \in F'^m$ with values that are linearly independent over $\mathbb{Q}$, such that
$$k(y, T') \subseteq F' \subseteq h_\Omega(k(y, T')) = H.$$
So HR($F'$) holds with $(y, T')$.

Status: a claim with a written proof, with the quoted input of Lemma 6.9.7. The argument for $B = F_n$ had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. These parts are written here and had no check by a second person: the general field $B$, the Krasner step in the form below, and the use of Lemma 3.55.5, part 2, in Step 4. No outside expert has read it, and it is not in a journal.

Lean: as for Proposition 7.4.18, `Singularity.T3FiniteExtensionHR.exists_finite_extension_hr` (tamnd/singularity-lean#916), the proposition in full, with the named hypothesis `Singularity.T3QuotedInputs.KnafKuhlmannTrivialBase` through Lemma 6.9.7. The Lean line of Proposition 7.4.18 gives the steps (tamnd/singularity-lean#907, tamnd/singularity-lean#912 and tamnd/singularity-lean#913).

*Proof.* See Proposition 7.4.18, which gives the full proof. Its Step 1 writes out the Krasner argument that gives $l_0$ (Remark 7.4.34, item 3). $\square$

### HR after the extension

**Theorem 6.9.9 (HR after a purely inseparable extension of the base).** Let $(F, \nu)$ be in the Setting, let $x \in F^m$ have values that are linearly independent over $\mathbb{Q}$, put $K = k(x)$, and assume that $F | K$ is separable. Then there is $n_0 \ge 0$ such that HR($F(x^{1/p^n})$) and HR($K.F^{p^n}$) hold for each $n \ge n_0$. If $d \le m$, we can take $n_0 = 0$.

Status: a claim with a written proof, with the quoted inputs of Theorems 6.9.2 and 6.9.4 and the standard facts (A1) to (A6). It had one line by line check inside the project by a reader of the project who did not write it, and the repair of that check is in the proof: the descent from $F'$ to $F_n$ uses Theorems 6.8.12 and 3.52.6 directly. No outside expert has read it, and it is not in a journal.

Lean: as for Theorem 7.4.19. The case $d = m + 1$ is `Singularity.T3BaseChangeSplit.hrWith_fieldFn_of_temkin` (tamnd/singularity-lean#928), with `Singularity.T3BaseChangeHR.hrWith_fieldFn_of_coordinate` (tamnd/singularity-lean#923), from the data of Proposition 6.9.5. The named hypotheses are `TemkinSplitDisc` and `KnafKuhlmannTrivialBase` (Theorems 6.9.2 and 6.9.4) and `PerturbationOfGenerators` (Theorem 3.52.6). Theorem 3.52.6 is proved in Lean by `Singularity.T3PerturbGenerators.perturbationOfGenerators_holds` (tamnd/singularity-lean#935), and `Singularity.T3PerturbDischarged.hrWith_fieldFn_of_temkin` (tamnd/singularity-lean#943) supplies it, so only the two quoted theorems stay. `Singularity.T3Main.hrWith_fieldFn_holds` (tamnd/singularity-lean#2974) supplies both, so the case $d = m + 1$ is proved in Lean with no named hypothesis. The case $d \le m$ is not in Lean, so the theorem in full is not proved in Lean.

*Proof.* See Theorem 7.4.19, which gives the full proof. Remark 7.4.34, item 4, says on which results HR($F$) there depends. $\square$

The proof of Theorem 7.4.19 (Theorem 6.9.9) gives more when $d = m + 1$: for each $n \ge n_0$, HR($F_n$) holds with $(y', T')$ for some $y' \in F_n^m$, and the element $T'$ can be chosen in each field $B$ with $F \subseteq B \subseteq F_n$ whose closure contains the coordinate $T$ of Proposition 6.9.5. Corollary 6.8.13, part 2, also gives HR($F_n$) from HR($F'$). The proof of Theorem 7.4.19 uses only Theorems 6.8.12 and 3.52.6 for this step.

### The case F|K not separable

**Corollary 6.9.10 (the case $F | K$ not separable).** Let $(F, \nu)$, $x$ and $K$ be as in Theorem 6.9.9, but do not assume that $F | K$ is separable. Then there is $r \ge 0$ such that $F_r | K_r$ is separable. For each such $r$ there is $n_1 \ge r$ such that HR($F_N$) and HR($E_N$) hold for each $N \ge n_1$.

Status: a claim with a written proof. The argument had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. The proof in the detailed form below is written here, and it had no check by a second person. No outside expert has read it, and it is not in a journal.

Lean: as for Corollary 7.4.20. The second claim is `Singularity.T3TowerShift.hrWith_of_hrWith_shift` (tamnd/singularity-lean#876), from the conclusion of Theorem 6.9.9 for $E_r$ as an explicit hypothesis. No named hypothesis. The first claim is tamnd/singularity-lean#859.

*Proof.* See Corollary 7.4.20, which gives the full proof. $\square$

### The tower

From now on we study the descent from $E_n$ to $F = E_0$. It runs through the tower $E_n \subseteq E_{n-1} \subseteq \dots \subseteq E_1 \subseteq E_0 = F$.

**Lemma 6.9.11 (the tower).** Let $F | K$ be separable, and let $j \ge 1$. Then $E_{j-1} | K$ is separable, $x$ is $p$-independent in $E_{j-1}$, and
$$E_{j-1}^p(x) = E_j \subseteq E_{j-1}, \quad [E_j : E_{j-1}^p] = p^m, \quad [E_{j-1} : E_j] = p.$$

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

Lean: as for Lemma 7.4.21, part 1. For $x$ admissible with $t$ it is `Singularity.T3InseparableBase.towerField_link` (tamnd/singularity-lean#779), and for each separable $F | K$ it is `Singularity.T3SeparableTower.IsSeparatingWith.towerField_link` (tamnd/singularity-lean#794). No named hypothesis.

*Proof.* See Lemma 7.4.21, part 1, which gives the full proof. $\square$

**Proposition 6.9.12 (the step).** Let $F | K$ be separable.

1. Let $j \ge 1$, let $y \in E_j^m$, and let $s \in E_{j-1}^p$. Assume that HR($E_j$) holds with $(y, s)$. Let $\sigma \in E_{j-1}$ with $\sigma^p = s$. Then $\sigma \notin E_j$, and HR($E_{j-1}$) holds with $(y, \sigma)$.
2. Let $n \ge 0$, let $y \in E_n^m$, and let $s \in F^{p^n}$. Assume that HR($E_n$) holds with $(y, s)$. Then HR($F$) holds with $(y, s^{1/p^n})$.

Without the assumption that $F | K$ is separable, this holds.

3. Assume that HR($F$) holds with $(y, t)$. Then $F | k(y)$ is separable. For each $n \ge 0$ the field $k(y).F^{p^n}$ is in the Setting, and HR($k(y).F^{p^n}$) holds with $(y, t^{p^n})$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

Lean: as for Proposition 7.4.22, in the module `T3FrobeniusLink` (tamnd/singularity-lean#832): `Singularity.T3FrobeniusLink.hrWith_link`, `hrWith_of_hrWith_towerField` and `hrWith_towerField_of_hrWith`. No named hypothesis.

*Proof.* See Proposition 7.4.22, which gives the full proof. Remark 7.4.34, item 3, lists the steps that it adds. $\square$

Part 3 is a converse. If HR($F$) holds with $(y, t)$, then the tower for $y$ in place of $x$ has the property HR at each level, by part 3 for each $n$.

**Proposition 6.9.13 (each step of degree $p$ is a step of a tower).** Let $(F', \nu)$ be in the Setting, and let $F$ be a field with $F'^p \subseteq F \subseteq F'$ and $[F' : F] = p$. Then there is $z \in F^m$ such that $\nu(z_1), \dots, \nu(z_m)$ are linearly independent over $\mathbb{Q}$, $z$ is $p$-independent in $F'$, $F' | k(z)$ is separable, and $F = k(z).F'^p$. So $F$ is the field $E_1$ and $F'$ is the field $E_0$ of the tower of $F'$ for $z$ in place of $x$.

Status: a claim with a written proof. The argument comes from the line by line check of this section, done inside the project by a reader of the project who did not write the section. The proof as written here is new in this text and had no check by a second person. No outside expert has read it, and it is not in a journal.

Lean: as for Proposition 7.4.23, `Singularity.T3InseparableBase.exists_admissible_of_finrank_eq` and `exists_isAdmissibleWith` (tamnd/singularity-lean#774). No named hypothesis.

*Proof.* See Proposition 7.4.23, which gives the full proof. It writes out the choice of the values (Remark 7.4.34, item 3). $\square$

So a single step of degree $p$ of the tower is the general step of degree $p$ upward. Only the use of one base $x$ for all the steps of the tower is special.

### A criterion

**Proposition 6.9.14 (a criterion for HR($F$)).** Let $(F, \nu)$ be in the Setting with $d = m + 1$. For $x \in F^m$ with values that are linearly independent over $\mathbb{Q}$ such that $F | k(x)$ is separable, and for $n \ge 0$, consider the condition

(G$_n$)($x$): there are a field $l$ with $\hat K_n \subseteq l \subseteq \hat F_n$ that is finite and separable over $\hat K_n$, and $T \in \hat F$, such that $\hat F_n$ is the closure of $l(T)$.

Here $K_n$ and $F_n$ are formed with this $x$. These statements are equivalent.

1. HR($F$) holds.
2. (G$_n$)($x$) holds for some $x$ and some $n$.
3. (G$_0$)($x$) holds for some $x$.

Status: a claim with a written proof. The equivalence had one line by line check inside the project by a reader of the project who did not write it, and the repairs of that check are in the text: the condition (G$_n$) does not use Proposition 6.9.5, and the element $T'$ stays fixed because the proof uses Theorem 3.52.6. The proof through Proposition 6.9.8 with $B = F$ is written here, and it had no check by a second person. No outside expert has read it, and it is not in a journal.

Lean: as for Proposition 7.4.25, `Singularity.T3HRCriterionSplit.hr_tfae` (tamnd/singularity-lean#929). The named hypotheses are `KnafKuhlmannTrivialBase` (Theorem 6.9.4) and `PerturbationOfGenerators` (Theorem 3.52.6). Theorem 3.52.6 is proved in Lean by `Singularity.T3PerturbGenerators.perturbationOfGenerators_holds` (tamnd/singularity-lean#935), and `Singularity.T3PerturbDischarged.hr_tfae` (tamnd/singularity-lean#943) supplies it, so only Theorem 6.9.4 stays.

*Proof.* See Proposition 7.4.25, which gives the full proof. $\square$

So for a field with $d = m + 1$, the index $n$ adds nothing to the equivalence. It matters only for a fixed $x$. For a fixed $x$ with $F | K$ separable, (G$_n$)($x$) holds for each $n \ge n_0$ when $T$ may lie in $\hat F_n$ (Proposition 6.9.5). The condition asks for $T$ in $\hat F$.

### Remarks

**Remark 6.9.15 (the step condition).** Let $F | K$ be separable with $d = m + 1$, and let $j \ge 1$. Assume that HR($E_j$) holds with $(y, s)$. The field $E_j$ is in the Setting with $d(E_j) = m + 1$ (Lemma 6.9.1, part 1). Let $\Lambda$ be the bound of Theorem 6.8.12 for $E_j$ and $\zeta = (s, y_1, \dots, y_m)$, with $L = h_\Omega(E_j)$. Consider the condition

(A$_j$): there is $s' \in E_{j-1}^p$ with $\nu(s' - s) > \Lambda_0$.

If (A$_j$) holds, then HR($E_{j-1}$) holds. Indeed, $s' \in E_{j-1}^p \subseteq E_j \subseteq L$, and Theorem 3.52.6 for $\zeta' = (s', y)$, with Lemma 6.9.1, part 2, gives $h_\Omega(k(y, s')) = L \supseteq E_j$. So HR($E_j$) holds with $(y, s')$ by Lemma 6.9.1, part 3, and Proposition 6.9.12, part 1, gives HR($E_{j-1}$). We do not know if (A$_j$) holds for some choice of $(y, s)$.

There is one case where the step needs no condition. Assume that HR($E_j$) holds and that $\Gamma_{E_j} \ne \Gamma_{E_{j-1}}$. Take $\theta \in E_{j-1}$ with $\nu(\theta) \notin \Gamma_{E_j}$, and put $g = \theta^p$. Then $g \in E_{j-1}^p \subseteq E_j$. If $\nu(g) = p\gamma$ with $\gamma \in \Gamma_{E_j}$, then $\nu(\theta) = \gamma$, which is false. So $\nu(g) \notin p\Gamma_{E_j}$. By Lemma 6.7.1, part 1, for $L = E_{j-1}$ and $K = E_j$, we have $E_{j-1} = E_j(\theta)$. By Proposition 3.50.7, $E_j$ has a good ring. Lemma 3.50.10 for $E = E_j$, $\ell = p$ and this $g$ gives a good ring of $E_{j-1}$, and so HR($E_{j-1}$) by Proposition 3.50.7. The open case is the immediate case $\Gamma_{E_j} = \Gamma_{E_{j-1}}$. If $\Gamma_F = p\Gamma_F$, then $p^j\Gamma_F = \Gamma_F$, so $\Gamma_{E_j} = \Gamma_F$ for each $j$, because $F^{p^j} \subseteq E_j \subseteq F$, and each step is immediate.

Status: a claim with a written proof. The first paragraph had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. The second paragraph is new in this text and had no check by a second person. It has the input of Lemma 3.50.10, which uses Proposition 3.50.7 and so Theorem 3.47.2. The question whether (A$_j$) holds is open.

This statement is not in Lean.

**Remark 6.9.16 (what is new).** The core of the proof of Theorem 6.9.9, given as Theorem 7.4.19, is the proof of Temkin for transcendence defect one: Theorem 6.9.2 and Step 2 of the proof of [Tem13, Theorem 3.3.1] (Theorem 6.9.3). Proposition 6.9.5 follows that step for the extension $F | K$. We join it with the theorem of Knaf and Kuhlmann (Theorem 6.9.4, through Lemma 6.9.7) and with the perturbation theorem of Section 3.52. These parts are added here: the extension has the form $F(x^{1/p^n})$ for a given $x$ with $F | k(x)$ separable and for each $n \ge n_0$; the result has the form HR, with $m$ generators of independent values and one more element; and the result comes down from $F(x^{1/p^n})$ to the subfield $K.F^{p^n}$ of $F$ by the Frobenius map. The descent from the finite extension $F'$ of Proposition 6.9.8 to $F_n$ uses Theorem 6.8.12, which needs $d = m + 1$. We did not search the literature beyond [Tem13], [KK05] and the paper of Remark 6.8.17. So we do not claim that the added parts are new. Remark 6.8.17 quotes a result of Kuhlmann on henselian rationality after a finite extension of the base. Theorem 6.9.9 gives a purely inseparable extension of the base of a given form. We did not compare the two results.

Status: a remark on the sources. It is not a mathematical claim.

This statement is not in Lean.

**Remark 6.9.17 (what stays open).** These questions stay open.

- The descent from $K.F^{p^n}$ to $F$. Theorem 6.9.9 gives HR($E_n$) for $n \ge n_0$. By Lemma 6.9.11 and Proposition 6.9.12, it comes down to $F$ through $n$ steps of degree $p$. We do not know how to do one step in general (Remark 6.9.15).
- HR($F$) when $d = m + 1$. This section does not prove it. Problem 6.8.16 stays open. Theorem 7.14.1 solves Problem 6.1.2 by another route.
- The condition (A$_j$) of Remark 6.9.15, and the condition (G$_n$)($x$) of Proposition 6.9.14 for a fixed $x$.
- The step down. Let $j \ge 1$. The field $E_{j-1}^p$ lies in $E_j$ with the degree $p^m$ (Lemma 6.9.11), and HR($E_{j-1}^p$) is the same as HR($E_{j-1}$) by Lemma 6.9.1, part 4. For $m = 1$ this degree is $p$, and the pair $F' = E_j$, $F = E_{j-1}^p$ is in the setting of Question 6.7.11. A positive answer there would give HR($E_{j-1}^p$) by Theorem 6.7.4, and so HR($E_{j-1}$). Question 6.7.11 asks for a condition that is sufficient by Theorem 6.7.4, so it is not the same as the step down. For $m \ge 2$ the step down has the degree $p^m$, and it needs $m$ steps of degree $p$.
- Problem 2.6.21 asks for a descent of a similar kind in another setting. This section does not answer it.

For $m \le 2$ each field of the Setting has HR($F$) by Theorem 3.48.7 and Proposition 3.50.7, as Section 6.7 notes after Question 6.7.11. So Theorem 6.9.9 and the questions above have content only for $m \ge 3$.

Status: a list of open questions. Each of them is open.

Lean: the chain of steps of degree $p$ in the step down is `Singularity.T3IndexChain.exists_chain` (tamnd/singularity-lean#846): if $E \subseteq L$, $L^p \subseteq E$ and $[L : E]$ is finite, then $[L : E] = p^r$ and there is a chain of $r$ steps of degree $p$ from $L$ to $E$. No named hypothesis. The open questions are not in Lean.

### What this section does not prove

- It does not prove HR($F$) when $d = m + 1$, and so it does not prove HR($F$) for each field of the Setting. Problem 6.8.16 is open.
- It does not prove the descent from $K.F^{p^n}$ to $F$, and it does not prove the condition (A$_j$) or the condition (G$_n$)($x$) for a fixed $x$.
- It does not solve Problem 6.1.2. It does not prove local uniformization in characteristic $p$ in dimension 4 or more, and it does not prove $\mathrm{Res}(p, 4)$.
- It does not prove the standard facts (A1) to (A6) on analytic curves, and it does not prove the quoted Theorems 6.9.2 and 6.9.4.
- It does not answer Question 6.7.11 or Problem 2.6.21.

### Status

- Lemmas 6.9.1, 6.9.6, 6.9.7 and 6.9.11, Propositions 6.9.5, 6.9.8, 6.9.12, 6.9.13 and 6.9.14, Theorem 6.9.9 and Corollary 6.9.10 are claims with a written proof. The argument of the section had a line by line check by a reader of the project who did not write it, and the repairs of that check are in the text. No outside expert has read them, and they are not in a journal.
- The repairs of that check are these. The descent from $F'$ to $F_n$ in Theorem 6.9.9 uses Theorems 6.8.12 and 3.52.6 directly, so it keeps $T'$ and does not use Theorem 3.52.13. In Proposition 6.9.14 the condition (G$_n$) is defined without Proposition 6.9.5, and the proof keeps $T'$ by Theorem 3.52.6. Each step of degree $p$ upward is a step of a tower (Proposition 6.9.13). Question 6.7.11 is a sufficient criterion for the step down, and it is not the same as the step down (Remark 6.9.17). The coordinate $T$ is the coordinate $\zeta_0$ of Section 3.52.
- These parts are new in this text and had no check by a second person: the claims of Lemma 6.9.1, part 1, on $\Omega$, on the completions and on $d(F_n)$ and $d(E_n)$; the rescaling of the valuation in Lemma 6.9.1, part 2, and Lemma 6.9.1, part 3; Step 2 of the proof of Proposition 6.9.5, which follows a remark of the check; the Krasner step in the form of Step 1 of Proposition 6.9.8, the use of Lemma 3.55.5, part 2, in its Step 4, and the general field $B$; the detailed proof of Corollary 6.9.10; the proof of Proposition 6.9.13 as written; the proof of Proposition 6.9.14 through Proposition 6.9.8 with $B = F$; and the second paragraph of Remark 6.9.15. After the text was written, the whole section had one more reading line by line by a reader of the project who did not write it, and no false step was found. The status lines of the statements do not count this reading.
- The quoted inputs are Theorem 6.9.2 of Temkin and Theorem 6.9.4 of Knaf and Kuhlmann, with the text after Theorem 2.6.5 on the absolute inertia field. The proofs in the papers were not checked line by line. Theorem 6.9.3 is quoted and not used in the proofs. The standard facts (A1) to (A6) and the fact that a valuation and a positive multiple of it give the same henselizations are used without proof.
- Section 7.4 now gives the full proofs of the numbered statements of this section, and the notes above on repairs and new parts refer to those proofs.
- Remark 6.9.15, second paragraph, depends on Lemma 3.50.10 and on Proposition 3.50.7, and so on Theorem 3.47.2.
- Problem 6.8.16, Problem 6.1.2, the conditions (A$_j$) and (G$_n$)($x$) for a fixed $x$, and the descent from $K.F^{p^n}$ to $F$ are open.
- Most numbered statements of this section are in Lean in the form of the matching statements of Section 7.4 (the declarations named there). Theorems 6.9.2 and 6.9.4 enter Lean as named hypotheses. Proposition 6.9.8 is in Lean in full (tamnd/singularity-lean#916), with the named hypothesis for Theorem 6.9.4. Theorem 6.9.9 is in Lean in the case $d = m + 1$ (tamnd/singularity-lean#923, tamnd/singularity-lean#928), with the named hypotheses for Theorems 6.9.2 and 6.9.4. Proposition 6.9.14 is in Lean in full (tamnd/singularity-lean#929), with the named hypothesis for Theorem 6.9.4. The perturbation of generators that they use, Theorem 3.52.6, is proved in Lean (tamnd/singularity-lean#935). Theorem 6.9.3 and Remarks 6.9.15 and 6.9.16 are not in Lean. The map has no nodes for these statements yet.

### Notes and references

The proof of Theorem 6.9.9, now given as Theorem 7.4.19, follows the proof of Temkin for transcendence defect one, in the form of [Tem13, Theorem 3.2.6] and of Step 2 of the proof of [Tem13, Theorem 3.3.1]. The theorem of Knaf and Kuhlmann gives the field of constants $l_0$ in the henselization of a field $k(y)$. The perturbation theorem of Section 3.52, with the bound of Theorem 6.8.12, gives the descent inside the henselization. We know no source for Theorem 6.9.9 and Proposition 6.9.14 in this form. This was not checked against the literature in full, and it does not show that they are new.

- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), 65 to 119, arXiv 0804.1554. Used: Theorem 3.2.6 (Theorem 6.9.2) and the notions on p. 9, 32, 33 and 38 of the arXiv version, in Proposition 6.9.5. Step 2 of the proof of Theorem 3.3.1 is quoted in Theorem 6.9.3 and not used.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. (4) 38 (2005), 833 to 846, arXiv math/0304159. Used: Theorem 3.4 (Theorem 6.9.4, which is Theorem 2.6.5), in Lemma 6.9.7.
- F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. 234 (2019), arXiv 1701.05508. Not used in the proofs. Named in Remark 6.9.16 through Remark 6.8.17.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions, henselizations and algebraic closures, through (F1), (F2), (F4), (F5), (F6) and the facts (a) and (b) of Section 3.45.
- [Mat] H. Matsumura, Commutative Ring Theory. Used: Section 26 ($p$-bases), through (F3), Lemma 3.55.5, Lemma 6.2.1 and Lemma 6.2.2.
