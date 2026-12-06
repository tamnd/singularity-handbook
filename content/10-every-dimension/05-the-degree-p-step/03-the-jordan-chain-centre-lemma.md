---
title: "The Jordan chain centre lemma"
nodes: [SG000000BR, SG000000A7]
sources: [Mat, Abh56]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The Jordan chain centre lemma

This section continues Section 5.2 on target G5.2 of the plan, the valuative reduction of $p$-closed vector fields in dimension $m = 4$, for a field with $e = 1$ and nilpotent linear part. Section 5.2 showed that point blowups alone do not end the process, and that one blowup of the surface cut out by a Jordan chain of the linear part ends it for the field $J_4$ and some valuations (Proposition 5.2.27). Here we turn that observation into a lemma, and we study the logarithmic fields that it produces. This is item G5.2-8 of the plan. It answers open case 4 of Section 5.2 (tamnd/singularity-handbook#1303), and it answers parts of open cases 1 to 3 (tamnd/singularity-handbook#1300, #1301 and #1302). The main results are these.

1. The Jordan chain centre lemma (Theorem 5.3.7). Let $D_R$ be flag adapted (Definition 5.3.1): it keeps each tail of each Jordan chain of a lift of a Jordan basis. Blow up the codimension two centres $V(z_{r-1}, z_r)$, $V(z_{r-2}, z_{r-1})$, and so on down each chain. Each blowup keeps the saturated field, a tie between two members of a chain always gives a smooth ring, and on the one remaining branch the field becomes a logarithmic field in the toric chart of the flag.
2. The tie lemma (Lemma 5.3.9). After the blowup of a coordinate centre, a logarithmic field can stay singular with nilpotent linear part on a branch only if the residue vector $\tau$ satisfies $m\tau = 0$ and a small matrix $B(\tau)$ is nilpotent. So nondegenerate logarithmic fields end after one more blowup (Corollary 5.3.10, Proposition 5.3.11).
3. Linear fields of all Jordan types end after at most $4$ blowups along every valuation with residue field $k$ (Theorem 5.3.12). For valuations of rank one, this removes the hypothesis (H) from Proposition 5.2.27, part 3 (Corollary 5.3.13).
4. Flag adapted fields of Jordan type $(4)$ end, except possibly for three explicit residue patterns (Theorem 5.3.16).
5. Two counterexamples to weaker statements. Point blowups alone never end the logarithmic field of $J_{3,1}$ along some valuations of rational rank at least $2$ (Example 5.3.14). A dicritical blowup can make a nilpotent field multiplicative in one step (Example 5.3.17).

Statement G5.2 is not proved in general. Degenerate logarithmic fields, nilpotent fields that are not flag adapted, and nilpotent points with $e \ge 2$ that are not logarithmic stay open. We mark each claim as proved here, open, or computed. A computed claim is an exact computation over $\mathbb{F}_p$ by the Python scripts of experiment X3b (folder `docs/experiments/x3b-jordan-chain/` of tamnd/singularity-lean), and for each such claim we say what the script computes. We did not run Lean for this section.

### Setting

We keep the Setting of Section 5.2. So $k$ is an algebraically closed field of characteristic $p$, $(M, \nu) \in \mathcal{C}(4, k)$, and $R$ is a regular local ring of dimension $4$, essentially of finite type over $k$, with fraction field $M$ and residue field $k$, dominated by $\mathcal{O}_\nu$. $D$ is a $p$-closed derivation of $M$, $D_R$ is its saturation on $R$ (Definition 5.2.4), $e(R)$ is its order, $L$ is its linear part and $D_R^p = c_RD_R$ (Lemma 5.2.5). Blowups along $\nu$, charts, residues and the division exponent $a$ are as in Definition 5.2.13 and Lemma 5.2.14. A blowup is *dicritical* if $a \ge 1$. We say that $D$ *ends* on $R$ if $D_R$ is smooth or multiplicative.

Most results below use the valuation only through the chart and the residues of each blowup. For these results the proofs hold for every valuation of $M/k$ that is centred at $\mathfrak{m}$ and has residue field $k$, of any rank. We say so in the Status line. Rank one enters only through archimedean bounds.

### Flag adapted fields and logarithmic fields

Let $e(R) = 1$ and let $L \ne 0$ be nilpotent. By Lemma 5.2.7, part 2, $L^p = 0$, so the Jordan type of $L$ is $(4)$ with $p \ge 5$, $(3, 1)$ with $p \ge 3$, $(2, 2)$, or $(2, 1, 1)$. A Jordan basis of $\mathfrak{m}/\mathfrak{m}^2$ lifts to a regular system of parameters. We write it as chains $z_{c,1}, \dots, z_{c,r_c}$ with $L(\bar z_{c,i}) = \bar z_{c,i+1}$ and $\bar z_{c,r_c+1} = 0$. A chain of length $1$ is a *singleton*. When there is only one chain of length at least $2$, we drop the index $c$.

**Definition 5.3.1 (flag adapted field).** Let $e(R) = 1$, let $L \ne 0$ be nilpotent, and let $(z_{c,i})$ be a lift of a Jordan basis as above. The field $D_R$ is *flag adapted* for these parameters if $D_R$ maps each ideal $(z_{c,j}, \dots, z_{c,r_c})$ into itself, for every chain $c$ and every $j$. Equivalently,
$$D_R(z_{c,i}) = \sum_{k \ge i} a_{c,ik}\,z_{c,k}, \qquad a_{c,ik} \in R, \quad a_{c,ik}(0) = \delta_{k,i+1}.$$
For a singleton $w$ the condition is $D_R(w) \in (w)$.

Status: a definition. The values $a_{c,ik}(0)$ are forced by $D_R(z_{c,i}) \equiv z_{c,i+1} \bmod \mathfrak{m}^2$. A linear field in Jordan form is flag adapted. The field of Example 5.3.17 is flag adapted and not linear. The cusp field of Example 5.2.21 is not flag adapted for any formal parameters (Example 5.3.19).

**Definition 5.3.2 (the chain sequence).** Let $D_R$ be flag adapted and let $z_1, \dots, z_r$ be one chain with $r \ge 2$. The *chain sequence* of this chain is the following sequence of blowups along $\nu$. Step $r - 1$ blows up $V(z_{r-1}, z_r)$. If the new ring has the chart $z_{r-1}$ and the residue $0$, put $u_r = z_r/z_{r-1}$. Step $j$, for $j = r - 2, \dots, 1$, blows up $V(z_j, z_{j+1})$ in the ring of step $j + 1$. If the chart is $z_j$ and the residue is $0$, put $u_{j+1} = z_{j+1}/z_j$. If all steps have this form, put $u_1 = z_1$. Then $z_i = u_1u_2 \cdots u_i$ for all $i$, and $u_1, \dots, u_r$ together with the parameters of the other chains are a regular system of parameters of the last ring. We call this ring the *toric chart of the flag*.

Status: a definition. After step $j$ the parameters of the chain are $z_1, \dots, z_j, u_{j+1}, \dots, u_r$, with $z_i = z_ju_{j+1}\cdots u_i$ for $i > j$, by Definition 5.2.13. The composite of the chain sequence is the toric morphism of the cone $\{t_1 \le t_2 \le \cdots \le t_r\}$ in this chart.

**Definition 5.3.3 (logarithmic field).** Let $u_1, \dots, u_n$ be a regular system of parameters of a regular local ring, and put $\theta_v = u_v\partial_{u_v}$. A *logarithmic field* is a derivation $G = \sum_v f_v\,\theta_v$ with $f_v$ in the ring. Write $f_v \equiv f_v(0) + \sum_w m_{vw}u_w \bmod \mathfrak{m}^2$. We use these data.

1. $F = (f_1, \dots, f_n)$ is the ideal of $G$.
2. $m = (m_{vw})$ is the *linear part matrix* of $G$.
3. $S$ is the set of indices $w$ with $m_{vw} = 0$ for all $v$ (the zero columns), and $A$ is its complement.
4. $G$ is *nondegenerate* if $\ker m = k^S$, and *degenerate* otherwise.

Status: a definition. All coordinate hyperplanes are invariant under $G$, and always $k^S \subseteq \ker m$. If all $f_v$ lie in $\mathfrak{m}$, then all coefficients $u_vf_v$ lie in $\mathfrak{m}^2$, so $e(G) \ge 2$. If some $f_v(0) \ne 0$, the linear part of $G$ is $\operatorname{diag}(f_v(0))$, which is semisimple and not zero.

### Three tools

**Lemma 5.3.4 (the saturation lemma).** Let $R'$ be one of the rings of the Setting, let $D_{R'}$ be the saturation of $D$ on $R'$, and let $H = gD_{R'}$ with $g \in R'$. Assume that $H$ is singular at the closed point and that its linear part is not $0$. Then $g$ is a unit or $D_{R'}$ is smooth. If $g$ is a unit and the linear part of $H$ is not nilpotent, then $D_{R'}$ is multiplicative.

Node: SG000000A7 · Lean: none

Status: proved here, elementary.

*Proof.* If $g \in \mathfrak{m}'$ and $D_{R'}$ is singular, then all coefficients of $H$ lie in $\mathfrak{m}'^2$, so the linear part of $H$ is $0$. This is false. If $g$ is a unit, then $e(R') = 1$ and the linear part of $D_{R'}$ is $g(0)^{-1}$ times the linear part of $H$, which is not nilpotent. By Lemma 5.2.7, part 4, $D_{R'}$ is multiplicative. $\square$

