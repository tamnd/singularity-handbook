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

This statement is not in Lean.

*Proof.* (1) The map $\varphi_n$ is a ring map of $\Omega$ to itself, and it is injective. It is onto, because $\Omega$ is perfect. We have $\nu(\varphi_n(a)) = p^n\nu(a)$, so $\nu(\varphi_n(a) - \varphi_n(b)) = \nu((a - b)^{p^n}) = p^n\nu(a - b)$. So $\varphi_n$ and its inverse are continuous. The field $k$ is perfect, so $\varphi_n(k) = k$. So $\varphi_n(k(u)) = k(x) = K$, and $\varphi_n(F(u)) = F^{p^n}(x) = E_n$.

Let $L \subseteq \Omega$ be in the Setting. The map $\varphi_n$ is an isomorphism of $L$ onto $\varphi_n(L)$ that maps $k$ onto $k$. So $\varphi_n(L)$ is finitely generated over $k$, and $\operatorname{trdeg}_k\varphi_n(L) = m + 1$. Its value group is $p^n\Gamma_L$, a nonzero subgroup of $\mathbb{R}$ of rational rank $m$. The map $\varphi_n$ maps the valuation ring and the maximal ideal of $L$ onto those of $\varphi_n(L)$, so it gives an isomorphism of the residue fields. It maps the residue field $k$ of $L$ onto $k$. So $\varphi_n(L)$ is in the Setting. The field $F_n$ is a finite extension of $F$, because $u_i^{p^n} = x_i \in F$. So $F_n$ is in the Setting by the remark after the Setting in Section 3.50, and so is $E_n = \varphi_n(F_n)$.

The field $\hat K(u)$ is finite over the complete field $\hat K$, so it is complete by (F1), and it is closed in $\Omega$. It contains $K_n$, and it lies in $\hat K_n$, because $\hat K \subseteq \hat K_n$ and $u \in K_n$. So $\hat K_n = \hat K(u)$. In the same way $\hat F_n = \hat F(u)$. A homeomorphism maps the closure of a set onto the closure of its image. So $\varphi_n(\hat K_n) = \hat K$ and $\varphi_n(\hat F_n) = \hat E_n$.

Let $\bar F$ be the algebraic closure of $\hat F$ in $\Omega$. It is algebraically closed, and $\Omega$ is its completion. The field $\hat F_n = \hat F(u)$ is finite over $\hat F$. The field $F$ is finite over $E_n$, because $F$ is finitely generated over $k$ and $F^{p^n} \subseteq E_n$. Write $F = E_n(a_1, \dots, a_r)$. The field $\hat E_n(a_1, \dots, a_r)$ is finite over $\hat E_n$, so it is closed in $\Omega$ by (F1). It contains $F$ and lies in $\hat F$, so it is $\hat F$. So $\hat F$ is finite over $\hat E_n$. So $\bar F$ is algebraic over $\hat F_n$ and over $\hat E_n$, and it contains both fields, because each element of $\Omega$ that is algebraic over $\bar F$ lies in $\bar F$. So $\bar F$ is an algebraic closure of $\hat F_n$ and of $\hat E_n$, and $\Omega$ is its completion.

Last, $\hat F_n$ is finite over $\hat F$, so $d(F_n) = d$ by Lemma 6.2.1. The map $\varphi_n$ is an isomorphism of fields of $\hat F_n$ onto $\hat E_n$, so $[\hat E_n : \hat E_n^p] = [\hat F_n : \hat F_n^p]$, and $d(E_n) = d$.

(2) Let $\iota_H : E^h \to H$ and $\iota : E^h \to \Omega$ be the embeddings over $E$ that respect the valuations (fact (a) of Section 3.45). The composite of $\iota_H$ with the inclusion $H \subseteq \Omega$ is an embedding of $E^h$ in $\Omega$ over $E$ that respects the valuations. By the uniqueness in fact (a), it is $\iota$. So $h_H(E) = \iota_H(E^h) = \iota(E^h) = h_\Omega(E)$.

For the second claim, let $w = p^n\nu$ on $\Omega$. The valuations $w$ and $\nu$ have the same valuation ring. Henselian fields, henselizations and embeddings that respect the valuations depend only on the valuation ring. We use this standard fact without proof. So $(\Omega, w)$ is henselian, and the henselization of $E$ in $(\Omega, w)$ is $h_\Omega(E)$. We have $\nu \circ \varphi_n = w$. Lemma 3.52.1, part 3, for $(H, w) = (\Omega, w)$, $(H_2, w_2) = (\Omega, \nu)$, $\varphi = \varphi_n$ and $E_1 = E$, gives $\varphi_n(h_\Omega(E)) = h_\Omega(\varphi_n(E))$.

(3) Assume that HR($L$) holds with $(y, t)$. Then there is an embedding $\tau$ of $L$ in $k(y, t)^h$ over $k(y, t)$ that respects the valuations. Lemma 3.52.1, part 4, for $H = \Omega$, $E_1 = k(y, t)$ and $E_2 = L$, gives $L \subseteq h_\Omega(k(y, t))$. Conversely, assume that the values of $y$ are linearly independent over $\mathbb{Q}$ and $L \subseteq h_\Omega(k(y, t))$. The field $h_\Omega(k(y, t))$ with the inclusion of $k(y, t)$ is a henselization of $k(y, t)$, as the proof of Lemma 3.52.1 shows. So by fact (a) there is an embedding of $h_\Omega(k(y, t))$ in $k(y, t)^h$ over $k(y, t)$ that respects the valuations. Its restriction to $L$ is the embedding that HR($L$) asks for. Also $k(y, t) \subseteq L$, because $y$ and $t$ lie in $L$.

(4) We have $\nu(\varphi_n(y_i)) = p^n\nu(y_i)$, so the values of $\varphi_n(y)$ are linearly independent over $\mathbb{Q}$ if and only if those of $y$ are. Since $\varphi_n(k) = k$, we have $\varphi_n(k(y, t)) = k(\varphi_n(y), \varphi_n(t))$. The map $\varphi_n$ is bijective. So by part 2, $L \subseteq h_\Omega(k(y, t))$ if and only if $\varphi_n(L) \subseteq h_\Omega(k(\varphi_n(y), \varphi_n(t)))$. The fields $L$ and $\varphi_n(L)$ are in the Setting by part 1. So part 3 for both fields gives the claim. The last claim is the case $L = F_n$, because $\varphi_n(F_n) = E_n$ and $\varphi_n$ maps $F_n$ onto $E_n$.

(5) The field $F$ is algebraic over $K(t)$, and $\operatorname{trdeg}_kF = m + 1$, so $t$ is transcendental over $K$. The field $K_n$ is algebraic over $K$, so $t$ is transcendental over $K_n$. Write $F = K(t)(a_1, \dots, a_r)$. Then $F_n = K_n(t)(a_1, \dots, a_r)$. Each $a_i$ is separable over $K(t) \subseteq K_n(t)$, so it is separable over $K_n(t)$. So $F_n | K_n(t)$ is finite and separable. The map $\varphi_n$ is an isomorphism of fields of $F_n$ onto $E_n$, and it maps $K_n(t)$ onto $K(t^{p^n})$. So $E_n | K(t^{p^n})$ is finite and separable. The element $t^{p^n}$ lies in $E_n$. $\square$

### Three quoted theorems

We quote two statements of Temkin [Tem13]. The page numbers are those of the arXiv version of [Tem13]. In the quotes the letters $k$, $x$, $g$, $C$, $\overline C$, $n$ and $l_i$ are those of the paper, and they are not the letters of this handbook. We first quote the notions that the statements use. In [Tem13, p. 9] an analytic field is a field that is complete with respect to a real valuation, written as an absolute value $|\cdot|$. For a valued field of rank one in this handbook we take $|a| = e^{-\nu(a)}$. An extension $l/k$ of analytic fields is transcendentally immediate if the extension of the residue fields is algebraic and $|l^\times|/|k^\times|$ is a torsion group [Tem13, p. 9]. For a point $x$ of an analytic curve, $\mathcal{H}(x)$ is its completed residue field. On terminal points [Tem13, p. 38]: "$x \in C$ is a terminal point if it is either of type 4 or of type 1. Thus, $x$ is terminal if and only if $\mathcal{H}(x)/k$ is transcendentally immediate." In Definition 3.1.2 [Tem13, p. 32], "the number $\min_{x \in X}[\mathcal{H}(x) : k]$" is the $k$-degree of $X$, and "$X$ is called split if its degree is 1, i.e. $X$ has a $k$-point". An $l$-split disc is a disc that is "(i.e. is defined over $l$ and split)" [Tem13, p. 33].