We also use the following consequence of the proof of Lemma 5.2.14. If $D_R$ is saturated and $R'$ is a blowup along $\nu$ with chart $x$, then no height one prime other than $xR'$ contains all coefficients of $x^{-a}D_R$. So the field $x^{-a'}D_R$ is saturated for an integer $a'$ if and only if $x$ does not divide all its coefficients, and then $a' = a$.

**Lemma 5.3.5 (the toric chart).** Let $G = \sum_v f_v\theta_v$ be a logarithmic field, let $B$ be a set of indices with $|B| \ge 2$, and blow up $V(u_B)$ in the chart $x = u_{i_0}$, $i_0 \in B$, with all residues $0$, so $u_j = xy_j$ for $j \in B \setminus \{i_0\}$. Then
$$G = f_{i_0}\,\theta_x + \sum_{j \in B \setminus \{i_0\}} (f_j - f_{i_0})\,\theta_{y_j} + \sum_{l \notin B} f_l\,\theta_l.$$
So $G$ is again a logarithmic field, and its ideal is $FR'$.

Node: SG000000BR · Lean: none

Status: proved here, elementary.

*Proof.* The derivations $\theta_x$ and $\theta_{y_j}$ act on $u_{i_0} = x$ and on $u_j = xy_j$ by the chain rule, so $\theta_x = \theta_{u_{i_0}} + \sum_{j \in B \setminus \{i_0\}}\theta_{u_j}$ and $\theta_{y_j} = \theta_{u_j}$. Solve for $\theta_{u_{i_0}}$ and substitute. The new coefficients are an invertible linear combination of the old ones, so they generate $FR'$. $\square$

**Lemma 5.3.6 (principal ideal).** Let $G$ be a logarithmic field whose ideal $F$ is principal, and assume that $G$ is a multiple of $D_R$. Then $D_R$ is smooth or multiplicative.

Node: SG000000BR · Lean: none

Status: proved here, elementary.

*Proof.* Write $F = (h)$ and $f_v = hg_v$. Some $g_w$ is a unit, because $F = (h)$ and $R$ is local. So $G = hG_1$ with $G_1 = \sum_v g_v\theta_v$, and $D_R$ is the saturation of $G_1$. If $G_1$ is saturated, its linear part is $\operatorname{diag}(g_v(0)) \ne 0$, which is semisimple, so $D_R = G_1$ is multiplicative by Lemma 5.2.7, part 4. Otherwise a prime $\pi$ divides every coefficient $u_vg_v$. Since $g_w$ is a unit, $\pi = u_w$ up to a unit, and $u_w$ divides $g_v$ for every $v \ne w$. After the division by $u_w$ the $\partial_{u_w}$-coefficient is the unit $g_w$, so $D_R$ is smooth. $\square$

### The Jordan chain centre lemma

**Theorem 5.3.7 (the Jordan chain centre lemma).** Let $D_R$ be flag adapted, with $e(R) = 1$ and $L \ne 0$ nilpotent. Let $z_1, \dots, z_r$ be a chain with $r \ge 2$, and run its chain sequence along $\nu$.

1. Each centre $V(z_j, z_{j+1})$ is invariant, and each blowup has division exponent $0$. So $D_{R'} = D_R$ and $c_{R'} = c_R$ at each step.
2. Step $j$ gives a smooth ring unless $\nu(z_{j+1}) > \nu(z_j)$, where $z_j$ and $z_{j+1}$ are the original parameters. In particular a tie $\nu(z_{j+1}) = \nu(z_j)$ always gives a smooth ring.
3. If $\nu(z_1) < \nu(z_2) < \cdots < \nu(z_r)$, all steps have the chart $z_j$ with residue $0$. In the toric chart of the flag,
$$D_R = \sum_{i=1}^r (g_i - g_{i-1})\,\theta_{u_i} + \sum_w D_R(w)\,\partial_w, \qquad g_0 = 0, \quad g_i = \frac{D_R(z_i)}{z_i} = a_{ii} + \sum_{k > i} a_{ik}\,u_{i+1}\cdots u_k,$$
where $w$ runs over the parameters of the other chains. All $g_i$ lie in the maximal ideal.
4. The flag condition for the other chains still holds in the new parameters. So the chain sequences of the chains can be run one after the other, in any order. If every chain sequence ends as in part 3, then $D_R$ is a logarithmic field $G = \sum_v f_v\theta_v$ in all the new parameters, with $f_{c,i} = g_{c,i} - g_{c,i-1}$ for the chains and $f_w = D_R(w)/w$ for the singletons, and $e(G) \ge 2$.

Node: SG000000BR · Lean: none

Status: proved here. The proof uses only Lemma 5.2.14 and the flag condition, and it holds for every valuation centred at $\mathfrak{m}$ with residue field $k$, of any rank.

*Proof.* We argue by induction on the steps. Assume that steps $r - 1, \dots, j + 1$ had the chart of the smaller index with residue $0$. Then the current ring $R_{(j+1)}$ has the parameters $z_1, \dots, z_{j+1}, u_{j+2}, \dots, u_r$ and those of the other chains, $D_{R_{(j+1)}} = D_R$, and $z_k = z_{j+1}u_{j+2}\cdots u_k$ for $k \ge j + 2$.

Invariance. By the flag condition, $D_R(z_{j+1}) = a_{j+1,j+1}z_{j+1} + \sum_{k \ge j+2}a_{j+1,k}z_k \in (z_{j+1})$ and $D_R(z_j) = a_{jj}z_j + a_{j,j+1}z_{j+1} + \sum_{k \ge j+2}a_{jk}z_k \in (z_j, z_{j+1})$. So the centre is invariant, and $a \ge 0$ by Lemma 5.2.15, part 2.

The chart $z_{j+1}$. Let $\nu(z_{j+1}) < \nu(z_j)$, and put $Y' = z_j/z_{j+1}$, an element of the maximal ideal $\mathfrak{m}'$. Then $D_R(Y') = D_R(z_j)/z_{j+1} - Y'D_R(z_{j+1})/z_{j+1}$, and $D_R(z_j)/z_{j+1} = a_{jj}Y' + a_{j,j+1} + \sum_{k \ge j+2}a_{jk}z_k/z_{j+1}$ with $z_k/z_{j+1} \in \mathfrak{m}'$. So $D_R(Y')$ has the value $a_{j,j+1}(0) = 1$ at the closed point. The ring is smooth.

The chart $z_j$. Let $\nu(z_{j+1}) \ge \nu(z_j)$, let $\tau \in k$ be the residue of $Y = z_{j+1}/z_j$, and put $y = Y - \tau$. Then
$$D_R(Y) = \frac{D_R(z_{j+1})}{z_j} - Y\,\frac{D_R(z_j)}{z_j} = Y\Big(a_{j+1,j+1} + \sum_{k \ge j+2}a_{j+1,k}\frac{z_k}{z_{j+1}}\Big) - Y\Big(a_{jj} + a_{j,j+1}Y + \sum_{k \ge j+2}a_{jk}\frac{z_k}{z_j}\Big),$$
with $z_k/z_{j+1}$ and $z_k/z_j = Y\,u_{j+2}\cdots u_k$ in $\mathfrak{m}'$. So $D_R(Y)$ has the value $-\tau^2$ at the closed point. If $\tau \ne 0$, that is, if $\nu(z_{j+1}) = \nu(z_j)$, the ring is smooth. If $\tau = 0$, we reduce modulo $z_j$. The ring $R'/z_jR'$ is a localization of $\bar R[Y]$ with $\bar R = R_{(j+1)}/(z_j, z_{j+1})$, and the elements of $R_{(j+1)}$ map into $\bar R$. So modulo $z_j$ the second factor of $D_R(Y) = Y \cdot (\cdots)$ is $h_0 + Y(h_1 - a_{j,j+1})$ with $h_0, h_1 \in \bar R$, $h_1$ in the maximal ideal of $\bar R$ and $a_{j,j+1}(0) = 1$. This element is not $0$, so $z_j$ does not divide $D_R(Y)$, and $a = 0$. This proves part 1 for this step, and part 2: the step is smooth unless the chart is $z_j$ with residue $0$, that is, unless $\nu(z_{j+1}) > \nu(z_j)$.

Part 3. In the toric chart, $z_i = u_1\cdots u_i$, so $D_R(u_i)/u_i = D_R(z_i)/z_i - D_R(z_{i-1})/z_{i-1} = g_i - g_{i-1}$, and $g_i = \sum_{k \ge i}a_{ik}z_k/z_i$ is the stated element. It lies in the maximal ideal, because $a_{ii}(0) = 0$ by Definition 5.3.1 and each $u_l$ lies in the maximal ideal.

Part 4. For another chain $c'$, the ideals $(z_{c',j}, \dots, z_{c',r_{c'}})$ of the new ring are generated by the same parameters, so the flag condition extends. The proof of parts 1 to 3 used only the flag condition for the chain at hand, and not $e = 1$ at the intermediate steps. At the end all $f_v$ lie in the maximal ideal, so $e(G) \ge 2$ by Definition 5.3.3. $\square$