**Theorem 6.9.2 (Temkin [Tem13, Theorem 3.2.6], quoted).** "Let $k$ be an equicharacteristic analytic field, $g : \overline C \to C$ be a morphism of rig-smooth $k$-analytic curves and $x \in C$ be a terminal point with a finite fiber $g^{-1}(x) = \{x_1, \dots, x_n\}$. Then there exists a finite purely inseparable extension $k'/k$, finite separable $k'$-fields $l_1, \dots, l_n$ and an affinoid neighborhood $C'$ of $x$ such that each $C'_i \otimes_k k'$ is isomorphic to an $l_i$-split disc, where $C'_i$ is the connected component of $g^{-1}(C')$ that contains $x_i$." [Tem13, p. 42]

Status: quoted. A reader of the project who did not write this text compared the quote with the paper, and checked line by line that the hypotheses hold in the proof of Proposition 6.9.5. The proof in the paper was not checked line by line.

This statement is not in Lean.

The theorem in [Tem13] has two more sentences. The first one is on points that are not critical. The second one says that $k'$ can be chosen inside a given dense subfield of the completed perfection. We do not quote them, and we do not use them. Step 2 of the proof of Proposition 6.9.5 puts $k'$ in a field of our form without the second sentence.

**Theorem 6.9.3 (Temkin, Step 2 of the proof of [Tem13, Theorem 3.3.1], quoted).** Section 3.3 of [Tem13] has these hypotheses [Tem13, p. 44]: "Throughout this section $k$ is a valued field of height 1 and positive characteristic $p$, and $S = \operatorname{Spec}(k^\circ)$ ... Let $K/k$ be a finitely generated extension of valued fields of transcendence degree one ... We assume that $K$ is of height one and that the extension $K/k$ is transcendentally immediate." Step 2 of the proof of Theorem 3.3.1 says [Tem13, p. 45]: "Since $k^{1/p^\infty}$ is dense in $(\hat k)^{1/p^\infty}$, Theorem 3.2.6 also states that we can choose $\bar l$ of the form $\hat l$ for a finite purely inseparable extension $l/k$".

Status: quoted. A reader of the project who did not write this text compared the quote with the paper. It is not used in the proofs.

This statement is not in Lean.

So the extension of the base in this step of Temkin is already finite and purely inseparable. Proposition 6.9.5 follows this step for the extension $F | K$, and it gives the extension of the base in the form $\hat K_n$.

**Theorem 6.9.4 (Knaf and Kuhlmann [KK05, Theorem 3.4], quoted).** "Assume that $(F|K, P)$ is a valued function field without transcendence defect such that $FP|KP$ is a separable extension, $(K, P)$ is a defectless field and $v_PF/v_PK$ is torsion-free. Then $(F|K, P)$ is inertially generated, by which we mean that there is a transcendence basis $T = \{x_1, \dots, x_\rho, y_1, \dots, y_\tau\}$ such that a) $v_PF = v_PK \oplus \mathbb{Z}v_Px_1 \oplus \dots \oplus \mathbb{Z}v_Px_\rho$, b) $y_1P, \dots, y_\tau P$ is a separating transcendence basis of $FP|KP$, c) $(F, P)$ lies in the absolute inertia field of $(K(T), P)$."

Status: quoted. It is Theorem 2.6.5 of this handbook. The paper adds that c) holds for each $T$ with a) and b). A reader of the project who did not write this text compared the quote with the paper. The proof in the paper was not checked line by line.

This statement is not in Lean.

The text after Theorem 2.6.5 says: "If the residue field is algebraically closed, then the absolute inertia field of $K(T)$ is its henselization." We use the notions of a defectless field and of a valued function field without transcendence defect of Volume 5, Section 2.2. There a trivially valued field is defectless.

### Standard facts on analytic curves

The proof of Proposition 6.9.5 uses these standard facts of the theory of analytic spaces and of fields. We state them in the form that we use. We do not prove them, and we did not check them against a textbook. Let $F | K$ be separable, and let $n \ge 0$.

- (A1) There is a $K$-algebra $A \subseteq F$ of finite type with fraction field $F$ such that $X = \operatorname{Spec}A$ is smooth over $K$ of relative dimension 1.
- (A2) For $X$ as in (A1), the analytic space $C = (X \otimes_K \hat K)^{\mathrm{an}}$ is a rig-smooth $\hat K$-analytic curve.
- (A3) The map $A \otimes_K \hat K \to \hat F$, $a \otimes c \mapsto ac$, together with the absolute value $|b| = e^{-\nu(b)}$ of $\hat F$, gives a point $x_\nu$ of $C$, and $\mathcal{H}(x_\nu) = \hat F$ as a field over $\hat K$. An affinoid domain of $C$ that contains $x_\nu$ gives the same field $\mathcal{H}(x_\nu)$.
- (A4) Let $D$ be an affinoid domain of $C$ that contains $x_\nu$. Then $D \otimes_{\hat K}\hat K_n$ has exactly one point $x'$ over $x_\nu$, and $\mathcal{H}(x')$ is isomorphic to $\hat F_n = \hat F(u)$ over $\hat K_n$. If $\hat K \subseteq k' \subseteq \hat K_n$, then $D \otimes_{\hat K}\hat K_n = (D \otimes_{\hat K}k') \otimes_{k'}\hat K_n$.
- (A5) Let $k'$ be a field with $\hat K \subseteq k' \subseteq \hat K_n$, and let $l'$ be a finite separable field extension of $k'$. Then $l = l' \otimes_{k'}\hat K_n$ is a field, finite and separable over $\hat K_n$, and the base change by $k' \to \hat K_n$ of an $l'$-split disc is an $l$-split disc.
- (A6) Let $D$ be an $l$-split disc with the coordinate $T$, seen as a $\hat K_n$-analytic space, and let $x'$ be a point of $D$. Then $l$ embeds in $\mathcal{H}(x')$ over $\hat K_n$, and $\mathcal{H}(x')$ is the closure of $l(T(x'))$, where $T(x')$ is the image of $T$ in $\mathcal{H}(x')$.

### The split disc

**Proposition 6.9.5 (the split disc).** Let $F | K$ be separable, and assume that $F \not\subseteq C_x$. Then there is $n_0 \ge 0$ with this property. For each $n \ge n_0$ there are a field $l$ with $\hat K_n \subseteq l \subseteq \hat F_n$ that is finite and separable over $\hat K_n$, and an element $T \in \hat F_n$ that is transcendental over $l$, such that $\hat F_n$ is the closure of $l(T)$ and $\operatorname{dist}(T, \tilde l) < \infty$.

Status: a claim with a written proof, with the quoted input of Theorem 6.9.2 and the standard facts (A1) to (A6). It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. Step 2 of the proof follows a remark of that check, and it is written here with no check by a second person. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* Step 1: the hypotheses of Theorem 6.9.2. Take the field $\hat K$ for $k$, the curve $C$ of (A2) for $C$ and for $\overline C$, the identity for $g$, and $x_\nu$ of (A3) for $x$. The field $\hat K$ is complete with respect to the valuation $\nu$ of rank one, so it is an analytic field with $|a| = e^{-\nu(a)}$. It has the characteristic $p$, and its residue field $k$ has the characteristic $p$. So it is equicharacteristic. The curve $C$ is rig-smooth by (A1) and (A2). By (A3), $\mathcal{H}(x_\nu) = \hat F$. By Lemma 3.45.5, part 2, $\hat F$ has the value group $\Gamma_F$ and the residue field $k$, and $\hat K$ has the value group $\Gamma_0$ and the residue field $k$. So the extension of the residue fields is trivial, and $|\hat F^\times|/|\hat K^\times|$ is isomorphic to $\Gamma_F/\Gamma_0$, which is a torsion group. So $\hat F/\hat K$ is transcendentally immediate, and $x_\nu$ is terminal by the sentence of [Tem13, p. 38] that we quote before Theorem 6.9.2. The fibre of the identity over $x_\nu$ is the single point $x_\nu$. So Theorem 6.9.2 applies with $n = 1$ in its notation. It gives a finite purely inseparable extension $k'$ of $\hat K$, a finite separable extension $l'$ of $k'$, and an affinoid neighbourhood $C'$ of $x_\nu$ such that $C'_1 \otimes_{\hat K}k'$ is isomorphic to an $l'$-split disc. Here $C'_1$ is the connected component of $C'$ that contains $x_\nu$.