**Remark 5.3.8 (where the ties go).** Theorem 5.3.7, part 2, says that every tie between two consecutive members of a Jordan chain gives a smooth ring. The ties that Proposition 5.2.27 leaves open are ties at the next, logarithmic, stage, and Lemma 5.3.9 treats them. Part 2 also shows why Proposition 5.2.25 needs $\nu(z_1) < \nu(z_2) < \nu(z_3) < \nu(z_4)$: for any other order of the values, one step of the chain sequence of $J_4$ is already smooth. One can also blow up the flag members $V(z_j, \dots, z_r)$ for $j = r - 1, \dots, 1$. We use the codimension two centres because the proof then needs only one Jordan block of size $2$ at each step.

Status: proved here, from Theorem 5.3.7.

### The logarithmic half: the tie lemma

In this part $G = \sum_v f_v\theta_v$ is a logarithmic field in parameters $u_1, \dots, u_4$ of $R$, with all $f_v \in \mathfrak{m}$, and we assume that $G = D_R$. In particular $G$ is saturated and $p$-closed. This is the situation of Theorem 5.3.7, part 4. A blowup of $V(u_B)$ along $\nu$ has a chart $x = u_{i_0}$ with $i_0 \in B$ and residues $\tau_j \in k$ of $u_j/x$ for $j \in B$. We put $\tau_{i_0} = 1$ and $\tau_l = 0$ for $l \notin B$, and we call $\tau \in k^4$ the *residue vector*. The branch is *toric* if $\tau = e_{i_0}$, and a *tie branch* otherwise.

**Lemma 5.3.9 (the tie lemma).** Assume $F \subseteq (u_B)$ with $|B| \ge 2$, and blow up $V(u_B)$ along $\nu$, with chart $x = u_{i_0}$ and residue vector $\tau$. Put $T = \{j \in B : j \ne i_0, \tau_j \ne 0\}$, $\lambda = (m\tau)_{i_0}$ and
$$B(\tau) = \big(\tau_j\,(m_{jk} - m_{i_0k})\big)_{j, k \in T}.$$

1. The columns $l \notin B$ of $m$ are $0$, so $B \supseteq A$. Write $f_v = \sum_{w \in B}u_wh_{vw}$ with $h_{vw} \in R$. Then $h_{vw}(0) = m_{vw}$.
2. In $R'$ we have $G = xH$ with
$$H = x\varphi_{i_0}\,\partial_x + \sum_{j \in B \setminus \{i_0\}}(y_j + \tau_j)(\varphi_j - \varphi_{i_0})\,\partial_{y_j} + \sum_{l \notin B}u_l\varphi_l\,\partial_{u_l},$$
where $\varphi_v = f_v/x \in R'$ and $\varphi_v(0) = (m\tau)_v$.
3. $H$ is singular at the closed point of $R'$ if and only if $(m\tau)_j = \lambda$ for all $j \in T$.
4. If $H$ is singular, the eigenvalues of its linear part are $\lambda$, the numbers $(m\tau)_j - \lambda$ for $j \in B \setminus (T \cup \{i_0\})$, the numbers $(m\tau)_l$ for $l \notin B$, and the eigenvalues of $B(\tau)$.
5. So $D_{R'}$ is smooth or multiplicative unless $m\tau = 0$ and $B(\tau)$ is nilpotent.

Node: SG000000BR · Lean: none

Status: proved here, elementary. It holds for every valuation with residue field $k$, and the proof works in every dimension $n \ge 2$. Computed check: `ref32.py` compares part 5 with the actual blowups of random logarithmic fields; see the computed evidence below.

*Proof.* 1. Take the linear parts of $f_v = \sum_{w \in B}u_wh_{vw}$.

2. By the chain rule, $D_R(x) = xf_{i_0}$, $D_R(Y_j) = Y_j(f_j - f_{i_0})$ for $Y_j = u_j/x = y_j + \tau_j$, and $D_R(u_l) = u_lf_l$. By part 1, $f_v = x\sum_{w \in B}Y_wh_{vw}$ with $Y_{i_0} = 1$. So $\varphi_v = \sum_{w \in B}Y_wh_{vw} \in R'$, and $\varphi_v(0) = \sum_{w \in B}\tau_wm_{vw} = (m\tau)_v$, because the closed point of $R'$ lies over the closed point of $R$.

3. The values of the coefficients of $H$ at the closed point are $0$, $\tau_j((m\tau)_j - \lambda)$ and $0$.

4. Order the parameters as follows: first $x$, the $y_j$ with $j \notin T$, and the $u_l$; then the $y_j$ with $j \in T$. The $\partial_x$-coefficient $x\varphi_{i_0}$ has the linear part $\lambda x$. For $j \in B \setminus (T \cup \{i_0\})$ the coefficient $y_j(\varphi_j - \varphi_{i_0})$ has the linear part $((m\tau)_j - \lambda)y_j$. For $l \notin B$ the coefficient $u_l\varphi_l$ has the linear part $(m\tau)_lu_l$. For $j \in T$ the coefficient is $(y_j + \tau_j)(\varphi_j - \varphi_{i_0})$. Since $H$ is singular, $(\varphi_j - \varphi_{i_0})(0) = 0$, so the linear part is $\tau_j$ times the linear part of $\varphi_j - \varphi_{i_0}$. So the matrix of the linear part is block lower triangular. The first block is diagonal. The second block has the entries $\tau_j\,\partial_{y_k}(\varphi_j - \varphi_{i_0})(0)$ for $j, k \in T$. Now $\partial_{y_k}\varphi_v = h_{vk} + \sum_wY_w\,\partial_{y_k}h_{vw}$, and $\partial_{y_k}h_{vw} = x\,\partial h_{vw}/\partial u_k$ vanishes at the closed point. So $\partial_{y_k}\varphi_v(0) = m_{vk}$, and the second block is $B(\tau)$.

5. $D_{R'}$ is the saturation of $H$, so $H = gD_{R'}$ with $g \in R'$. If $H$ is not singular, then $g$ is a unit and $D_{R'}$ is smooth. If $H$ is singular and some eigenvalue in part 4 is not $0$, then Lemma 5.3.4 gives smooth or multiplicative. All the eigenvalues in part 4 vanish exactly when $\lambda = 0$, $(m\tau)_j = 0$ for all $j \in B$ (for $j \in T$ by part 3), $(m\tau)_l = 0$ for $l \notin B$, and $B(\tau)$ is nilpotent. That is, $m\tau = 0$ and $B(\tau)$ is nilpotent. $\square$

**Corollary 5.3.10 (nondegenerate logarithmic fields).** Let $G = D_R$ be as above.

1. If $F \subseteq (u_B)$ and $\ker m \cap k^B = 0$, then the blowup of $V(u_B)$ along $\nu$ ends $D$. This holds in particular if $F = (u_A)$, with $B = A$, and for a point blowup if $\det m \ne 0$.
2. If $F = (u_A)$ and $|S| \le 1$, and $\nu$ has rank one, then $D$ ends after finitely many point blowups along $\nu$.

Node: SG000000BR · Lean: none

Status: proved here, elementary. Part 1 holds for every valuation with residue field $k$. Part 2 uses rank one, through an archimedean bound.