Step 2: the field $k'$. The field $k'$ is algebraic over $\hat K$, and $\Omega$ is algebraically closed. So there is an embedding of $k'$ in $\Omega$ over $\hat K$, and we take $k' \subseteq \Omega$. The extension $k' | \hat K$ is finite and purely inseparable. So it is generated by finitely many elements, and a power $a^{p^e}$ of each generator $a$ lies in $\hat K$. So there is $n_0$ with $a^{p^{n_0}} \in \hat K$ for each $a \in k'$. That is, $\varphi_{n_0}(k') \subseteq \hat K$. By Lemma 6.9.1, part 1, $\hat K = \varphi_{n_0}(\hat K_{n_0})$, and $\varphi_{n_0}$ is injective. So $k' \subseteq \hat K_{n_0}$. For $n \ge n_0$ we have $K_{n_0} \subseteq K_n$, so $k' \subseteq \hat K_n$. This step does not use the second sentence of [Tem13, Theorem 3.2.6] that we do not quote.

Step 3: the disc. Fix $n \ge n_0$. By (A4) and (A5), $C'_1 \otimes_{\hat K}\hat K_n = (C'_1 \otimes_{\hat K}k') \otimes_{k'}\hat K_n$ is isomorphic to an $l$-split disc $D$, with $l = l' \otimes_{k'}\hat K_n$ finite and separable over $\hat K_n$. Let $x'$ be the point of $C'_1 \otimes_{\hat K}\hat K_n$ over $x_\nu$. By (A3) and (A4), $\mathcal{H}(x')$ is isomorphic to $\hat F_n$ over $\hat K_n$. By (A6), $l$ embeds in $\mathcal{H}(x')$ over $\hat K_n$, and $\mathcal{H}(x')$ is the closure of $l(T(x'))$ for the coordinate $T$ of $D$. We carry $l$ and $T(x')$ to $\hat F_n$ by the isomorphism. We get a field $l$ with $\hat K_n \subseteq l \subseteq \hat F_n$ that is finite and separable over $\hat K_n$, and an element $T \in \hat F_n$, such that $\hat F_n$ is the closure of $l(T)$.

Step 4: the two exclusions. The field $K_n$ is algebraic over $K$, so $K_n \subseteq \tilde K$ and $\hat K_n \subseteq C_x$. The field $l$ is algebraic over $\hat K_n$, and $C_x$ is algebraically closed, so $l \subseteq C_x$ and $\tilde l \subseteq C_x$. Assume that $T$ is algebraic over $l$. Then $T \in \tilde l \subseteq C_x$. Assume that $\operatorname{dist}(T, \tilde l) = \infty$. Then $T$ lies in the closure of $\tilde l$, so $T \in C_x$, because $C_x$ is closed. In both cases $l(T) \subseteq C_x$, so $\hat F_n \subseteq C_x$, and $F \subseteq C_x$. This contradicts the hypothesis. So $T$ is transcendental over $l$, and $\operatorname{dist}(T, \tilde l) < \infty$. $\square$

### Moving the coordinate and the field of constants

**Lemma 6.9.6 (moving the coordinate).** Let $l \subseteq \Omega$ be a subfield, let $T \in \Omega$ with $\rho = \operatorname{dist}(T, \tilde l) < \infty$, and let $L$ be the closure of $l(T)$. Let $T' \in L$ with $\nu(T' - T) > \rho$. Then $T$ and $T'$ are transcendental over $l$, the closure of $l(T')$ is $L$, and $\operatorname{dist}(T', \tilde l) = \rho$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* If $T' = T$, there is nothing to prove, apart from the first claim, which we show for $T$ now. If $T$ were algebraic over $l$, then $T \in \tilde l$ and $\rho = \infty$. So $T$ is transcendental over $l$. Let $T' \ne T$, and put $h = T' - T$ and $\delta = \nu(h) - \rho > 0$. For $c \in \tilde l$ we have $\nu(T - c) \le \rho < \nu(h)$, so $\nu(T' - c) = \nu(T - c)$. So $\operatorname{dist}(T', \tilde l) = \rho$, and $T'$ is transcendental over $l$ as above.

Let $f \in l[X]$ be nonzero. The field $\tilde l$ is algebraically closed, so $f = a\prod_{i = 1}^r(X - c_i)$ with $a \in l^\times$ and $c_i \in \tilde l$. Then
$$f(T') = f(T)\prod_{i = 1}^r\Big(1 + \frac{h}{T - c_i}\Big) = f(T)\sum_{S \subseteq \{1, \dots, r\}}\prod_{i \in S}\frac{h}{T - c_i}.$$
Each factor has the value $\nu(h) - \nu(T - c_i) \ge \nu(h) - \rho = \delta$. So each term with $S \ne \emptyset$ has a value at least $\nu(f(T)) + \delta$, and
$$\nu(f(T') - f(T)) \ge \nu(f(T)) + \delta.$$
In particular $\nu(f(T')) = \nu(f(T))$.

Let $\sigma : l(T) \to l(T')$ be the isomorphism over $l$ with $\sigma(T) = T'$. It exists because $T$ and $T'$ are transcendental over $l$. Let $w = f(T)/g(T)$ with $f, g \in l[X]$ and $g \ne 0$. Then
$$\sigma(w) - w = \frac{(f(T') - f(T))g(T) - f(T)(g(T') - g(T))}{g(T)g(T')}.$$
The numerator has a value at least $\nu(f(T)) + \nu(g(T)) + \delta$, and the denominator has the value $2\nu(g(T))$. So $\nu(\sigma(w) - w) \ge \nu(w) + \delta$, and $\nu(\sigma(w)) = \nu(w)$. So $\nu(\sigma(a) - \sigma(b)) = \nu(a - b)$ for $a, b \in l(T)$. So $\sigma$ extends by continuity to an embedding of fields $\hat\sigma$ of $L$ in the closure $L'$ of $l(T')$, with $\nu(\hat\sigma(w) - w) \ge \nu(w) + \delta$ for each $w \in L$. For $w \ne 0$ this follows from a sequence in $l(T)$ with the limit $w$, whose terms have the value $\nu(w)$ from some index on. The field $L$ is closed and contains $l$ and $T'$, so $L' \subseteq L$.

Let $w \in L$. Put $w_0 = w$ and $w_{i+1} = w_i - \hat\sigma(w_i)$. Then $w_i \in L$, and $\nu(w_{i+1}) \ge \nu(w_i) + \delta$, so $\nu(w_i) \ge \nu(w) + i\delta$. We have $\sum_{i < N}\hat\sigma(w_i) = \sum_{i < N}(w_i - w_{i+1}) = w - w_N$, and $w_N \to 0$. The partial sums lie in the closed field $L'$, so $w \in L'$. So $L' = L$. $\square$

**Lemma 6.9.7 (Abhyankar subfields).** Let $n \ge 0$, and let $l_0 \subseteq \Omega$ be a field that is finite over $K_n$. Then there is $y \in l_0^m$ such that $y$ is algebraically independent over $k$, the values $\nu(y_1), \dots, \nu(y_m)$ are linearly independent over $\mathbb{Q}$, and $l_0 \subseteq h_\Omega(k(y))$.

Status: a claim with a written proof, with the quoted input of Theorem 6.9.4 and of the text after Theorem 2.6.5. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* Give $l_0$ the restriction of $\nu$. The valuation is trivial on $k$ (Definition 3.45.1, part 1). The field $l_0$ is finitely generated over $k$, and $\operatorname{trdeg}_kl_0 = m$, because $l_0$ is algebraic over $K$. We apply Theorem 6.9.4 to the valued function field $l_0 | k$. The value group $\Gamma_{l_0}$ contains $\Gamma_0$, and $\Gamma_{l_0}/\Gamma_0$ is finite by the fundamental inequality (F4), because $l_0$ is finite over $K$. So $\Gamma_{l_0}$ has the rational rank $m$. The residue field of $l_0$ lies in the residue field $k$ of $\Omega$, so it is $k$. So $\operatorname{rr}(\Gamma_{l_0}/0) + \operatorname{trdeg}(k/k) = m = \operatorname{trdeg}(l_0/k)$, and $l_0 | k$ has no transcendence defect. The extension $k | k$ of the residue fields is separable. The field $k$ with the trivial valuation is defectless (Volume 5, Section 2.2). The group $\Gamma_{l_0}/0 = \Gamma_{l_0} \subseteq \mathbb{R}$ is torsion free. So Theorem 6.9.4 gives a transcendence basis $\{y_1, \dots, y_\rho, y'_1, \dots, y'_\tau\}$ of $l_0 | k$ with the properties a), b) and c). By b), $y'_1, \dots, y'_\tau$ have residues that are a transcendence basis of $k | k$, so $\tau = 0$. So $\rho = m$. By a), $\Gamma_{l_0} = \mathbb{Z}\nu(y_1) \oplus \dots \oplus \mathbb{Z}\nu(y_m)$, so the values $\nu(y_i)$ are linearly independent over $\mathbb{Z}$, and so over $\mathbb{Q}$. By c), $l_0$ lies in the absolute inertia field of $k(y)$. The residue field $k$ of $k(y)$ is algebraically closed, so this field is the henselization of $k(y)$, by the text after Theorem 2.6.5. So there is an embedding of $l_0$ in $k(y)^h$ over $k(y)$ that respects the valuations. Lemma 3.52.1, part 4, for $H = \Omega$, $E_1 = k(y)$ and $E_2 = l_0$, gives $l_0 \subseteq h_\Omega(k(y))$. $\square$

### HR after a finite extension inside the henselization

**Proposition 6.9.8 (HR for a finite extension of $F_n$).** Let $F | K$ be separable, and let $n \ge 0$. Let $l$ be a field with $\hat K_n \subseteq l \subseteq \hat F_n$ that is finite and separable over $\hat K_n$, and let $T \in \hat F_n$ with $\rho = \operatorname{dist}(T, \tilde l) < \infty$, such that $\hat F_n$ is the closure of $l(T)$. Let $B$ be a field with $F \subseteq B \subseteq F_n$ such that $T$ lies in the closure of $B$, and put $H = h_\Omega(F_n)$. Then there are $T' \in B$ with $\nu(T' - T) > \rho$, a field $F'$ with $F_n \subseteq F' \subseteq H$ and $[F' : F_n] < \infty$, and $y \in F'^m$ with values that are linearly independent over $\mathbb{Q}$, such that
$$k(y, T') \subseteq F' \subseteq h_\Omega(k(y, T')) = H.$$
So HR($F'$) holds with $(y, T')$.

Status: a claim with a written proof, with the quoted input of Lemma 6.9.7. The argument for $B = F_n$ had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. These parts are written here and had no check by a second person: the general field $B$, the Krasner step in the form below, and the use of Lemma 3.55.5, part 2, in Step 4. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* Step 1: the field $l_0$. We find a field $l_0 \subseteq l$ that is finite and separable over $K_n$, with $l = \hat K_n(l_0)$, such that $l$ is the closure of $l_0$. If $l = \hat K_n$, put $l_0 = K_n$. Otherwise let $r = [l : \hat K_n] \ge 2$. The extension is finite and separable, so $l = \hat K_n(b)$ for some $b$. Let $g = \sum_ja_jX^j$ be the minimal polynomial of $b$ over $\hat K_n$, with $a_r = 1$, and let $b = \alpha_1, \alpha_2, \dots, \alpha_r$ be its roots in $\Omega$. They are distinct, because $b$ is separable. Put $\kappa' = \max_{i \ge 2}\nu(b - \alpha_i)$. The field $K_n$ is dense in $\hat K_n$. So there is a monic polynomial $g_0 = \sum_ja'_jX^j \in K_n[X]$ of degree $r$ with $\nu(a'_j - a_j) + j\nu(b) > r\kappa'$ for each $j < r$. As in the proof of Volume 5, Lemma 4.10.2, part 3 (the separable case), $g_0(b) = \sum_{j < r}(a'_j - a_j)b^j$ has a value larger than $r\kappa'$. Write $g_0 = \prod_{i = 1}^r(X - \beta_i)$ in $\Omega[X]$. Then $\sum_i\nu(b - \beta_i) > r\kappa'$, so there is a root $\beta$ of $g_0$ with $\nu(b - \beta) > \kappa'$. The field $\hat K_n$ is complete of rank one, so it is henselian (fact (b) of Section 3.45). Krasner's lemma, Volume 5, Lemma 4.10.1, for $H = \hat K_n$, $\alpha = b$ and $\beta$, gives $\hat K_n(b) \subseteq \hat K_n(\beta)$. The degree of $\beta$ over $\hat K_n$ is at most $r$, so $\hat K_n(\beta) = l$. So $\beta \in l$, and $g_0$ is the minimal polynomial of $\beta$ over $\hat K_n$. So $g_0$ is irreducible over $K_n$. The element $\beta \in l$ is separable over $\hat K_n$, so $g_0$ has distinct roots, and $\beta$ is separable over $K_n$. Put $l_0 = K_n(\beta)$. It is finite and separable over $K_n$, and $l_0 \subseteq l \subseteq \hat F_n$. The field $l$ is finite over $\hat K_n$, so it is closed by (F1). The closure of $l_0$ contains $\hat K_n$ and $\beta$, so it contains $l$. So $l$ is the closure of $l_0$.

Lemma 4.10.1 is stated in Volume 5 for the field $\Omega$ of that section. Its proof uses only that $\Omega$ is an algebraically closed valued field that contains $H$, that $H(\beta)$ is henselian, and that the valuation of $H(\beta)$ has exactly one extension to its algebraic closure in $\Omega$ (fact (b)). These facts hold for our field $\Omega$.

Step 2: $l_0 \subseteq H$. The field $\hat F_n$ is complete of rank one, so it is henselian by (F5), and $H \subseteq \hat F_n$ by Lemma 3.52.1, part 1. So $F_n \subseteq H \subseteq H(l_0) \subseteq \hat F_n$, and $H$ is dense in $H(l_0)$ by Lemma 3.45.5, part 3. The extension $H(l_0) | H$ is finite and separable, because $l_0$ is separable over $K_n \subseteq H$. By (F2) there is an embedding of $H(l_0)$ in $H^h$ over $H$ that respects the valuations. Lemma 3.52.1, part 4, for $H = \Omega$, $E_1 = H$ and $E_2 = H(l_0)$, gives $H(l_0) \subseteq h_\Omega(H)$. The field $H$ is henselian by Lemma 3.52.1, part 1, so $h_\Omega(H) \subseteq H$ by the same part. So $l_0 \subseteq H$.

Step 3: the element $T'$. Let $t \in F$ be such that $F | K(t)$ is finite and separable. Put $M' = F_n(l_0)$. Then $F_n \subseteq M' \subseteq H$, and $M'$ is finite over $F_n$. By Lemma 6.9.1, part 5, $F_n | K_n(t)$ is finite and separable, and $l_0(t) | K_n(t)$ is finite and separable. So $M' | k(u, t)$ is finite and separable, because $K_n(t) = k(u, t)$. The family $(u, t)$ is algebraically independent over $k$, and $k(u, t) = k(u, t)^p(u, t)$, because $k$ is perfect. So $(u, t)$ is a $p$-basis of $k(u, t)$ by Lemma 3.55.5, part 2. By Lemma 6.2.2, $(u, t)$ is a $p$-basis of $M'$. Put $N = M'^p(u)$. Then $[N : M'^p] = p^m$ and $[M' : M'^p] = p^{m+1}$, so $[M' : N] = p$. By Lemma 3.55.5, part 2, $u$ is a $p$-basis of $K_n = k(u)$, and by Lemma 6.2.2 it is a $p$-basis of $l_0$. So $l_0 = l_0^p(u) \subseteq N$. We have $B \not\subseteq N$. Indeed, $B(u) \supseteq F(u) = F_n$. If $B \subseteq N$, then $F_n \subseteq N$, so $M' = F_n(l_0) \subseteq N$, and this contradicts $[M' : N] = p$.

The element $T$ lies in the closure of $B$. Take $T'_0 \in B$ with $\nu(T'_0 - T) > \rho$. If $T'_0 \notin N$, put $T' = T'_0$. Otherwise take $s \in B$ with $s \notin N$. Let $c = x_1$ if $\nu(x_1) > 0$, and $c = x_1^{-1}$ if $\nu(x_1) < 0$. We have $\nu(x_1) \ne 0$, because $\nu(x_1)$ is linearly independent over $\mathbb{Q}$. Take $e \ge 1$ with $pe\nu(c) + \nu(s) > \rho$, and put $T' = T'_0 + c^{pe}s$. Then $T' \in B$, because $c \in F \subseteq B$. We have $c^{pe} \in M'^p \subseteq N$ and $c \ne 0$, so $c^{pe}s \notin N$, and $T' \notin N$. Also $\nu(T' - T) \ge \min(\nu(T'_0 - T), \nu(c^{pe}s)) > \rho$. In both cases $T' \in B$, $T' \notin N$ and $\nu(T' - T) > \rho$.

Step 4: $M'$ is separable over $l_0(T')$. The element $T'$ does not lie in $N$, and $[M' : N] = p$, so $M' = N(T') = M'^p(u, T')$. The field $M'$ is finitely generated over $k$ with $\operatorname{trdeg}_kM' = m + 1$. By Lemma 3.55.5, part 2, $(u, T')$ is a separating transcendence basis of $M' | k$. So $M' | k(u, T')$ is finite and separable. Put $M = l_0(T')$. Then $k(u, T') \subseteq M \subseteq M'$, so $M' | M$ is finite and separable.

Step 5: $M$ is dense in $M'$. The closure of $M$ contains the closure $l$ of $l_0$, and it contains $T'$. So it contains the closure of $l(T')$. We have $T' \in B \subseteq F_n \subseteq \hat F_n$, $\hat F_n$ is the closure of $l(T)$, and $\nu(T' - T) > \rho$. By Lemma 6.9.6, the closure of $l(T')$ is $\hat F_n$. So $M$ is dense in $\hat F_n$, and so it is dense in $M'$ by Lemma 3.45.5, part 3.

Step 6: $h_\Omega(M') = h_\Omega(M)$. By (F2) and Step 5 there is an embedding of $M'$ in $M^h$ over $M$ that respects the valuations. Lemma 3.52.1, part 4, for $H = \Omega$, $E_1 = M$ and $E_2 = M'$, gives $M' \subseteq h_\Omega(M)$ and $h_\Omega(M') = h_\Omega(M)$.

Step 7: the generators. By Lemma 6.9.7 there is $y \in l_0^m$ with values that are linearly independent over $\mathbb{Q}$ and $l_0 \subseteq h_\Omega(k(y))$. The field $h_\Omega(k(y, T'))$ is henselian and contains $k(y)$, so it contains $h_\Omega(k(y))$ by Lemma 3.52.1, part 1. So $k(y, T') \subseteq M = l_0(T') \subseteq h_\Omega(k(y, T'))$, and Lemma 3.52.1, part 2, gives $h_\Omega(M) = h_\Omega(k(y, T'))$. We have $F_n \subseteq M' \subseteq H = h_\Omega(F_n)$, so $h_\Omega(M') = H$ by Lemma 3.52.1, part 2. Put $F' = M'$. Then $y \in l_0^m \subseteq F'^m$, $T' \in B \subseteq F'$, and
$$k(y, T') \subseteq F' \subseteq h_\Omega(F') = h_\Omega(M) = h_\Omega(k(y, T')) = H.$$
The field $F'$ is a finite extension of $F_n$, so it is in the Setting, and Lemma 6.9.1, part 3, gives HR($F'$) with $(y, T')$. $\square$

### HR after the extension

**Theorem 6.9.9 (HR after a purely inseparable extension of the base).** Let $(F, \nu)$ be in the Setting, let $x \in F^m$ have values that are linearly independent over $\mathbb{Q}$, put $K = k(x)$, and assume that $F | K$ is separable. Then there is $n_0 \ge 0$ such that HR($F(x^{1/p^n})$) and HR($K.F^{p^n}$) hold for each $n \ge n_0$. If $d \le m$, we can take $n_0 = 0$.

Status: a claim with a written proof, with the quoted inputs of Theorems 6.9.2 and 6.9.4 and the standard facts (A1) to (A6). It had one line by line check inside the project by a reader of the project who did not write it, and the repair of that check is in the proof: the descent from $F'$ to $F_n$ uses Theorems 6.8.12 and 3.52.6 directly. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* We have $F(x^{1/p^n}) = F_n$ and $K.F^{p^n} = E_n$.

The case $d \le m$. Let $n \ge 0$. By Lemma 6.9.1, part 1, $E_n$ is in the Setting with $d(E_n) = d \le m$. Theorem 6.8.3 gives HR($E_n$), and Lemma 6.9.1, part 4, gives HR($F_n$). This case does not use that $F | K$ is separable.

The case $d = m + 1$. By Corollary 6.8.10, $F \not\subseteq C_x$. Let $n_0$ be as in Proposition 6.9.5, and let $n \ge n_0$. Proposition 6.9.5 gives $l$ and $T$, and Proposition 6.9.8 with $B = F_n$ gives $T' \in F_n$, a field $F'$ and $y \in F'^m$ with $h_\Omega(k(y, T')) = H$, where $H = h_\Omega(F_n) = F_n^h$. The family $\zeta = (\zeta_0, \zeta_1, \dots, \zeta_m) = (T', y_1, \dots, y_m) \in H^{m+1}$ is algebraically independent over $k$, because $H$ is algebraic over $k(\zeta)$ and $\operatorname{trdeg}_kH = m + 1$. By Lemma 6.9.1, part 1, $F_n$ is in the Setting with $d(F_n) = m + 1$, and its field $\Omega$ is our field $\Omega$. Theorem 6.8.12 for $F_n$ gives the bound $\Lambda = (\Lambda_0, \dots, \Lambda_m)$ for $(\zeta, \nu)$, with the henselization $L = h_\Omega(k(\zeta)) = H$ of $k(\zeta)$. The field $F_n$ is dense in $H$, because $H \subseteq \hat F_n$. By Lemma 3.45.5, part 4, there are $y'_i \in F_n$ with $\nu(y'_i - y_i) > \max(\Lambda_i, \nu(y_i))$ for $i = 1, \dots, m$. Then $\nu(y'_i) = \nu(y_i)$, so the values of $y'$ are linearly independent over $\mathbb{Q}$. Put $\zeta' = (T', y'_1, \dots, y'_m) \in H^{m+1}$. Then $\nu(\zeta'_0 - \zeta_0) = \infty > \Lambda_0$. Theorem 3.52.6 gives $h_H(k(y', T')) = H$, and $h_H(k(y', T')) = h_\Omega(k(y', T'))$ by Lemma 6.9.1, part 2. So $k(y', T') \subseteq F_n \subseteq h_\Omega(k(y', T'))$, and HR($F_n$) holds with $(y', T')$ by Lemma 6.9.1, part 3. Lemma 6.9.1, part 4, gives HR($E_n$) with $(\varphi_n(y'), \varphi_n(T'))$. $\square$

The proof gives more when $d = m + 1$: for each $n \ge n_0$, HR($F_n$) holds with $(y', T')$ for some $y' \in F_n^m$, and the element $T'$ can be chosen in each field $B$ with $F \subseteq B \subseteq F_n$ whose closure contains the coordinate $T$ of Proposition 6.9.5. Corollary 6.8.13, part 2, also gives HR($F_n$) from HR($F'$), but through Theorem 3.52.13 and Proposition 3.50.7. The proof above uses only Theorems 6.8.12 and 3.52.6 for this step.

### The case F|K not separable

**Corollary 6.9.10 (the case $F | K$ not separable).** Let $(F, \nu)$, $x$ and $K$ be as in Theorem 6.9.9, but do not assume that $F | K$ is separable. Then there is $r \ge 0$ such that $F_r | K_r$ is separable. For each such $r$ there is $n_1 \ge r$ such that HR($F_N$) and HR($E_N$) hold for each $N \ge n_1$.

Status: a claim with a written proof. The argument had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. The proof in the detailed form below is written here, and it had no check by a second person. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* Let $P = \bigcup_rK_r \subseteq \Omega$. We have $K_r = K_{r+1}^p$, because $k = k^p$ and $(x^{1/p^{r+1}})^p = x^{1/p^r}$. So each element of $P$ is a $p$-th power in $P$, and $P$ is perfect. The field $F.P = \bigcup_rF_r$ is finitely generated over $P$, because $F$ is finitely generated over $k$. It has the transcendence degree 1 over $P$, because it is algebraic over $F$ and $P$ is algebraic over $K$. By Lemma 3.55.5, part 1, for the perfect field $P$, $[F.P : (F.P)^p] = p$. Take $t \in F.P$ with $t \notin (F.P)^p$. Then $F.P = (F.P)^p(t)$, and by Lemma 3.55.5, part 2, $F.P | P(t)$ is finite and separable, and $t$ is transcendental over $P$. Let $\theta$ be a primitive element of $F.P$ over $P(t)$, and let $g$ be its minimal polynomial over $P(t)$. It has distinct roots. Let $f_1, \dots, f_q$ generate $F$ over $k$. Each $f_j$ is a rational function of $t$ and $\theta$ with coefficients in $P$. Take $r$ so large that $t, \theta \in F_r$, that $g$ has its coefficients in $K_r(t)$, and that each $f_j$ lies in $K_r(t, \theta)$. This is possible because $P$, $F.P$ and $P(t)$ are the unions of the increasing families $K_r$, $F_r$ and $K_r(t)$. Then $F_r = F.K_r \subseteq K_r(t, \theta) \subseteq F_r$, so $F_r = K_r(t, \theta)$. The element $\theta$ is a root of $g \in K_r(t)[X]$, which has distinct roots. So $\theta$ is separable over $K_r(t)$, and $F_r | K_r(t)$ is finite and separable. The element $t$ is transcendental over $K_r \subseteq P$. So $F_r | K_r$ is separable.

Now let $r$ be such that $F_r | K_r$ is separable. Let $t \in F_r$ with $F_r | K_r(t)$ finite and separable. The map $\varphi_r$ maps $F_r$ onto $E_r$ and $K_r(t)$ onto $K(t^{p^r})$. So $E_r | K(t^{p^r})$ is finite and separable, and $E_r | K$ is separable. The field $E_r$ is in the Setting by Lemma 6.9.1, part 1, and $x \in E_r^m$. So Theorem 6.9.9 applies to $E_r$ with the same $x$. It gives $n_0$ such that HR($E_r(x^{1/p^n})$) and HR($K.E_r^{p^n}$) hold for each $n \ge n_0$. Put $n_1 = r + n_0$, and let $N = r + n$ with $n \ge n_0$. We have
$$K.E_r^{p^n} = k(x).F^{p^{r+n}}(x^{p^n}) = F^{p^N}(x) = E_N, \quad E_r(x^{1/p^n}) = F^{p^r}(x^{1/p^n}) = \varphi_r(F_N).$$
So HR($E_N$) holds, and HR($\varphi_r(F_N)$) holds. Lemma 6.9.1, part 4, with $\varphi_r$ and $L = F_N$, gives HR($F_N$). $\square$

### The tower

From now on we study the descent from $E_n$ to $F = E_0$. It runs through the tower $E_n \subseteq E_{n-1} \subseteq \dots \subseteq E_1 \subseteq E_0 = F$.

**Lemma 6.9.11 (the tower).** Let $F | K$ be separable, and let $j \ge 1$. Then $E_{j-1} | K$ is separable, $x$ is $p$-independent in $E_{j-1}$, and
$$E_{j-1}^p(x) = E_j \subseteq E_{j-1}, \quad [E_j : E_{j-1}^p] = p^m, \quad [E_{j-1} : E_j] = p.$$

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* By Lemma 6.9.1, part 5, there is $t \in E_{j-1}$ such that $E_{j-1} | K(t)$ is finite and separable. So $E_{j-1} | K$ is separable. The family $(x, t)$ is algebraically independent over $k$, and $k(x, t) = k(x, t)^p(x, t)$. So $(x, t)$ is a $p$-basis of $k(x, t)$ by Lemma 3.55.5, part 2, and of $E_{j-1}$ by Lemma 6.2.2. So $x$ is $p$-independent in $E_{j-1}$. We have $E_{j-1}^p = (F^{p^{j-1}}(x))^p = F^{p^j}(x^p)$, so $E_{j-1}^p(x) = F^{p^j}(x) = E_j$. Also $E_j \subseteq E_{j-1}$, because $F^{p^j} \subseteq F^{p^{j-1}}$. Since $x$ is $p$-independent in $E_{j-1}$, $[E_j : E_{j-1}^p] = p^m$. By Lemma 3.55.5, part 1, $[E_{j-1} : E_{j-1}^p] = p^{m+1}$. So $[E_{j-1} : E_j] = p$. $\square$

**Proposition 6.9.12 (the step).** Let $F | K$ be separable.

1. Let $j \ge 1$, let $y \in E_j^m$, and let $s \in E_{j-1}^p$. Assume that HR($E_j$) holds with $(y, s)$. Let $\sigma \in E_{j-1}$ with $\sigma^p = s$. Then $\sigma \notin E_j$, and HR($E_{j-1}$) holds with $(y, \sigma)$.
2. Let $n \ge 0$, let $y \in E_n^m$, and let $s \in F^{p^n}$. Assume that HR($E_n$) holds with $(y, s)$. Then HR($F$) holds with $(y, s^{1/p^n})$.

Without the assumption that $F | K$ is separable, this holds.

3. Assume that HR($F$) holds with $(y, t)$. Then $F | k(y)$ is separable. For each $n \ge 0$ the field $k(y).F^{p^n}$ is in the Setting, and HR($k(y).F^{p^n}$) holds with $(y, t^{p^n})$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* (1) The family $(y, s)$ is algebraically independent over $k$, because $E_j$ is algebraic over $k(y, s)$ by Lemma 6.9.1, part 3, and $\operatorname{trdeg}_kE_j = m + 1$. Assume that $\sigma \in E_j$. Then $\sigma \in h_\Omega(k(y, s))$ by Lemma 6.9.1, part 3. This field is a henselization of $k(y, s)$, so it is separable algebraic over $k(y, s)$ by fact (a) of Section 3.45. Also $\sigma$ is purely inseparable over $k(y, s)$, because $\sigma^p = s$. An element that is separable and purely inseparable over a field lies in the field. So $\sigma \in k(y, s)$, and $s \in k(y, s)^p = k(y^p, s^p)$. Then $k(y, s) = k(y^p, s^p)(y, s) = k(y^p, s^p)(y)$ has a degree at most $p^m$ over $k(y, s)^p$. This contradicts Lemma 3.55.5, part 1, which gives the degree $p^{m+1}$. So $\sigma \notin E_j$.

Since $\sigma^p = s \in E_j$ and $\sigma \notin E_j$, the field $E_j(\sigma)$ has the degree $p$ over $E_j$. It lies in $E_{j-1}$, and $[E_{j-1} : E_j] = p$ by Lemma 6.9.11. So $E_{j-1} = E_j(\sigma)$. The field $h_\Omega(k(y, \sigma))$ is henselian and contains $k(y, s)$, so it contains $h_\Omega(k(y, s))$ by Lemma 3.52.1, part 1. So it contains $E_j$ and $\sigma$, and so $E_{j-1}$. Also $k(y, \sigma) \subseteq E_{j-1}$, because $y \in E_j^m$. The values of $y$ are linearly independent over $\mathbb{Q}$. So HR($E_{j-1}$) holds with $(y, \sigma)$ by Lemma 6.9.1, part 3.

(2) We use induction on $n$. For $n = 0$ we have $E_0 = F$. Let $n \ge 1$. Then $s \in F^{p^n}$, so $\sigma = s^{1/p} \in F^{p^{n-1}} \subseteq E_{n-1}$, and $s = \sigma^p \in E_{n-1}^p$. Part 1 gives HR($E_{n-1}$) with $(y, \sigma)$. Here $y \in E_n^m \subseteq E_{n-1}^m$ and $\sigma \in F^{p^{n-1}}$. By induction, HR($F$) holds with $(y, \sigma^{1/p^{n-1}}) = (y, s^{1/p^n})$.

(3) By Lemma 6.9.1, part 3, $F \subseteq h_\Omega(k(y, t))$. This field is separable algebraic over $k(y, t)$ by fact (a). So $F | k(y, t)$ is finite and separable, $t$ is transcendental over $k(y)$, and $F | k(y)$ is separable. Let $n \ge 0$. The field $k(y).F^{p^n} = F^{p^n}(y)$ is finitely generated over $k$, and it lies between $F^{p^n}$ and $F$, so it has the transcendence degree $m + 1$, a value group between $p^n\Gamma_F$ and $\Gamma_F$, and the residue field $k$. So it is in the Setting. By Lemma 6.9.1, part 4, for $L = F$, HR($F^{p^n}$) holds with $(y^{p^n}, t^{p^n})$, so $F^{p^n} \subseteq h_\Omega(k(y^{p^n}, t^{p^n}))$. The field $h_\Omega(k(y, t^{p^n}))$ is henselian and contains $k(y^{p^n}, t^{p^n})$, so it contains $h_\Omega(k(y^{p^n}, t^{p^n}))$ by Lemma 3.52.1, part 1. So it contains $F^{p^n}$ and $y$. So $k(y, t^{p^n}) \subseteq k(y).F^{p^n} \subseteq h_\Omega(k(y, t^{p^n}))$, and Lemma 6.9.1, part 3, gives the claim. $\square$

Part 3 is a converse. If HR($F$) holds with $(y, t)$, then the tower for $y$ in place of $x$ has the property HR at each level, by part 3 for each $n$.

**Proposition 6.9.13 (each step of degree $p$ is a step of a tower).** Let $(F', \nu)$ be in the Setting, and let $F$ be a field with $F'^p \subseteq F \subseteq F'$ and $[F' : F] = p$. Then there is $z \in F^m$ such that $\nu(z_1), \dots, \nu(z_m)$ are linearly independent over $\mathbb{Q}$, $z$ is $p$-independent in $F'$, $F' | k(z)$ is separable, and $F = k(z).F'^p$. So $F$ is the field $E_1$ and $F'$ is the field $E_0$ of the tower of $F'$ for $z$ in place of $x$.

Status: a claim with a written proof. The argument comes from the line by line check of this section, done inside the project by a reader of the project who did not write the section. The proof as written here is new in this text and had no check by a second person. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* By (F3), $[F' : F'^p] = p^{m+1}$, so $[F : F'^p] = p^m$. We choose $c_1, \dots, c_m \in F$ by induction. Let $i \le m$, and assume that $c_1, \dots, c_{i-1}$ are chosen with $[F'^p(c_1, \dots, c_{i-1}) : F'^p] = p^{i-1}$. This degree is less than $p^m$, so there is $c_i \in F$ with $c_i \notin F'^p(c_1, \dots, c_{i-1})$. We have $c_i^p \in F'^p$, so $F'^p(c_1, \dots, c_i)$ has the degree $p$ over $F'^p(c_1, \dots, c_{i-1})$. At the end, $F'^p(c) \subseteq F$ has the degree $p^m$ over $F'^p$, so $F'^p(c) = F$. The $p^m$ monomials $c^\alpha$ with $\alpha \in \{0, \dots, p - 1\}^m$ span $F'^p(c)$ over $F'^p$, and this space has the dimension $p^m$. So the monomials are linearly independent over $F'^p$, and $c$ is $p$-independent in $F'$.

Let $w_1, \dots, w_m \in F'^\times$. Then $F'^p(c_1w_1^p, \dots, c_mw_m^p) = F'^p(c) = F$, and the family $(c_iw_i^p)$ is again $p$-independent in $F'$, by the same count. The element $c_iw_i^p$ lies in $F$, and its value is $\nu(c_i) + p\nu(w_i)$, where $\nu(w_i)$ can be each element of $\Gamma_{F'}$. The group $p\Gamma_{F'}$ has the rational rank $m$. So the proof of Lemma 6.8.1, with $\Gamma_{F'}$ in place of $\Gamma_F$ and $m$ in place of $d$, gives $w_1, \dots, w_m$ such that the values $\nu(c_iw_i^p)$ are linearly independent over $\mathbb{Q}$. Put $z_i = c_iw_i^p$.

The family $z$ is $p$-independent in $F'$. By Lemma 3.55.5, part 3, it is a part of a $p$-basis $(z, t)$ of $F'$. By Lemma 3.55.5, part 2, $(z, t)$ is a separating transcendence basis of $F' | k$, so $F' | k(z, t)$ is finite and separable, and $F' | k(z)$ is separable. Last, $k \subseteq F'^p$ because $k$ is perfect, so $k(z).F'^p = F'^p(z) = F$. With $z$ in place of $x$, the field $E_1$ of $F'$ is $F'^p(z) = F$, and $E_0 = F'$. $\square$

So a single step of degree $p$ of the tower is the general step of degree $p$ upward. Only the use of one base $x$ for all the steps of the tower is special.

### A criterion

**Proposition 6.9.14 (a criterion for HR($F$)).** Let $(F, \nu)$ be in the Setting with $d = m + 1$. For $x \in F^m$ with values that are linearly independent over $\mathbb{Q}$ such that $F | k(x)$ is separable, and for $n \ge 0$, consider the condition

(G$_n$)($x$): there are a field $l$ with $\hat K_n \subseteq l \subseteq \hat F_n$ that is finite and separable over $\hat K_n$, and $T \in \hat F$, such that $\hat F_n$ is the closure of $l(T)$.

Here $K_n$ and $F_n$ are formed with this $x$. These statements are equivalent.

1. HR($F$) holds.
2. (G$_n$)($x$) holds for some $x$ and some $n$.
3. (G$_0$)($x$) holds for some $x$.

Status: a claim with a written proof. The equivalence had one line by line check inside the project by a reader of the project who did not write it, and the repairs of that check are in the text: the condition (G$_n$) does not use Proposition 6.9.5, and the element $T'$ stays fixed because the proof uses Theorem 3.52.6. The proof through Proposition 6.9.8 with $B = F$ is written here, and it had no check by a second person. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* Statement 3 gives statement 2.

Statement 1 gives statement 3. Let HR($F$) hold with $(y, t)$, and take $x = y$. Then $F | k(y)$ is separable by Proposition 6.9.12, part 3. Put $l = \hat K$ and $T = t \in F \subseteq \hat F$. By Lemma 6.9.1, part 3, $F \subseteq h_\Omega(k(y, t))$. The closure of $k(y, t)$ is complete of rank one, so it is henselian by (F5), and it contains $h_\Omega(k(y, t))$ by Lemma 3.52.1, part 1. So $\hat F$ lies in the closure of $k(y, t)$, which lies in the closure of $\hat K(t)$, which lies in $\hat F$. So $\hat F = \hat F_0$ is the closure of $l(T)$.

Statement 2 gives statement 1. Let (G$_n$)($x$) hold with $l$ and $T$, and put $K = k(x)$. By Corollary 6.8.10, $F \not\subseteq C_x$, because $d = m + 1$. As in Step 4 of the proof of Proposition 6.9.5, $T$ is transcendental over $l$, and $\rho = \operatorname{dist}(T, \tilde l) < \infty$. The element $T$ lies in $\hat F$, the closure of $F$. So Proposition 6.9.8 with $B = F$ gives $T' \in F$, a field $F'$ and $y \in F'^m$ with $h_\Omega(k(y, T')) = H = h_\Omega(F_n)$. As in the proof of Theorem 6.9.9, there is $y' \in F_n^m$ with values that are linearly independent over $\mathbb{Q}$ such that HR($F_n$) holds with $(y', T')$. If $n = 0$, this is HR($F$). Let $n \ge 1$. By Lemma 6.9.1, part 4, HR($E_n$) holds with $(\varphi_n(y'), T'^{p^n})$, where $\varphi_n(y') \in E_n^m$ and $T'^{p^n} \in F^{p^n}$. Proposition 6.9.12, part 2, gives HR($F$). $\square$

So for a field with $d = m + 1$, the index $n$ adds nothing to the equivalence. It matters only for a fixed $x$. For a fixed $x$ with $F | K$ separable, (G$_n$)($x$) holds for each $n \ge n_0$ when $T$ may lie in $\hat F_n$ (Proposition 6.9.5). The condition asks for $T$ in $\hat F$.

### Remarks

**Remark 6.9.15 (the step condition).** Let $F | K$ be separable with $d = m + 1$, and let $j \ge 1$. Assume that HR($E_j$) holds with $(y, s)$. The field $E_j$ is in the Setting with $d(E_j) = m + 1$ (Lemma 6.9.1, part 1). Let $\Lambda$ be the bound of Theorem 6.8.12 for $E_j$ and $\zeta = (s, y_1, \dots, y_m)$, with $L = h_\Omega(E_j)$. Consider the condition

(A$_j$): there is $s' \in E_{j-1}^p$ with $\nu(s' - s) > \Lambda_0$.

If (A$_j$) holds, then HR($E_{j-1}$) holds. Indeed, $s' \in E_{j-1}^p \subseteq E_j \subseteq L$, and Theorem 3.52.6 for $\zeta' = (s', y)$, with Lemma 6.9.1, part 2, gives $h_\Omega(k(y, s')) = L \supseteq E_j$. So HR($E_j$) holds with $(y, s')$ by Lemma 6.9.1, part 3, and Proposition 6.9.12, part 1, gives HR($E_{j-1}$). We do not know if (A$_j$) holds for some choice of $(y, s)$.

There is one case where the step needs no condition. Assume that HR($E_j$) holds and that $\Gamma_{E_j} \ne \Gamma_{E_{j-1}}$. Take $\theta \in E_{j-1}$ with $\nu(\theta) \notin \Gamma_{E_j}$, and put $g = \theta^p$. Then $g \in E_{j-1}^p \subseteq E_j$. If $\nu(g) = p\gamma$ with $\gamma \in \Gamma_{E_j}$, then $\nu(\theta) = \gamma$, which is false. So $\nu(g) \notin p\Gamma_{E_j}$. By Lemma 6.7.1, part 1, for $L = E_{j-1}$ and $K = E_j$, we have $E_{j-1} = E_j(\theta)$. By Proposition 3.50.7, $E_j$ has a good ring. Lemma 3.50.10 for $E = E_j$, $\ell = p$ and this $g$ gives a good ring of $E_{j-1}$, and so HR($E_{j-1}$) by Proposition 3.50.7. The open case is the immediate case $\Gamma_{E_j} = \Gamma_{E_{j-1}}$. If $\Gamma_F = p\Gamma_F$, then $p^j\Gamma_F = \Gamma_F$, so $\Gamma_{E_j} = \Gamma_F$ for each $j$, because $F^{p^j} \subseteq E_j \subseteq F$, and each step is immediate.

Status: a claim with a written proof. The first paragraph had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. The second paragraph is new in this text and had no check by a second person. It has the input of Lemma 3.50.10, which uses Proposition 3.50.7 and so Theorem 3.47.2. The question whether (A$_j$) holds is open.

This statement is not in Lean.

**Remark 6.9.16 (what is new).** The core of the proof of Theorem 6.9.9 is the proof of Temkin for transcendence defect one: Theorem 6.9.2 and Step 2 of the proof of [Tem13, Theorem 3.3.1] (Theorem 6.9.3). Proposition 6.9.5 follows that step for the extension $F | K$. We join it with the theorem of Knaf and Kuhlmann (Theorem 6.9.4, through Lemma 6.9.7) and with the perturbation theorem of Section 3.52. These parts are added here: the extension has the form $F(x^{1/p^n})$ for a given $x$ with $F | k(x)$ separable and for each $n \ge n_0$; the result has the form HR, with $m$ generators of independent values and one more element; and the result comes down from $F(x^{1/p^n})$ to the subfield $K.F^{p^n}$ of $F$ by the Frobenius map. The descent from the finite extension $F'$ of Proposition 6.9.8 to $F_n$ uses Theorem 6.8.12, which needs $d = m + 1$. We did not search the literature beyond [Tem13], [KK05] and the paper of Remark 6.8.17. So we do not claim that the added parts are new. Remark 6.8.17 quotes a result of Kuhlmann on henselian rationality after a finite extension of the base. Theorem 6.9.9 gives a purely inseparable extension of the base of a given form. We did not compare the two results.

Status: a remark on the sources. It is not a mathematical claim.

This statement is not in Lean.

**Remark 6.9.17 (what stays open).** These questions stay open.

- The descent from $K.F^{p^n}$ to $F$. Theorem 6.9.9 gives HR($E_n$) for $n \ge n_0$. By Lemma 6.9.11 and Proposition 6.9.12, it comes down to $F$ through $n$ steps of degree $p$. We do not know how to do one step in general (Remark 6.9.15).
- HR($F$) when $d = m + 1$. This section does not prove it. Problem 6.8.16 and Problem 6.1.2 stay open.
- The condition (A$_j$) of Remark 6.9.15, and the condition (G$_n$)($x$) of Proposition 6.9.14 for a fixed $x$.
- The step down. Let $j \ge 1$. The field $E_{j-1}^p$ lies in $E_j$ with the degree $p^m$ (Lemma 6.9.11), and HR($E_{j-1}^p$) is the same as HR($E_{j-1}$) by Lemma 6.9.1, part 4. For $m = 1$ this degree is $p$, and the pair $F' = E_j$, $F = E_{j-1}^p$ is in the setting of Question 6.7.11. A positive answer there would give HR($E_{j-1}^p$) by Theorem 6.7.4, and so HR($E_{j-1}$). Question 6.7.11 asks for a condition that is sufficient by Theorem 6.7.4, so it is not the same as the step down. For $m \ge 2$ the step down has the degree $p^m$, and it needs $m$ steps of degree $p$.
- Problem 2.6.21 asks for a descent of a similar kind in another setting. This section does not answer it.

For $m \le 2$ each field of the Setting has HR($F$) by Theorem 3.48.7 and Proposition 3.50.7, as Section 6.7 notes after Question 6.7.11. So Theorem 6.9.9 and the questions above have content only for $m \ge 3$.

Status: a list of open questions. Each of them is open.

This statement is not in Lean.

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
- Remark 6.9.15, second paragraph, depends on Lemma 3.50.10 and on Proposition 3.50.7, and so on Theorem 3.47.2.
- Problem 6.8.16, Problem 6.1.2, the conditions (A$_j$) and (G$_n$)($x$) for a fixed $x$, and the descent from $K.F^{p^n}$ to $F$ are open.
- Nothing in this section is in Lean. The map has no nodes for these statements yet.

### Notes and references

The proof of Theorem 6.9.9 follows the proof of Temkin for transcendence defect one, in the form of [Tem13, Theorem 3.2.6] and of Step 2 of the proof of [Tem13, Theorem 3.3.1]. The theorem of Knaf and Kuhlmann gives the field of constants $l_0$ in the henselization of a field $k(y)$. The perturbation theorem of Section 3.52, with the bound of Theorem 6.8.12, gives the descent inside the henselization. We know no source for Theorem 6.9.9 and Proposition 6.9.14 in this form. This was not checked against the literature in full, and it does not show that they are new.

- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), 65 to 119, arXiv 0804.1554. Used: Theorem 3.2.6 (Theorem 6.9.2) and the notions on p. 9, 32, 33 and 38 of the arXiv version, in Proposition 6.9.5. Step 2 of the proof of Theorem 3.3.1 is quoted in Theorem 6.9.3 and not used.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. (4) 38 (2005), 833 to 846, arXiv math/0304159. Used: Theorem 3.4 (Theorem 6.9.4, which is Theorem 2.6.5), in Lemma 6.9.7.
- F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. 234 (2019), arXiv 1701.05508. Not used in the proofs. Named in Remark 6.9.16 through Remark 6.8.17.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions, henselizations and algebraic closures, through (F1), (F2), (F4), (F5), (F6) and the facts (a) and (b) of Section 3.45.
- [Mat] H. Matsumura, Commutative Ring Theory. Used: Section 26 ($p$-bases), through (F3), Lemma 3.55.5, Lemma 6.2.1 and Lemma 6.2.2.