*Proof.* 1. By Lemma 5.3.9, part 5, a bad branch needs $m\tau = 0$ with $\tau \in k^B$ and $\tau_{i_0} = 1$, which the hypothesis excludes. Let $F = (u_A)$. Each $u_w$ with $w \in A$ is a combination $\sum_vc_vf_v$ with $c_v \in R$. Taking linear parts gives $u_w = \sum_vc_v(0)\sum_{w'}m_{vw'}u_{w'}$, so the rows of $m$ restricted to the columns $A$ span $k^A$, and $m$ is injective on $k^A$. We also need $|A| \ge 2$. The set $A$ is not empty, because $F \subseteq \mathfrak{m}$ is not the unit ideal and $F \ne 0$. If $A = \{a\}$, then $F = (u_a)$ is principal, and Lemma 5.3.6 shows that $D_R$ is smooth or multiplicative, which is false since $e(G) \ge 2$. So $|A| \ge 2$, and the blowup of $V(u_A)$ is defined.

2. Take $B$ equal to all indices. If $S = \emptyset$, use part 1. Let $S = \{s\}$. Then $\ker m = ke_s$ by the proof of part 1, so by Lemma 5.3.9 the only branch that can be bad is the toric chart $x = u_s$. There Lemma 5.3.5 gives $G = f_s\theta_x + \sum_{j \in A}(f_j - f_s)\theta_{y_j}$ and $FR' = (u_A)R' = x\,(y_A)$. So $G = xG''$, where $G''$ is a logarithmic field with ideal $(y_A)$. We show that $G''$ is saturated. By the remark after Lemma 5.3.4, only $x$ can divide all its coefficients. If $x$ divides them, then $x$ divides $f''_{y_j}$ for all $j \in A$, so $(y_A) \subseteq (f''_x, x)$. Modulo $x$, the ideal generated by the $|A| \ge 2$ independent parameters $\bar y_j$ of the regular ring $R'/xR'$ would lie in a proper principal ideal. This is false. So $G''$ is saturated, and $D_{R'} = G''$ has $S'' = \{x\}$, $F'' = (y_A)$, $\nu(y_j) = \nu(u_j) - \nu(u_s)$ and $\nu(x) = \nu(u_s)$. The toric chart $s$ needs $\nu(u_j) > \nu(u_s)$ for all $j \in A$. So after $q$ toric steps in a row, $\nu(u_j) - q\nu(u_s) > 0$ for the original values. Since $\Gamma \subseteq \mathbb{R}$, the number $q$ is bounded. $\square$

**Proposition 5.3.11 (the ideal $(u_A, u_s^K)$).** Let $G = D_R$ be as above, with $S = \{s\}$ and $F = (u_A, u_s^K)$ for some $K \ge 2$. Then $D$ ends after at most $K$ point blowups along $\nu$.

Node: SG000000BR · Lean: none

Status: proved here, elementary. It holds for every valuation with residue field $k$.

*Proof.* Since $u_A \subseteq F$, the rows of $m$ span $k^A$ on the columns $A$, as in the proof of Corollary 5.3.10, and the column $s$ is $0$, so $\ker m = ke_s$. By Lemma 5.3.9 with $B$ equal to all indices, the only branch that can be bad is the toric chart $x = u_s$. There $FR' = x\,(y_A, x^{K-1})$, so $G = xG''$, where $G''$ is a logarithmic field with ideal $(y_A, x^{K-1})$. It is saturated by the argument of Corollary 5.3.10, part 2 (here $|A| = 3$). If $K - 1 \ge 2$, all linear parts of the coefficients of $G''$ lie in the span of the $y_j$, so $S'' = \{x\}$, and we are in the same situation with $K - 1$ in place of $K$. If $K - 1 = 1$, the ideal is the maximal ideal, so the rows of $m''$ span $k^4$ and $\det m'' \ne 0$. One more point blowup ends $D$ by Corollary 5.3.10, part 1. $\square$

### Linear fields

**Theorem 5.3.12 (linear fields of all Jordan types).** Let $D_R$ be linear in some regular system of parameters, of Jordan type $(4)$ with $p \ge 5$, $(3, 1)$ with $p \ge 3$, or $(2, 2)$. The following sequence of at most $4$, $3$ and $3$ blowups along $\nu$ ends $D$.

1. Type $(4)$, $D_R = z_2\partial_1 + z_3\partial_2 + z_4\partial_3$: the chain sequence $V(z_3, z_4)$, $V(z_2, z_3)$, $V(z_1, z_2)$, then $V(u_2, u_3, u_4)$.
2. Type $(3, 1)$, $D_R = z_2\partial_1 + z_3\partial_2$: the chain sequence $V(z_2, z_3)$, $V(z_1, z_2)$, then $V(u_2, u_3)$.
3. Type $(2, 2)$, $D_R = z_2\partial_1 + z_4\partial_3$: the chain sequences $V(z_1, z_2)$ and $V(z_3, z_4)$, then $V(u_2, u_4)$.

The linear field $z_2\partial_1$ of type $(2, 1, 1)$ is not saturated, so this type does not occur for linear fields.

Node: SG000000BR · Lean: none

Status: proved here. It holds for every valuation centred at $\mathfrak{m}$ with residue field $k$, of any rank and in any cell. Computed check: `t4.py` and `t5.py`.

*Proof.* By Theorem 5.3.7, the process ends with a smooth ring unless the values increase strictly along each chain. In that case we reach the logarithmic field of Theorem 5.3.7, part 4, with $a_{i,i+1} = 1$ and all other $a_{ik} = 0$, so $g_i = u_{i+1}$ for $i < r$ and $g_r = 0$. Explicitly:

- type $(4)$: $G = u_2\theta_1 + (u_3 - u_2)\theta_2 + (u_4 - u_3)\theta_3 - u_4\theta_4$, with $F = (u_2, u_3, u_4)$ and $S = \{1\}$;
- type $(3, 1)$, with the singleton $z_4$ and $D_R(z_4) = 0$: $G = u_2\theta_1 + (u_3 - u_2)\theta_2 - u_3\theta_3$, with $F = (u_2, u_3)$ and $S = \{1, 4\}$;
- type $(2, 2)$: $G = u_2\theta_1 - u_2\theta_2 + u_4\theta_3 - u_4\theta_4$, with $F = (u_2, u_4)$ and $S = \{1, 3\}$.

In each case $F = (u_A)$, and Corollary 5.3.10, part 1, says that the blowup of $V(u_A)$ ends $D$. The only coefficient of $z_2\partial_1$ is $z_2$, so this field is not saturated. $\square$

The last centre $V(u_A)$ maps isomorphically onto $\operatorname{Sing}(D_R)$, which is $V(z_2, z_3, z_4)$, $V(z_2, z_3)$ and $V(z_2, z_4)$ in the three cases. It is not a strict transform, because $\operatorname{Sing}(D_R)$ lies in the first centre.

**Corollary 5.3.13 (the ties of Proposition 5.2.27).** Proposition 5.2.27, part 3, holds without the hypothesis (H) when $\nu$ has rank one, in this form: there is $n \ge 0$ such that the first $n$ steps of the quadratic sequence of $Q$ have the chart $a$ with all residues $0$ and $e = 2$, and step $n + 1$ gives a smooth or multiplicative ring. If step $n + 1$ has all residues $0$, the ring is multiplicative. More precisely, the field $Q$ of Section 5.2 is a logarithmic field with $f = (2b - c, c - b, d - c, -d)$, $F = (b, c, d)$, $S = \{a\}$ and $\ker m = ke_a$. So the blowup of $V(b, c, d)$ ends $D$ along every valuation with residue field $k$, and point blowups end $D$ along every valuation of rank one, ties included. This settles the ties of Remark 5.2.28 that the remark leaves open.

Node: SG000000BR · Lean: none

Status: proved here. Computed check: `t21.py`.

*Proof.* The linear parts of $f_b, f_c, f_d$ are $c - b$, $d - c$ and $-d$, which span the space of linear forms in $b, c, d$. So $F = (b, c, d)$ by Nakayama's lemma, $S = \{a\}$, and the block of $m$ on the rows and columns $b, c, d$ has determinant $-1$. So $\ker m = ke_a$. Corollary 5.3.10, part 1, gives the claim on $V(b, c, d)$. For the quadratic sequence, Lemma 5.3.9 shows that every branch of a point blowup other than the toric chart $a$ is smooth or multiplicative. The proof of Corollary 5.3.10, part 2, shows that the toric chart $a$ gives a logarithmic field $D_{R'}$ with $F' = (y_b, y_c, y_d)$ and $S' = \{a\}$. Its coefficients have order $2$, so $e = 2$, and the argument repeats. The same proof bounds the number $n$ of these steps. If step $n + 1$ has all residues $0$, then the hypothesis (H) holds up to step $n + 1$, and Proposition 5.2.27, part 3, says that the ring is multiplicative. $\square$

### Point blowups alone fail for $|S| = 2$

**Example 5.3.14 (the logarithmic form of Proposition 5.2.25).** Let $p \ge 3$ and $R = k[u_1, \dots, u_4]_{(u)}$, and let
$$G = u_2\,\theta_1 + (u_3 - u_2)\,\theta_2 - u_3\,\theta_3,$$
the logarithmic field of $J_{3,1}$ from Theorem 5.3.12, with $F = (u_2, u_3)$ and $S = \{1, 4\}$. In the coordinates $z_1 = u_1$, $z_2 = u_1u_2$, $z_3 = u_1u_2u_3$, $z_4 = u_4$ it is the $p$-closed field $z_2\partial_1 + z_3\partial_2$. Let $\nu$ be a valuation of rank one with residue field $k$, centred at the origin, with $\nu(u_1)/\nu(u_4) \notin \mathbb{Q}$ and $\nu(u_2), \nu(u_3) > \nu(u_1) + \nu(u_4)$. Then no ring of the quadratic sequence along $\nu$ is smooth or multiplicative for $D = G$. The centre $V(u_2, u_3)$ ends $D$ in one step (Corollary 5.3.10, part 1).

Such valuations exist. An example is the monomial valuation with $\nu(u_1) = 1$, $\nu(u_2) = 3 + \sqrt 3$, $\nu(u_3) = 3 + \sqrt 5$ and $\nu(u_4) = \sqrt 2$. Its value group $\mathbb{Z} + \mathbb{Z}\sqrt 2 + \mathbb{Z}\sqrt 3 + \mathbb{Z}\sqrt 5$ has rational rank $4$, and distinct monomials have distinct values, so the residue field is $k$. It is an Abhyankar valuation [Abh56]. In the coordinates $z$ its values are $\nu(z) = (1, 4 + \sqrt 3, 7 + \sqrt 3 + \sqrt 5, \sqrt 2)$, which increase along the chain $z_1, z_2, z_3$, so the chain sequence of $J_{3,1}$ along $\nu$ reaches this $G$.

Node: SG000000BR · Lean: none

Status: proved here. The values of the example are chosen here. Valuations of rational rank $2$ with residue field $k$ and the same property should also exist; we do not prove this. Computed check of the tie case: `t22.py`.

*Proof.* We show by induction on $q$ that the ring $R_q$ of the quadratic sequence has parameters $(x, w, y_2, y_3)$, with values $a_q, b_q, c_q, d_q$, such that the following hold. $D_{R_q} = G_q = \sum_v\ell_v\theta_v$ is a logarithmic field whose forms $\ell_v$ are linear forms in $y_2, y_3$ with coefficients in $\mathbb{F}_p$ that span the space of linear forms in $y_2, y_3$. The numbers $a_q, b_q$ are rationally independent, and $c_q, d_q > a_q + b_q$. For $q = 0$ take $(x, w, y_2, y_3) = (u_1, u_4, u_2, u_3)$.

Step. Since $a_q \ne b_q$ and $c_q, d_q > a_q + b_q$, the minimum of the four values is attained only once, at $x$ or at $w$. Say at $x$. The point blowup along $\nu$ uses the chart $x$ with all residues $0$. By Lemma 5.3.5 the new forms are $\ell_x$ and $\ell_v - \ell_x$ for $v \ne x$. They are linear forms in $y_2 = xy'_2$ and $y_3 = xy'_3$, so they are $x$ times linear forms in $y'_2, y'_3$, obtained from the old ones by an invertible matrix. They still span. So $G_q = xG_{q+1}$, where $G_{q+1}$ is a logarithmic field of the same shape. Only $x$ can divide all coefficients of $G_{q+1}$ (the remark after Lemma 5.3.4), and $x$ does not, because the forms of $y'_2$, $y'_3$ and $w$ do not contain $x$ and do not all vanish. So $D_{R_{q+1}} = G_{q+1}$. The new values are $a_{q+1} = a_q$, $b_{q+1} = b_q - a_q$, $c_{q+1} = c_q - a_q$ and $d_{q+1} = d_q - a_q$. The pair $(a_{q+1}, b_{q+1})$ is again rationally independent. The case of $w$ is symmetric. In both cases $a_{q+1} + b_{q+1} = a_q + b_q - \min(a_q, b_q)$, and $c_{q+1} = c_q - \min(a_q, b_q)$. So $c_q = c_0 - (a_0 + b_0) + (a_q + b_q) > a_q + b_q$, because $c_0 > a_0 + b_0$. The same holds for $d_q$.

All coefficients of $G_q$ lie in $\mathfrak{m}_q^2$, so $e(R_q) \ge 2$, and $D_{R_q}$ is singular and not multiplicative by Lemma 5.2.7, part 4. $\square$

If $\nu(u_1)/\nu(u_4)$ is rational, the subtraction stops at a tie $\nu(x) = \nu(w)$. The tie branch has $\tau = e_x + \tau_we_w \in \ker m$ and $B(\tau) = 0$, so Lemma 5.3.9 does not exclude a bad branch. Computed (`t22.py`, $p = 5$): the point blowup of $G$ has two bad toric branches, the charts $u_1$ and $u_4$, with $e = 2$, and four bad tie points, the points with the residue $c \in \mathbb{F}_5^\times$ of $u_4/u_1$. The script sees each tie point in the chart $u_1$ and in the chart $u_4$. These tie points are nilpotent of Jordan type $(2, 1, 1)$ and flag adapted, so Theorem 5.3.7 applies to them again.

### Flag adapted fields of type $(4)$

For a flag adapted field, Theorem 5.3.7 reduces the problem to the logarithmic field $G$ of part 4. In the toric chart, $g_{c,i} = a_{c,ii} + a_{c,i,i+1}u_{c,i+1} + a_{c,i,i+2}u_{c,i+1}u_{c,i+2} + \cdots$, and the only old parameters that stay linear in the $u$ are the heads $z_{c,1} = u_{c,1}$. So the linear part of $g_{c,i}$ is $u_{c,i+1}$ (absent for $i = r_c$) plus the part of the linear part of $a_{c,ii}$ in the heads.

Now let the type be $(4)$, with one chain $z_1, \dots, z_4$, $D_R(z_i) = \sum_{k \ge i}a_{ik}z_k$, $a_{i,i+1}(0) = 1$ and $a_{ii} \in \mathfrak{m}$. Let $\psi_i \in k[[u_1]]$ be the image of $a_{ii}$ in $\widehat{R}/(z_2, z_3, z_4) \cong k[[z_1]]$, with $z_1 = u_1$. Let $K = \min_i\operatorname{ord}\psi_i \in \{1, 2, \dots\} \cup \{\infty\}$, and let $c_i$ be the coefficient of $u_1^K$ in $\psi_i$. Let $\alpha_i$ be the coefficient of $u_1$ in $\psi_i$. So $K = 1$ if and only if $\alpha \ne 0$, and then $c = \alpha$.

**Lemma 5.3.15 (the chain logarithmic field of type $(4)$).** In the situation above, $f_i \equiv \psi_i - \psi_{i-1} \bmod (u_2, u_3, u_4)$ with $\psi_0 = 0$, and $\sum_if_i = a_{44}$. The linear part matrix has the rows $(\alpha_1, 1, 0, 0)$, $(\alpha_2 - \alpha_1, -1, 1, 0)$, $(\alpha_3 - \alpha_2, 0, -1, 1)$ and $(\alpha_4 - \alpha_3, 0, 0, -1)$, in the columns $u_1, \dots, u_4$. So $\det m = -\alpha_4$.

Node: SG000000BR · Lean: none

Status: proved here, elementary.

*Proof.* The map $R \to R'/(u_2, u_3, u_4)$ sends $z_1$ to $u_1$ and $z_k$ to $0$ for $k \ge 2$, because $z_k = u_1\cdots u_k$. The terms $a_{ik}u_{i+1}\cdots u_k$ with $k > i$ lie in $(u_{i+1})$. So $g_i \equiv \psi_i$. The sum telescopes to $g_4 = a_{44}$. The linear part of $g_i$ is $\alpha_iu_1 + u_{i+1}$ for $i \le 3$ and $\alpha_4u_1$ for $i = 4$, because the linear terms of $a_{ii}$ in $z_2, z_3, z_4$ have order at least $2$ in the $u$. This gives the rows. Adding all rows to the last row gives the row $(\alpha_4, 0, 0, 0)$, and the expansion along it gives $\det m = -\alpha_4$. $\square$

**Theorem 5.3.16 (type $(4)$).** Let $D_R$ be flag adapted of type $(4)$, $p \ge 5$, and let $\nu$ follow the chain sequence to the logarithmic field $G$ of Lemma 5.3.15.

1. If $K = \infty$, then $F = (u_2, u_3, u_4)$ and $S = \{1\}$. One blowup of $V(u_2, u_3, u_4)$ ends $D$, and if $\nu$ has rank one, finitely many point blowups also end $D$.
2. If $K < \infty$, apply point blowups along $\nu$. In each of the first $K - 1$ of them, every branch other than the toric chart $u_1$ ends $D$, and the toric chart gives a logarithmic field of the same kind. At the $K$-th point blowup every branch ends $D$, except possibly the tie point with residue vector proportional to $\tau = (1, -c_1, -c_2, -c_3)$. That point can be bad only if $c_4 = 0$ and one of the following holds:
    1. $K \equiv -1 \bmod p$, $c_2 = c_3 = 0$;
    2. $K \equiv -1/2 \bmod p$, $c_2 = -c_1/2$, $c_3 = 0$;
    3. $K \equiv -1/3 \bmod p$, $c_1c_2c_3 \ne 0$, $c_3 = -(1 + K)c_1 - c_2$ and $4c_1^2 + 9c_1c_2 + 9c_2^2 = 0$.
3. In particular, if $c_4 \ne 0$, that is $\operatorname{ord}\psi_4 = K$, then $K$ point blowups end $D$. If $K = 1$, that is $\alpha \ne 0$, then one point blowup ends $D$, because for $p \ge 5$ none of $1 \equiv -1, -1/2, -1/3$ holds.

Node: SG000000BR · Lean: none

Status: proved here. Parts 2 and 3 and the first claim of part 1 hold for every valuation with residue field $k$. Computed checks: `t26.py` and `t28.py` check the linear algebra of part 2; `ref42.py` checks part 2 against the actual blowups; `t29.py`, `t31.py` and `t30.py` show that the patterns occur for $p$-closed fields.

*Proof.* 1. All $\psi_i = 0$, so $F \subseteq (u_2, u_3, u_4)$ by Lemma 5.3.15. The linear parts $u_2$, $u_3 - u_2$, $u_4 - u_3$ of $f_1, f_2, f_3$ are independent, so $(f_1, f_2, f_3) = (u_2, u_3, u_4)$ by Nakayama's lemma. So $F = (u_A)$ with $A = \{2, 3, 4\}$ and $S = \{1\}$. Apply Corollary 5.3.10.

2. Let $d^{(n)} \in k^4$ be the vector of the coefficients of $u_1^n$ in $(f_v \bmod (u_2, u_3, u_4))_v$. So $d^{(n)}_v$ is the coefficient of $u_1^n$ in $\psi_v - \psi_{v-1}$, $d^{(n)} = 0$ for $n < K$, $\sum_vd^{(K)}_v = c_4$, and $d^{(K)} \ne 0$. Let $M_A$ be the $4 \times 3$ block of $m$ on the columns $u_2, u_3, u_4$, and let $E$ be the matrix that subtracts row $1$ from rows $2$, $3$ and $4$.

Claim: after $q \le K - 1$ toric point blowups in the chart $u_1$, the field $D_{R_q}$ is the logarithmic field $x^{-q}G$, with the parameters $x = u_1$ and $Y_w = u_w/x^q$ for $w = 2, 3, 4$, the coefficients $f^{(q)} = x^{-q}E^qf$, and the linear part matrix $m^{(q)} = [\,E^qd^{(q+1)} \mid E^qM_A\,]$. Indeed, Lemma 5.3.5 replaces $f$ by $Ef$ at each toric step. A monomial $u_1^a\prod_wu_w^{b_w}$ becomes $x^{a + q|b|}Y^b$, and every monomial of $f_v$ has $|b| \ge 1$, or $b = 0$ and $a \ge K > q$. So the division by $x^q$ is exact, and the result $x^{a + q|b| - q}Y^b$ is linear only if $|b| = 1$ and $a = 0$, or $b = 0$ and $a = q + 1$. This gives $m^{(q)}$. The block $E^qM_A$ has rank $3$, so $x$ does not divide all the new coefficients, and by the remark after Lemma 5.3.4 the field $x^{-q}G$ is saturated.

For $q < K - 1$ the first column of $m^{(q)}$ is $0$ and $\ker m^{(q)} = ke_1$. By Lemma 5.3.9 with $B$ equal to all indices, only the toric chart $u_1$ can be bad at the next point blowup.

Let $q = K - 1$. The left kernel of $M_A$ is spanned by $(1, 1, 1, 1)$, so the cofactors of the first column of $[d^{(K)} \mid M_A]$ are proportional to $(1, 1, 1, 1)$. The first one is $-1$. Since $\det E = 1$, we get $\det m^{(q)} = -\sum_vd^{(K)}_v = -c_4$. If $c_4 \ne 0$, Corollary 5.3.10, part 1, ends $D$. Let $c_4 = 0$. Then $d^{(K)}$ lies in the column space of $M_A$, and $M_At = -d^{(K)}$ has the unique solution $t = (t_2, t_3, t_4) = (-c_1, -c_2, -c_3)$ (solve the rows from the top). So $\ker m^{(q)} = k(1, t)$ with $t \ne 0$. By Lemma 5.3.9, the only branch that can be bad is the tie point with residue vector $\tau = (1, t)$. It lies in the chart $u_1$, and there $B(\tau)$ is the restriction to $T = \{j : t_j \ne 0\}$ of $\operatorname{diag}(t)\,C_K$. Row $j$ of $C_K$ is row $j$ of $E^qM_A$ minus row $1$ of $E^qM_A$, that is, $M_{A,j} - KM_{A,1}$:
$$C_K = \begin{pmatrix} -1 - K & 1 & 0 \\ -K & -1 & 1 \\ -K & 0 & -1 \end{pmatrix}.$$
The saturated field at the point does not depend on the chart, up to a unit, so we can compute in the chart $u_1$. The rows of $\operatorname{diag}(t)C_K$ outside $T$ are $0$ and add only zero eigenvalues. So $B(\tau)$ is nilpotent if and only if $\operatorname{diag}(t)C_K$ is, if and only if the coefficients
$$e_1 = -(1 + K)t_2 - t_3 - t_4, \qquad e_2 = (2K + 1)t_2t_3 + (K + 1)t_2t_4 + t_3t_4, \qquad e_3 = -(3K + 1)t_2t_3t_4$$
of its characteristic polynomial vanish. If $t_2 = 0$, then $e_1 = e_2 = 0$ give $t_3 = t_4 = 0$, which is false. If $t_2 \ne 0 = t_3$, then $e_2 = (K + 1)t_2t_4 = 0$ and $e_1 = 0$ give $t_4 = 0$ and $K \equiv -1$: case 1. If $t_2t_3 \ne 0 = t_4$, then $2K + 1 \equiv 0$ and $t_3 = -(1 + K)t_2 = -t_2/2$: case 2. If $t_2t_3t_4 \ne 0$, then $3K + 1 \equiv 0$, $t_4 = -(1 + K)t_2 - t_3$, and $e_2 = (2K + 1)t_2t_3 - ((K + 1)t_2 + t_3)^2$, which for $K = -1/3$ is $-(4t_2^2 + 9t_2t_3 + 9t_3^2)/9$: case 3. With $t_{j+1} = -c_j$ this gives the three patterns.

3. This follows from part 2. $\square$

### A dicritical blowup to a multiplicative field

**Example 5.3.17 (a nilpotent field that becomes multiplicative in one blowup).** Let $p \ge 3$ and
$$D = z_1z_2\,\partial_2 + (2z_1z_3 + z_2)\,\partial_3$$
on $k[z_1, \dots, z_4]_{(z)}$. Then $D$ is saturated and $p$-closed with $D^p = z_1^{p-1}D$, $e = 1$, and its linear part $\bar z_3 \mapsto \bar z_2$ is nilpotent and not zero, of Jordan type $(2, 1, 1)$. The centre $Z = V(z_1, z_2)$ lies in $\operatorname{Sing}(D)$. Its blowup along any valuation with residue field $k$ gives the following.

1. In the chart $z_1$ with residue $0$, the transform is $z_1D'$ with $D' = y\,\partial_y + (y + 2z_3)\,\partial_3$ and $y = z_2/z_1$. So $a = 1$, and $D'$ is multiplicative.
2. In the chart $z_1$ with a nonzero residue, and in the chart $z_2$, the field is smooth.

So the answer to open case 4 of Section 5.2 is yes: a nilpotent field with $e = 1$ can become multiplicative in one blowup, through a dicritical blowup.

Node: SG000000BR · Lean: none

Status: proved here. Computed check: `t20.py`, for $p = 3, 5, 7$.

*Proof.* The coefficients $z_1z_2$ and $2z_1z_3 + z_2$ have no common factor, so $D$ is saturated. The elements $z_1$ and $z_4$ are constants of $D$, and $D$ acts on $(z_2, z_3)$ by the matrix $N$ with the rows $(z_1, 0)$ and $(1, 2z_1)$ over $k[z_1]$. The matrix $N$ has the distinct eigenvalues $z_1$ and $2z_1$ over $k(z_1)$, and $2^p = 2$, so $N^p = z_1^{p-1}N$. Two derivations that agree on the parameters are equal, so $D^p = z_1^{p-1}D$. The linear part is given by $D(z_3) \equiv z_2$ and $D(z_j) \equiv 0$ for $j \ne 3$.

1. With $z_2 = z_1y$: $D(z_1) = 0$, $D(y) = D(z_2)/z_1 = z_1y$ and $D(z_3) = z_1(2z_3 + y)$. So $D = z_1D'$. The coefficients $y$ and $y + 2z_3$ have no common factor, so $D'$ is saturated. Its linear part has the eigenvalues $1$ and $2$ on $(y, z_3)$ and $0$ on $z_1, z_4$, so it is semisimple and not zero. By Lemma 5.2.7, part 4, $D'$ is multiplicative.

2. With $z_2 = z_1(y + \tau)$ and $\tau \ne 0$: $D(y) = z_1(y + \tau)$, so $D = z_1D''$, and the $\partial_y$-coefficient $y + \tau$ of $D''$ is a unit. With $z_1 = z_2w$: $D = z_2(-w^2\partial_w + wz_2\partial_{z_2} + (2wz_3 + 1)\partial_3)$, and $2wz_3 + 1$ is a unit. $\square$

In the chart $z_1$ the exceptional divisor is invariant, since $D'(z_1) = 0$. The normal linear part of $D$ along $Z$ is radial with $h = 0$, because $D(z_1) = 0$ and $D(z_2) = z_1z_2 \in (z_1, z_2)^2$, as Lemma 5.2.15, part 3, requires. The field $D$ is also flag adapted, with the chain $z_3, z_2$ and the singletons $z_1, z_4$. Its chain centre $V(z_2, z_3)$ leads by Theorem 5.3.7 to the logarithmic field $(2z_1 + u)\theta_{z_3} - (z_1 + u)\theta_u$ with $u = z_2/z_3$ and $F = (z_1, u)$, which $V(z_1, u)$ ends. Example 5.3.17 uses a different centre, which is not a chain centre.

### Degenerate logarithmic fields and fields that are not flag adapted

A degenerate logarithmic field has a kernel vector of $m$ with a nonzero entry outside $S$. For such a field Corollary 5.3.10 does not apply, and Lemma 5.3.9 allows bad tie branches: a residue vector $\tau \in \ker m$ with $B(\tau)$ nilpotent. After such a tie the new point is nilpotent, and the loop "logarithmic field, bad tie, nilpotent point, chain lemma" closes only if the new point is flag adapted. The next two examples show what can happen in dimension $4$. Both have $p = 5$, and we give $D$ as the list $(D(u_0), D(u_1), D(u_2), D(u_3))$.

**Example 5.3.18 (an invariant surface in the singular locus).** Let
$$D = \big(u_1 + u_0u_1,\ 2u_2^2 + 2u_1u_2 - u_1^2 + 2u_0u_2 + u_0u_1,\ -u_2^2 - 2u_1u_2 - u_0u_2,\ -u_2u_3 - u_0u_3\big).$$
Its linear part is $\bar u_0 \mapsto \bar u_1$, and $D(u_1) \equiv 2u_2(u_2 + u_0) \bmod u_1$, so $D$ is not flag adapted in these coordinates. Put $w = u_0 + u_2$. Then $D(w) = u_1(1 + u_0 - 2u_2) - u_2w$, $D(u_1) = 2u_2w + u_1(2u_2 - u_1 + u_0)$, $D(u_2) = -u_2(w + 2u_1)$ and $D(u_3) = -u_3w$. So all coefficients vanish on the smooth surface $V(u_1, w)$, the surface is invariant, and at the origin the normal linear part is nilpotent.

Node: SG000000BR · Lean: none

Status: the identities are proved here by hand. Computed: `t25.py` tries small unipotent linear changes of the coordinates and finds no coordinate centre that ends $D$ in one step. Whether the blowup of $V(u_1, w)$ always gives flag adapted points is open.

**Example 5.3.19 (a nilpotent point that is not flag adapted, even formally).** Let
$$D = \big(u_1 - u_0u_1,\ u_2^2 + 2u_1u_2 - 2u_1^2 - u_0u_1,\ -2u_2^2 - u_0u_2,\ 2u_2u_3 - 2u_1u_3 + u_0u_3\big).$$
It is $p$-closed, and it occurs on a bad tie branch, with chart $u_1$ and residues $(0, 4, 0)$, of the point blowup of the degenerate quadratic logarithmic field with linear part matrix $m$ with the rows $(4, 0, 0, 0)$, $(2, 1, 1, 4)$, $(3, 1, 1, 0)$ and $(2, 0, 0, 2)$. The field $D$ is not flag adapted for any formal parameters. The same holds for the cusp field $2z_2\partial_1 + 3z_1^2\partial_2$ of Example 5.2.21.

Node: SG000000BR · Lean: none

Status: the obstruction is proved here. Computed: `t27.py` finds this field on the branch named above and checks that it is $p$-closed.

*Proof.* The image of $L$ is spanned by $\bar u_1$. So in every lift of a Jordan basis the tail of the chain of length $2$ is $u'_1 = cu_1 + h$ with $c \ne 0$ and $h \in \widehat{\mathfrak{m}}^2$. The part of degree $2$ of $D(h)$ is $\bar L(h_2)$, where $h_2$ is the part of degree $2$ of $h$ and $\bar L = u_1\partial_{u_0}$ acts on quadratic forms. So it lies in $(u_1)$. Hence the part of degree $2$ of $D(u'_1)$ is $cu_2^2$ modulo $(u_1)$. The flag condition needs $D(u'_1) \in (u'_1)$. Since $D(u'_1)$ has no linear part, this forces $D(u'_1) \in u'_1\widehat{\mathfrak{m}}$, and each element of $u'_1\widehat{\mathfrak{m}}$ has its part of degree $2$ in $(u_1)$. This is false. For the cusp field, the part of degree $2$ of $D(z_2)$ is $3z_1^2 \notin (z_2)$, and $\bar L$ maps quadratic forms into $(z_2)$, so the same argument works. $\square$

The same argument gives a necessary condition for type $(2, 1, 1)$: if $D$ is flag adapted in some formal coordinates and $\bar z_2$ spans the image of $L$, then the part of degree $2$ of $D(z_2)$ lies in $(z_2)$ for every lift $z_2$.

### The assembly

**Theorem 5.3.20 (what is proved for G5.2 in the nilpotent order one case).** Let $D_R$ be saturated and $p$-closed with $e(R) = 1$ and nonzero nilpotent linear part, and let $\nu$ be a valuation centred at $\mathfrak{m}$ with residue field $k$. Then $D$ ends after finitely many blowups of regular centres along $\nu$ in each of the following cases.

1. $D_R$ is linear in some parameters, of type $(4)$ with $p \ge 5$, $(3, 1)$ with $p \ge 3$, or $(2, 2)$, with at most $4$, $3$ and $3$ blowups (Theorem 5.3.12).
2. $D_R$ is flag adapted, and $\nu$ meets a tie or a reversed inequality in a chain sequence (Theorem 5.3.7).
3. $D_R$ is flag adapted, and its chain logarithmic field has $F = (u_A)$, or $\det m \ne 0$, or $F = (u_A, u_s^K)$ with $S = \{s\}$ (Corollary 5.3.10, Proposition 5.3.11).
4. $D_R$ is flag adapted of type $(4)$ with $p \ge 5$, and $(K, c)$ is not one of the patterns of Theorem 5.3.16, part 2. In particular if $\alpha \ne 0$, or $\operatorname{ord}\psi_4 = K$, or $K = \infty$.

In all these cases the centres are, in order, coordinate centres $V(z_{c,i}, z_{c,i+1})$ for a lift of a Jordan basis, coordinate centres of the logarithmic field, and points.

Node: SG000000BR · Lean: none

Status: proved here, from the results named. The valuation can have any rank, except for the option "point blowups" in Corollary 5.3.10, part 2, and Theorem 5.3.16, part 1, which needs rank one.

So Conjecture 5.2.11 holds for these fields, for every $\nu$ of the Setting and $R$ as given. A linear part that is neither semisimple nor nilpotent does not occur for a $p$-closed field with $e = 1$, by Lemma 5.2.7, part 2.

### Computed evidence

All runs are exact over $\mathbb{F}_p$, with residues in $\mathbb{F}_p$, by the scripts of experiment X3b. The scripts classify the saturated transform at each branch as smooth, $e = 1$ with a linear part that is not nilpotent, $e = 1$ nilpotent with its Jordan type, or $e \ge 2$. A transform of a $p$-closed field is $p$-closed, so the second class is multiplicative (Lemma 5.3.4). A branch is *bad* if it is in the third or the fourth class.

- Theorem 5.3.12 (`t4.py`, $p = 5$). For each type the script runs the chain sequence in the toric charts, finds $a = 0$ at each step and the logarithmic field of the proof, and then runs the blowup of $V(u_A)$ in all charts and for all residue vectors: $75$, $10$ and $10$ branches, none bad. Along the test valuations `nuA2`, `nuB`, `nuB2`, `nuC2` and `nuP` of Example 5.2.30, the sequence for $J_4$ ends with a multiplicative ring at $R_4$ (`t5.py`). Along `nuC2`, point blowups alone ran $30$ steps without an end (Section 5.2, open case 5). Along `arcZ` and `nuG` it ends with a smooth ring at $R_1$, as Theorem 5.3.7, part 2, predicts for those orders of values.
- Corollary 5.3.13 (`t21.py`). All $496$ tie branches for $p = 5$ and all $1368$ for $p = 7$ of the point blowup of $Q$ are smooth or multiplicative. The toric charts $b$, $c$, $d$ are multiplicative, the toric chart $a$ gives a field of the same shape, and the blowup of $V(b, c, d)$ has no bad branch.
- Lemma 5.3.9 (`ref32.py`). Random logarithmic fields with $F \subseteq (u_B)$, $|B| \in \{2, 3, 4\}$, a random linear part (often with a forced kernel vector) and random quadratic terms in $(u_B)$. For every chart and residue vector of the blowup of $V(u_B)$ the script compares "bad" with "$m\tau = 0$ and $B(\tau)$ nilpotent". For $p = 5$: $62810$ branches, $38$ bad; for $p = 7$: $28980$ branches, $9$ bad. There was no disagreement in either direction.
- Theorem 5.3.16 (`t26.py`, `t28.py`). The list of pairs $(K \bmod p, t \in \mathbb{F}_p^3)$ with $\operatorname{diag}(t)C_K$ nilpotent agrees with the three patterns for every prime $p \le 31$ (`t28.py`; `t26.py` covers $p \le 23$ with the kernel condition).
- Theorem 5.3.16 (`ref42.py`). Random flag adapted fields of type $(4)$ with $a_{ii} = c_iz_1^K$ plus terms that vanish on $u_2 = u_3 = u_4 = 0$ and random $a_{i,i+2}$, with every vector of the three patterns forced. The script runs the chain sequence, $K - 1$ toric point blowups with all other branches checked, and all branches of the $K$-th point blowup. For $(p, K) = (5, 2)$, $(7, 2)$, $(7, 3)$ and $(5, 4)$: $54$, $68$, $68$ and $34$ fields. Exactly the $8$, $6$, $12$ and $4$ fields with a pattern (cases 2, 3, 2 and 1) have one bad point, at the predicted residue vector, and the others have none. There were no mismatches. So in these runs the exceptional tie point is really bad, and the patterns are sharp.
- Theorem 5.3.16, realization (`t29.py`, `t31.py`). In the family $D(z_i) = z_{i+1} + c_iz_1^Kz_i$, the $p$-closed members with $c \ne 0$ are exactly the case 2 vectors $c = (a, -a/2, 0, 0)$ for $(p, K) = (5, 2)$ and $(7, 3)$, exactly the case 1 vectors $(a, 0, 0, 0)$ for $(5, 4)$, and there are none for $(5, 3)$ and $(7, 4)$. For $K = 1$ there are $8$ members with $c_4 = 0$ for $p = 5$ and $12$ for $p = 7$ (`t29.py`), and $40$ and $84$ members with $c_4$ free (`t31.py`), none with a pattern. For the tested pairs with $K \ge 2$, no $p$-closed member has $c_4 \ne 0$.
- Theorem 5.3.16, a traced case (`t30.py`, $p = 5$). For $D = (z_2 + z_1^3, z_3 + 2z_1^2z_2, z_4, 0)$, case 2, the chain sequence gives a logarithmic field with $e = 2$, the toric point blowup keeps $e = 2$, and the second point blowup has one bad point, $\tau = (1, 4, 3, 0)$, which the script sees in three charts. It is nilpotent of type $(3, 1)$ and $p$-closed. A search with Jordan chain centres and logarithmic centres (`resolver3.py`) ends every branch over it, with two chain blowups and one logarithmic centre on the way.
- Example 5.3.17 (`t20.py`, $p = 3, 5, 7$): the chart $z_1$ has $a = 1$ and a linear part with the eigenvalues $1, 2$; all other branches are smooth.
- Degenerate logarithmic fields (`t10.py`, $p = 5$). In dimension $3$ the random sample has $183$ degenerate $p$-closed quadratic logarithmic fields, and $65$ of them have a bad branch after one point blowup. The bad branches that the script prints are nilpotent of type $(2, 1)$. In dimension $4$ the sample has one such field, with no bad branch.
- Degenerate logarithmic fields, a search (`t19.py`, `t19c.py`, $p = 5$). The scripts take random degenerate $p$-closed quadratic logarithmic fields and search for a sequence of blowups that ends every branch. At a point with $e = 1$ the search blows up the centre $V(z_{r-1}, z_r)$ of a longest Jordan chain. At a logarithmic field it blows up $V(u_A)$. Otherwise it blows up the smallest coordinate centre that contains all monomials of all coefficients, and a point only as the last choice. `t19c.py` adds two choices at a point with $e = 1$ where the chain centre is not invariant: an invariant coordinate centre of codimension $2$ after a small linear change, inside the singular locus if possible, or else the chain centre all the same. In dimension $3$ (`t19.py 3 3000 7 6`, depth at most $6$): $413$ fields, all ended, with no point blowup. In dimension $4$ (`t19c.py 20000 3 6 3000`, depth at most $6$, at most $3000$ nodes for each field): $63$ fields. The search ended $60$ of them, and it stopped at the node bound for the other $3$, which stay undecided. Along the way the search met $618$ points with $e = 1$ whose chain centre is not invariant. So these data do not contradict open case 1 below, and they show that points that are not flag adapted are frequent.

### Exercises

1. Check the three logarithmic fields in the proof of Theorem 5.3.12 by the formula of Theorem 5.3.7, part 3.
2. Ignore $p$-closedness. Show that the field $J_4 + z_1\sum_j\alpha_jz_j\partial_j$ is saturated and flag adapted, and compute $\det m$ for its chain logarithmic field. Compare with Lemma 5.3.15.
3. In Theorem 5.3.7, part 2, compute the transform in the chart $z_j$ with the residue $\tau \ne 0$, and check that the $\partial_y$-coefficient has the value $-\tau^2$.
4. Let $G$ be the logarithmic field of type $(2, 2)$ of Theorem 5.3.12. Show that point blowups alone do not end it along a valuation of rank one with $\nu(u_1)/\nu(u_3)$ irrational and $\nu(u_2), \nu(u_4)$ large. Hint: follow the proof of Example 5.3.14.
5. In Theorem 5.3.16, part 2, case 1, write the field after the chain sequence for $p = 5$, $K = 4$ and $c = (1, 0, 0, 0)$, and find the bad point by Lemma 5.3.9.
6. Show that the field $Q^{(n)}$ of the proof of Proposition 5.2.27 is a nondegenerate logarithmic field with $S = \{a\}$ for every $n$.
7. In Example 5.3.17, compute the blowup of the chain centre $V(z_2, z_3)$ and check the logarithmic field given after the example.

### Open cases

Each item is open. The plan files them as research issues of milestone G5.

1. Degenerate logarithmic fields (tamnd/singularity-handbook#1301). Lemma 5.3.9 reduces each of them to finitely many tie points, so the open step is again a nilpotent point. This includes the three patterns of Theorem 5.3.16, part 2. A precise form: every degenerate $p$-closed logarithmic field in dimension at most $4$ ends along every valuation of rank one, by coordinate centres, Jordan chain centres and invariant smooth centres inside the singular locus. The computed data support this in dimension $3$ and do not contradict it in dimension $4$.
2. Nilpotent fields that are not flag adapted (tamnd/singularity-handbook#1300 and #1302). Theorem 5.3.7 does not apply to them. Examples are the cusp field of Example 5.2.21 and Example 5.3.19, and Example 5.3.19 shows that such points occur inside the logarithmic half, so this case and case 1 are linked. For the cusp field, a product of a field in two variables with two constants, the theory in dimension $2$ should resolve it along every valuation; we do not prove this here.
3. Nilpotent points with $e \ge 2$ that are not logarithmic fields. Section 5.2, open case 5, along `nuC2` is one example of this kind under point blowups.
4. The general monomial ideal $F$. Toric blowups of coordinate centres principalize a monomial ideal, and Lemma 5.3.9 controls the ties. A full proof along a valuation of rank one is not written here.
5. Sharpness of the three patterns. The computed data show that the exceptional tie point is bad in the tested cases. Whether the new point is always flag adapted, so that an induction on the Jordan type closes type $(4)$, is open.

### What this section does not prove

- It does not prove Conjecture 5.2.11 in general. It proves it for the fields of Theorem 5.3.20.
- It does not treat nilpotent fields that are not flag adapted, except for Examples 5.3.18 and 5.3.19, which are only examples.
- It does not prove that the patterns of Theorem 5.3.16 always give a bad point. This is computed in some cases only.
- It does not prove that G5.2 implies G5.1. See Section 5.2.
- It gives no Lean proof.

### Status

- Definitions 5.3.1, 5.3.2 and 5.3.3 are definitions. Definitions 5.3.1 and 5.3.2 are new here.
- Lemmas 5.3.4, 5.3.5, 5.3.6, 5.3.9 and 5.3.15 are proved here, elementary.
- Theorem 5.3.7 (the Jordan chain centre lemma), Corollary 5.3.10, Proposition 5.3.11, Theorem 5.3.12, Corollary 5.3.13, Theorem 5.3.16 and Theorem 5.3.20 are proved here. They are results of this project with no outside reading.
- Example 5.3.14 is proved here. Example 5.3.17 is proved here and computed. Example 5.3.18 is proved here for the identities and computed for the claim on coordinate centres. Example 5.3.19 is proved here for the obstruction and computed for its origin.
- Remark 5.3.8 is proved here.
- The open cases are open.

### Notes and references

- [Mat] H. Matsumura, Commutative Ring Theory (1986). Used: Nakayama's lemma in Corollary 5.3.13 and Theorem 5.3.16, and the facts of the Setting of Section 5.2.
- [Abh56] S. Abhyankar, On the valuations centered in a local domain, Amer. J. Math. 78 (1956). Used: the name Abhyankar valuation in Example 5.3.14, for a valuation whose rational rank plus the transcendence degree of its residue field equals the dimension.
- The results of this section come from research note 37 of the programme, with the corrections of its referee report (note 37a). The report found no wrong result. It added the hypothesis that $G$ is saturated in the logarithmic half, restricted the claims "for every valuation" to valuations with residue field $k$, replaced the existence argument for the valuations of Example 5.3.14 by the monomial valuation above, and gave the direct proof of Theorem 5.3.7.
- The computer data are in the folder `docs/experiments/x3b-jordan-chain/` of tamnd/singularity-lean (item G5.2-8, tamnd/singularity-lean#1336, merged in tamnd/singularity-lean#1337), with the libraries of experiment X3 (Section 5.2). The scripts are pure Python 3, and the README gives the command line and the run time of each script.
