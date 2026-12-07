---
title: "The class B points"
nodes: [SG000000BR, SG000000A7]
sources: [Mat, Jac]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The class B points

Section 5.7 ended every $p$-closed member of the families of Examples 5.7.9 and 5.7.14, except $200$ members of the $\gamma$ family. At these members the blowup of $\Gamma_a$ leaves an (S1) point $P_1$ of class B with $e_3 \ne 0$. By Proposition 5.7.17 the point $P_1$ has no flag with $K = \infty$, and the linear resolver of note 47 fails there (Remark 5.7.19). This section shows that each of these points is flag adapted with $K = 1$, for an explicit algebraic flag, and so ends. It is part of item G5.2-11 of the plan (tamnd/singularity-handbook#1426). The main results are these.

1. A trace lemma: if the singular locus of a flag adapted field of type $(4)$ contains a smooth curve $\Sigma$, then the trace of the linear part along $\Sigma$ has the leading term $((K + 1)c_1 + c_2 + c_3 + c_4)s^K$, and this coefficient vanishes for the three exceptional patterns (Lemmas 5.9.2 and 5.9.3). So $K \le \operatorname{ord}_\Sigma\operatorname{tr}$, and equality gives a flag that is not exceptional (Corollary 5.9.4). At the $200$ points every flag has $K = 1$ (Corollary 5.9.5).
2. For $6$ of the $10$ classes ($120$ members) the flag is linear, for every $p \ge 5$, and the point ends after at most $p + 7$ blowups in all (Theorem 5.9.8).
3. For the other $4$ classes ($80$ members) the flag is non linear, and it is found and checked by computer (Theorem 5.9.9).
4. All $200$ members end after at most $12$ blowups of regular invariant centres, so every $p$-closed member of both families ends (Theorem 5.9.10, Corollary 5.9.11).
5. A pair (Jordan type, $\Delta$) is defined, with $\Delta \in \{0, 1\}$ recording whether the point has a good flag. In the families of Section 5.7 it drops at every block. Whether it drops in general is open (Definition 5.9.13, Remark 5.9.15), and we list the open points (Problem 5.9.16).
6. A point of type $(4)$ at $p = 7$ with no flag, algebraic or formal, whose singular locus is the point alone (Example 5.9.18). It refutes the conjecture of open case 5 of Section 5.6. At $p = 5$ the degree $2$ obstruction to a flag vanishes at every point of type $(4)$ (Proposition 5.9.19). Section 5.10 ends this point.

As in Section 5.5, a claim is proved here, cited, computed, or open. The scripts of research notes 48 and 51 and of their referee reports, notes 48a and 51a, are not in a repository at the time of writing. An exact identity over a finite field and a complete enumeration of a finite set prove what they compute. Other runs are evidence only. We did not run Lean for this section.

### Setting

We keep the Setting of Section 5.7: $k$ is algebraically closed of characteristic $p \ge 5$, and $\nu$ is centred at the origin with residue field $k$, of any rank. Let $D$ be a $p$-closed member of the family of Example 5.7.14 (with $z_1^{p-1}$ and $z_1^p$ in place of $z_1^4$ and $z_1^5$ when $p \ge 7$), and let $P_1$ be an (S1) point at which the linear part is nilpotent, with $e_4 = b_4 = 0$. By the proof of Proposition 5.7.17 the germ of $H'$ at $P_1$ is a unit times the germ of $Y$ at $v^* = (0, -1, e_2, -e_2e_3)$. Put
$$w = v_2 + 1, \qquad V_3 = v_3 - e_2, \qquad Q = v_4 + e_2e_3,$$
so that $P_1$ is the origin. Then
$$Y(x) = w + x(\delta_1 + \varepsilon w), \qquad Y(w) = (e_2 + b_2w)(w - 1) + (1 + \gamma_2x)(V_3 + e_2),$$
$$Y(V_3) = (e_3 + b_3w)(V_3 + e_2) + (1 + \gamma_3x)(Q - e_2e_3), \qquad Y(Q) = 0.$$
Write $Y_0$ for the field in $(x, w, V_3)$ that we get by putting $Q = 0$ in the coefficients. Since $Q$ enters only through $Y(V_3)$, every $h(x, w, V_3)$ satisfies
$$Y(h) = Y_0(h) + h_{V_3}\,(1 + \gamma_3x)\,Q. \tag{5.9.a}$$
We use these facts.

1. $P_1$ is nilpotent of type $(4)$: in $(x, w, V_3, Q)$ the linear part maps $\bar x \mapsto \delta_1\bar x + \bar w$, $\bar w \mapsto \gamma_2e_2\bar x + (e_2 - b_2)\bar w + \bar V_3$, $\bar V_3 \mapsto -\gamma_3e_2e_3\bar x + b_3e_2\bar w + e_3\bar V_3 + \bar Q$ and $\bar Q \mapsto 0$, so $\bar x$ is a cyclic vector, and a nilpotent nonderogatory map is one Jordan block.
2. $Y$ is saturated near $P_1$: its linear part has rank $3$, and a field $hD''$ with $h$ in the maximal ideal has a linear part of rank at most $1$.
3. $Y$ is $p$-closed, by Lemma 5.2.3, as a unit multiple of the $p$-closed field $H'$.
4. The singular locus of $Y$ near $P_1$ is a smooth curve $\Sigma$ with the parameter $x$, and the trace of the linear part along $\Sigma$ is $-(\varepsilon + 2b_2 + b_3)\delta_1s/(1 + \varepsilon s)$ at $x = s$ (Proposition 5.7.17).

At $p = 5$ the scripts `e9b.py` and `s1check.py` of note 47 give $55$ class B representatives in $11$ classes of $5$, the class being the value of $(e_2, e_3, \delta_1, \gamma_2, \gamma_3)$. The class $(4, 0, 1, 1, 1)$ has $e_3 = 0$ and is ended by Proposition 5.7.18. The other $50$ representatives have $e_3 \ne 0$ and lie in $10$ classes. With the scalings $\sigma \in \mathbb{F}_5^\times$ they give the $200$ members of this section. Within a class the $5$ representatives have the same tuple $(e_2, e_3, \delta_1, \varepsilon, b_2, b_3, \gamma_2, \gamma_3)$, so the same field $Y$ (`traceB.py` of note 48 prints "distinct parameter sets: 1" for each class). A scaling multiplies all of these numbers by $\sigma$. For all $50$ representatives $\delta_1(\varepsilon + 2b_2 + b_3) \ne 0$ (`s1conormal.py` of note 47), and scaling keeps this.

### Normalized flags

In the flags below the coefficients $a_{i,i+1}(0)$ can differ from $1$, and $a_{ik}(0)$ can be nonzero for $k \ge i + 2$. Definition 5.3.1 asks for a lift of a Jordan basis. The next lemma shows that this costs nothing.

**Lemma 5.9.1 (normalizing a flag).** Let $D$ satisfy $D(z_i) = \sum_{k \ge i}a_{ik}z_k$ for a regular system of parameters $z_1, \dots, z_4$, with $a_{ii}(0) = 0$ and $a_{i,i+1}(0) \ne 0$. Put $\psi_i = a_{ii}|_\Gamma$ with $\Gamma = V(z_2, z_3, z_4)$, as a series in $u_1 = z_1|_\Gamma$, and define $K$ and $c$ as in Theorem 5.3.16.

1. There are $\lambda_i \in k^\times$ with $\lambda_1 = 1$ and $t_{ik} \in k$ such that $z'_i = \lambda_i(z_i + \sum_{k > i}t_{ik}z_k)$ lift a Jordan basis, so $D$ is flag adapted for $z'$ in the sense of Definition 5.3.1. The change keeps the ideals $I_j = (z_j, \dots, z_4)$, the curve $\Gamma$, the parameter $z_1|_\Gamma$, the series $\psi_i$, and so $K$ and $c$. The chain centres of $z'$ and of $z$ are the same.
2. For a unit $u$, the field $uD$ satisfies the same hypotheses for the same $z_i$, with $\psi_i$ replaced by $u|_\Gamma\psi_i$. So $K$ does not change and $c$ is multiplied by $u(0)$. The three patterns of Theorem 5.3.16, part 2, are homogeneous in $c$, so $uD$ is in a pattern if and only if $D$ is.

Node: SG000000BR · Lean: none

Status: proved here.

*Proof.* 1. Let $L$ be the linear part, acting on the cotangent space. Then $L(\bar z_i) = \sum_{k > i}a_{ik}(0)\bar z_k$. Put $\bar z'_1 = \bar z_1$ and $\bar z'_{i+1} = L(\bar z'_i)$. By induction $\bar z'_i = \lambda_i(\bar z_i + \sum_{k > i}t_{ik}\bar z_k)$ with $\lambda_i = \prod_{j < i}a_{j,j+1}(0) \ne 0$, and $L(\bar z'_4) = 0$. Let $z'_i$ be the same linear combinations of the $z_k$. The change is triangular, so $(z'_j, \dots, z'_4) = I_j$, $D(z'_i) \in I_i$, and $D(z'_i) = \sum_{k \ge i}a'_{ik}z'_k$ with $a'_{ik}(0) = \delta_{k,i+1}$ for $k > i$, because $L(\bar z'_i) = \bar z'_{i+1}$. Modulo $I_{i+1}$ we have $z'_i \equiv \lambda_iz_i$ and $D(z'_i) \equiv \lambda_ia_{ii}z_i$, so $(a'_{ii} - a_{ii})z'_i \in I_{i+1}$. Since $z'_i$ is not a zero divisor modulo $I_{i+1}$, $a'_{ii} - a_{ii} \in I_{i+1} \subseteq I_2$. So $a'_{ii}$ and $a_{ii}$ agree on $\Gamma = V(I_2)$, and $z'_1 = z_1$, which gives the same $\psi_i$, $K$ and $c$. The first chain centre is $V(z'_3, z'_4) = V(z_3, z_4)$. In the chart that continues after it, $z_4 = z_3u_4$, so $z'_3 = \lambda_3z_3(1 + t_{34}u_4)$ is a unit times $z_3$, and $z'_2 \equiv \lambda_2z_2 \bmod (z_3)$. So the second centres $V(z'_2, z'_3)$ and $V(z_2, z_3)$ agree, and the same argument applies to the third.

2. $uD(z_i) = \sum_{k \ge i}ua_{ik}z_k$, so the new diagonal coefficients are $ua_{ii}$. Case 1 is $c_2 = c_3 = c_4 = 0$, case 2 is $c_2 = -c_1/2$ and $c_3 = c_4 = 0$, and case 3 is given by homogeneous equations in $c$ and by $c_1c_2c_3 \ne 0$. All are stable under $c \mapsto u(0)c$. $\square$

To get $a'_{i,i+1}(0) = 1$ for $uD$ itself, replace $z'_i$ by $u(0)^{i-1}z'_i$. We use this in the proofs below without comment.

### The trace lemma

**Lemma 5.9.2 (the trace lemma).** Let $D$ satisfy the hypotheses of Lemma 5.9.1 for algebraic or formal parameters $z_1, \dots, z_4$, with $K \le \infty$ and $c$ as there. Let $\Sigma$ be a smooth curve germ through $P$ contained in the singular locus of $D$, with $\mathcal{O}_\Sigma \cong k[[s]]$, and let $o_i = \operatorname{ord}_\Sigma z_i \in \{1, 2, \dots, \infty\}$. Let $J = (\partial D(z_i)/\partial z_j)_{ij}$ be the Jacobian matrix.

1. $o_1 = 1$, $o_2 \ge K + 1$, and $o_1 < o_2 < o_3 < o_4$, where $\infty < \infty$ is allowed. If $K = \infty$, then $\Sigma = \Gamma$.
2. $\operatorname{tr}J|_\Sigma \in \mathcal{O}_\Sigma$ does not depend on the choice of the parameters.
3. With $s = z_1|_\Sigma$,
$$\operatorname{tr}J|_\Sigma = \big((K + 1)c_1 + c_2 + c_3 + c_4\big)s^K + O(s^{K+1}).$$
If $K = \infty$, then $\operatorname{tr}J|_\Sigma = 0$.

For a unit $u$ we have $J_{uD}|_\Sigma = u|_\Sigma\,J|_\Sigma$, since the extra terms $D(z_i)\,\partial u/\partial z_j$ vanish on $\Sigma$. This agrees with the rule $c \mapsto u(0)c$ of Lemma 5.9.1.

Node: SG000000BR · Lean: none

Status: proved here. The lemma needs neither saturation nor $p$-closedness.

*Proof.* 1. The field vanishes on $\Sigma$, so $D(z_i)|_\Sigma = 0$ for all $i$, and the $a_{i,i+1}$ are units. From $a_{34}z_4 = -a_{33}z_3$ and $a_{33}(0) = 0$ we get $o_4 \ge o_3 + 1$. From $a_{23}z_3 = -(a_{22}z_2 + a_{24}z_4)$ and $a_{22}(0) = 0$ we get $o_3 \ge \min(o_2 + 1, o_4)$, and since $o_4 > o_3$, $o_3 \ge o_2 + 1$. From $a_{12}z_2 = -(a_{11}z_1 + a_{13}z_3 + a_{14}z_4)$ we get $o_2 \ge \min(o_1 + 1, o_3, o_4)$, so $o_2 \ge o_1 + 1$. The $z_i$ are regular parameters and $\Sigma$ is smooth, so the restriction of the maximal ideal maps onto the maximal ideal of $\mathcal{O}_\Sigma$ and some $o_i$ equals $1$. Hence $o_1 = 1$. Now $a_{11} = \psi_1(z_1) + (\text{an element of } I_2)$, so $\operatorname{ord}_\Sigma a_{11} \ge \min(K, o_2)$, and the same equation gives $o_2 \ge \min(\min(K, o_2) + 1, o_3, o_4)$. Since $o_3, o_4 > o_2$, this forces $o_2 \ge K + 1$. If $K = \infty$, then $o_2 = o_3 = o_4 = \infty$, so $\Sigma \subseteq \Gamma$, and both are smooth curves.

2. Let $z' = \phi(z)$ be other parameters and $\Phi = (\partial z'_i/\partial z_k)$. Then $D(z'_i) = \sum_k(\partial z'_i/\partial z_k)D(z_k)$, so
$$\frac{\partial D(z'_i)}{\partial z'_j} = \sum_{k, l}\frac{\partial^2z'_i}{\partial z_l\,\partial z_k}\,\frac{\partial z_l}{\partial z'_j}\,D(z_k) + \sum_{k, l}\frac{\partial z'_i}{\partial z_k}\,\frac{\partial D(z_k)}{\partial z_l}\,\frac{\partial z_l}{\partial z'_j}.$$
The first sum vanishes on $\Sigma$, and the second is the entry $(i, j)$ of $\Phi J\Phi^{-1}$. So $J'|_\Sigma$ and $J|_\Sigma$ are conjugate over $\mathcal{O}_\Sigma$ and have the same trace. At a closed point of $\Sigma$, $J$ is the matrix of the linear part there, so this is the trace of Proposition 5.7.17.

3. The diagonal entries are $\partial D(z_i)/\partial z_i = a_{ii} + \sum_{k \ge i}z_k\,\partial_{z_i}a_{ik}$. Restrict to $\Sigma$ and use part 1. For $i \ge 2$, every $z_k$ with $k \ge i$ has order at least $K + 1$, and $a_{ii}|_\Sigma = \psi_i(s) + O(s^{K+1})$, because $a_{ii} - \psi_i(z_1) \in I_2$ and every element of $I_2$ has order at least $o_2 \ge K + 1$ on $\Sigma$. So the entry is $c_is^K + O(s^{K+1})$. For $i = 1$: $a_{11}|_\Sigma = c_1s^K + O(s^{K+1})$, and $\partial_{z_1}a_{11} = \psi'_1(z_1) + (\text{an element of } I_2)$, so $z_1\,\partial_{z_1}a_{11}|_\Sigma = s\psi'_1(s) + O(s^{K+1}) = Kc_1s^K + O(s^{K+1})$. The terms $z_k\,\partial_{z_1}a_{1k}$ with $k \ge 2$ are $O(s^{K+1})$. The sum is the formula. If $K = \infty$, all $\psi_i$ vanish and $\Sigma = \Gamma$, so every diagonal entry vanishes on $\Sigma$. $\square$

**Lemma 5.9.3 (the patterns have trace zero).** In each of the three patterns of Theorem 5.3.16, part 2, $(K + 1)c_1 + c_2 + c_3 + c_4 = 0$ in $k$.

Node: SG000000BR · Lean: none

Status: proved here.

*Proof.* All three patterns have $c_4 = 0$. In case 1, $K \equiv -1$ and $c_2 = c_3 = 0$, so the sum is $(K + 1)c_1 = 0$. In case 2, $K + 1 \equiv \frac12$, $c_2 = -c_1/2$ and $c_3 = 0$, so the sum is $\frac{c_1}{2} - \frac{c_1}{2} = 0$. In case 3, $c_3 = -(1 + K)c_1 - c_2$, so the sum is $0$. $\square$

This is no coincidence. In the proof of Theorem 5.3.16 the tie branch has the matrix $\operatorname{diag}(t)C_K$ with $t_{j+1} = -c_j$, and its trace is $e_1 = -(1 + K)t_2 - t_3 - t_4 = (K + 1)c_1 + c_2 + c_3$. So the leading coefficient in Lemma 5.9.2, part 3, is $e_1 + c_4$, and the patterns need $c_4 = 0$ and $e_1 = 0$, the latter because the tie branch is nilpotent.

**Corollary 5.9.4 (the trace test).** Let $D$ and $\Sigma$ be as in Lemma 5.9.2, and let $\operatorname{ord}_\Sigma\operatorname{tr} \in \{1, 2, \dots, \infty\}$ be the order of $\operatorname{tr}J|_\Sigma$. Then every flag at $P$ has $K \le \operatorname{ord}_\Sigma\operatorname{tr}$. If a flag has $K = \operatorname{ord}_\Sigma\operatorname{tr} < \infty$, then its data $(K, c)$ are none of the three patterns. If also $D$ is saturated and $p$-closed with $p \ge 5$, then Theorem 5.3.16 ends $P$ after the chain sequence and $K$ point blowups, along every $\nu$ centred at $P$ with residue field $k$.

Node: SG000000BR · Lean: none

Status: proved here.

*Proof.* Lemma 5.9.2, part 3, gives $K \le \operatorname{ord}_\Sigma\operatorname{tr}$, and $K = \operatorname{ord}_\Sigma\operatorname{tr} < \infty$ means $(K + 1)c_1 + c_2 + c_3 + c_4 \ne 0$, so Lemma 5.9.3 excludes the patterns. For the last claim, normalize the flag by Lemma 5.9.1, which keeps $K$, $c$ and the chain centres. Theorem 5.3.16, part 2, needs a saturated $p$-closed field, and at the $K$-th point blowup the tie point is bad only in a pattern. $\square$

**Corollary 5.9.5 (every flag has $K = 1$).** At the (S1) point of each of the $200$ members, every flag, algebraic or formal, has $K = 1$ and $2c_1 + c_2 + c_3 + c_4 \ne 0$. In particular no flag has $K = \infty$, and no flag has a finite $K \ge 2$.

Node: SG000000BR · Lean: none

Status: proved here, with the computed fact $\delta_1(\varepsilon + 2b_2 + b_3) \ne 0$ of the Setting.

*Proof.* By fact 4 of the Setting the trace along $\Sigma$ is $-(\varepsilon + 2b_2 + b_3)\delta_1s/(1 + \varepsilon s)$ with $s = x|_\Sigma$. Its order is exactly $1$, and a change of the parameter of $\Sigma$ does not change the order. A unit factor does not change it either, by the remark after Lemma 5.9.2. So $\operatorname{ord}_\Sigma\operatorname{tr} = 1$, and $1 \le K \le 1$, where $K \ge 1$ because $a_{ii}(0) = 0$. $\square$

So the data of Remark 5.7.19 are explained: if $P_1$ has a flag, then it has $K = 1$. It remains to find a flag.

### A worked example

**Example 5.9.6 (the class $(2, 1, 4, 0, 2)$).** Take the representative $(d \mid b \mid \gamma_1, \gamma_2, \gamma_3) = (1, 4, 3, 0 \mid 0, 2, 2, 0 \mid 2, 0, 2)$ at $p = 5$. Then $e_2 = 2$, $e_3 = 1$, $\delta_1 = 1 - 0 - 2 = 4$, $\varepsilon = 2$, $b_2 = b_3 = 2$, $\gamma_2 = 0$ and $\gamma_3 = 2$. With $V = V_3$ the Setting gives, over $\mathbb{F}_5$,
$$Y(x) = w - x + 2xw, \qquad Y(w) = 2w^2 + V, \qquad Y(V) = V - w + 2wV + x + (1 + 2x)Q, \qquad Y(Q) = 0.$$
For example $Y(V) = (1 + 2w)(V + 2) + (1 + 2x)(Q - 2) = V + 2wV + 4w - 4x + (1 + 2x)Q$, and $4 = -1$, $-4 = 1$. Put $f = x - w + V$ and $g = V$. Then
$$Y(f) = (w - x + 2xw) - (2w^2 + V) + \big(V - w + 2wV + x + (1 + 2x)Q\big) = 2wf + (1 + 2x)Q,$$
$$Y(g) = 2wg + f + (1 + 2x)Q.$$
Take $u = (u_1, u_2, u_3, u_4) = (x, V, x - w + V, Q)$. The linear change is invertible, so $u$ is a regular system of parameters at $P_1$, and $w = u_1 + u_2 - u_3$. In these parameters
$$Y(u_1) = 2wu_1 + u_2 - u_3, \quad Y(u_2) = 2wu_2 + u_3 + (1 + 2u_1)u_4, \quad Y(u_3) = 2wu_3 + (1 + 2u_1)u_4, \quad Y(u_4) = 0.$$
This satisfies the hypotheses of Lemma 5.9.1 with $a_{11} = a_{22} = a_{33} = 2w$, $a_{44} = 0$, $a_{12} = a_{23} = 1$, $a_{13} = -1$ and $a_{24} = a_{34} = 1 + 2u_1$. On $\Gamma = V(u_2, u_3, u_4)$ we have $w = u_1$, so $\psi = (2u_1, 2u_1, 2u_1, 0)$, $K = 1$ and $c = (2, 2, 2, 0)$. Lemma 5.9.1 normalizes $a_{13}$ to $0$ and keeps $K$ and $c$.

Check with the trace lemma: $2c_1 + c_2 + c_3 + c_4 = 8 = 3$, and fact 4 of the Setting gives the trace $-(2 + 4 + 2)\cdot 4\,s/(1 + 2s) = 3s/(1 + 2s)$ with $s = x = u_1$ on $\Sigma$. The script `traceB.py` (note 48) finds the series $3s + 4s^2 + 2s^3 + s^4 + \cdots$, which is $3s/(1 + 2s)$ modulo $s^5$.

The resolution at $P_1$ is as follows. The field $Y$ is saturated and $p$-closed (Setting).

1. Blow up $V(u_3, u_4) = V(x - w + V_3, Q)$. This is a smooth surface, and it is invariant because $Y(u_3), Y(u_4) \in (u_3, u_4)$.
2. On the branch that continues, blow up $V(u_2, u_3)$ and then $V(u_1, u_2)$, where $u_1, u_2, u_3$ are the original functions, in the chart that continues. These are the chain centres of Theorem 5.3.7. Every branch with a tie or a reversed inequality is smooth (Theorem 5.3.7, part 2), and on the remaining branch the field is the chain logarithmic field of Theorem 5.3.7, part 4, and Lemma 5.3.15.
3. Blow up the closed point. Since $K = 1$, Theorem 5.3.16, part 3, ends every branch.

With the $8$ blowups before $P_1$ ($3$ chain centres, $4$ point blowups and $\Gamma_a$), this is at most $12$ blowups of regular invariant centres along every $\nu$. The first centre at $P_1$ is $V(x + v_2 + v_3 - 1, v_4 + 2)$ in the coordinates of $W$. It is linear in $(x, v_2, v_3, v_4)$, but not in the chart coordinates $(x, a, B, C)$, since $v_3 = v_2B$ and $v_4 = v_2BC$. This is why the linear resolver of `e9d.py` did not find it.

Status: proved here. The trace series is computed.

### Linear flags

In the example, $\gamma_2 = 0$ and $\varepsilon = b_2 = b_3$. Under these two conditions the field $Y_0$ is a linear field plus a multiple of the Euler field, for every $p$.

**Lemma 5.9.7 (the linear part plus an Euler term).** In the Setting, for any $p$ and any $k$, assume $\gamma_2 = 0$ and $\varepsilon = b_2 = b_3 =: \lambda$. For a linear form $\ell = \eta x + \beta w + \alpha V_3$,
$$Y(\ell) = L^*(\ell) + \lambda w\,\ell + \alpha(1 + \gamma_3x)Q,$$
where $L^*$ is the linear map on linear forms in $(x, w, V_3)$ given by
$$L^*(x) = \delta_1x + w, \qquad L^*(w) = (e_2 - \lambda)w + V_3, \qquad L^*(V_3) = e_3V_3 + \lambda e_2w - \gamma_3e_2e_3x.$$

Node: SG000000BR · Lean: none

Status: proved here. Computed checks: `genlin.py` (note 48) checks the shape of the identity over $\mathbb{Z}$ for $500$ random parameter sets, with $L^*$ taken as the computed linear part, so it does not check the three printed formulas; the referee's script `check48.py` (note 48a) checks the printed formulas exactly on all $120$ members of Theorem 5.9.8.

*Proof.* Expand the formulas of the Setting. $Y(x) = (\delta_1x + w) + \lambda wx$. $Y(w) = (e_2 + \lambda w)(w - 1) + V_3 + e_2 = \big((e_2 - \lambda)w + V_3\big) + \lambda w\cdot w$. And
$$Y(V_3) = (e_3 + \lambda w)(V_3 + e_2) + (1 + \gamma_3x)(Q - e_2e_3) = \big(e_3V_3 + \lambda e_2w - \gamma_3e_2e_3x\big) + \lambda wV_3 + (1 + \gamma_3x)Q,$$
where the constants $e_2e_3$ cancel. Take the linear combination. $\square$

So, on $Q = 0$, $Y_0 = L + \lambda wE$, where $L$ is the linear field with the dual action $L^*$ and $E = x\partial_x + w\partial_w + V_3\partial_{V_3}$ is the Euler field. Every $L^*$-stable space of linear forms therefore defines an invariant linear subvariety of $Y_0$.

**Theorem 5.9.8 (linear flags).** Let $p \ge 5$, and let $D$ and $P_1$ be as in the Setting, with $\gamma_2 = 0$ and $\varepsilon = b_2 = b_3 =: \lambda$. Then $P_1$ is flag adapted of type $(4)$ for a flag $(u_1, g, f, Q)$ of linear forms in $(x, w, V_3, Q)$. Its invariant is $K = 1$ if $\lambda\delta_1 \ne 0$, and $K = \infty$ if $\lambda\delta_1 = 0$. In both cases $P_1$ ends after at most $4$ more blowups of regular invariant centres, along every $\nu$ centred at $P_1$ with residue field $k$. The block before $P_1$ has $3 + (p - 1) + 1 = p + 3$ blowups, so $D$ ends after at most $p + 7$ blowups, and at most $12$ for $p = 5$.

Node: SG000000BR · Lean: none

Status: proved here, for every $p \ge 5$, with Theorem 5.3.16, parts 1 and 3.

*Proof.* By fact 1 of the Setting the linear part at $P_1$ is one nilpotent Jordan block of size $4$ on the span of $\bar x, \bar w, \bar V_3, \bar Q$, and $\bar Q$ spans its kernel, because $Y(Q) = 0$. On the quotient by $k\bar Q$, identified with the span of $\bar x, \bar w, \bar V_3$, the induced map is $L^*$ by Lemma 5.9.7, and it is one nilpotent block of size $3$. Choose a linear form $u_1$ in $(x, w, V_3)$ with $L^{*2}(u_1) \ne 0$, and put $g = L^*(u_1)$ and $f = L^*(g)$. Then $L^*(f) = 0$, and $u_1, g, f$ is a basis of the linear forms in $(x, w, V_3)$. By Lemma 5.9.7,
$$Y(u_1) = \lambda wu_1 + g + \alpha_1(1 + \gamma_3x)Q, \quad Y(g) = \lambda wg + f + \alpha_2(1 + \gamma_3x)Q, \quad Y(f) = \lambda wf + \alpha_3(1 + \gamma_3x)Q, \quad Y(Q) = 0,$$
where $\alpha_1, \alpha_2, \alpha_3$ are the coefficients of $V_3$ in $u_1, g, f$. The linear part maps $\bar f$ to $\alpha_3\bar Q$. If $\alpha_3 = 0$, the kernel would contain $\bar f$ and $\bar Q$, which is false for one block. So $\alpha_3 \ne 0$. Since $x$ and $w$ are linear forms in $(u_1, g, f)$, the field satisfies the hypotheses of Lemma 5.9.1 for $(u_1, g, f, Q)$, with $a_{11} = a_{22} = a_{33} = \lambda w$, $a_{44} = 0$, $a_{12} = a_{23} = 1$ and $a_{34} = \alpha_3(1 + \gamma_3x)$. Write $w = \omega u_1 + \omega_2g + \omega_3f$. Then $\psi_1 = \psi_2 = \psi_3 = \lambda\omega u_1$ and $\psi_4 = 0$. If $\lambda\omega \ne 0$, then $K = 1$ and $c = (\lambda\omega, \lambda\omega, \lambda\omega, 0)$. Otherwise $K = \infty$.

Which case occurs. If $K = 1$, Lemma 5.9.2, part 3, gives the trace $4\lambda\omega\,u_1|_\Sigma + O(s^2)$, and $u_1|_\Sigma = \mu s + O(s^2)$ with $\mu \ne 0$ by part 1 of that lemma. If $K = \infty$, the trace is $0$. By fact 4 of the Setting the trace is $-4\lambda\delta_1s/(1 + \lambda s)$. So $K = 1$ gives $4\lambda\omega\mu = -4\lambda\delta_1$ with $\lambda\omega \ne 0$, and $K = \infty$ gives $\lambda\delta_1 = 0$. Since $p \ne 2$, $K = 1$ exactly when $\lambda\delta_1 \ne 0$.

Ending. Normalize the flag by Lemma 5.9.1. The field is saturated and $p$-closed (Setting), so Theorem 5.3.16 applies. For $K = \infty$, Theorem 5.3.16, part 1, gives the chain sequence ($3$ centres) and one blowup of $V(u_2, u_3, u_4)$. For $K = 1$, Theorem 5.3.16, part 3, gives the chain sequence and one point blowup. Before $P_1$ there are the $3$ chain centres of the original chain, $K = p - 1$ point blowups and the blowup of $\Gamma_a$. $\square$

At $p = 5$ the theorem covers $6$ of the $10$ classes. Scaling multiplies $\varepsilon$, $b_2$ and $b_3$ by the same $\sigma$ and keeps $\gamma_2 = 0$, so every member of these classes satisfies the hypotheses.

| class $(e_2, e_3, \delta_1, \gamma_2, \gamma_3)$ | $\lambda = \varepsilon = b_2 = b_3$ |
|---|---|
| $(1, 2, 4, 0, 2)$ | $2$ |
| $(1, 4, 3, 0, 3)$ | $3$ |
| $(2, 1, 4, 0, 2)$ | $2$ |
| $(3, 4, 2, 0, 4)$ | $4$ |
| $(4, 1, 3, 0, 3)$ | $3$ |
| $(4, 3, 2, 0, 4)$ | $4$ |

That is $6 \times 5 \times 4 = 120$ members, all with $\lambda\delta_1 \ne 0$, so $K = 1$. Example 5.9.6 is the class $(2, 1, 4, 0, 2)$ with $u_1 = x$. There $L^*(x) = 4x + w$, and the choice $g = V$ of the example differs from $L^*(x)$ by $f$; both choices are valid. Proposition 5.7.18 ($\gamma_2 = 1$, $\varepsilon = b_2 = b_3 = 0$) is not covered by Lemma 5.9.7: its trace is $0$, and its flag is not linear in $(x, w, V_3)$.

### Non linear flags

For the other $4$ classes, $Y_0$ is not of the form of Lemma 5.9.7, and the surface $f$ is not linear.

**Theorem 5.9.9 (non linear flags).** For each of the $80$ members of the classes $(3, 3, 3, 0, 3)$, $(3, 4, 4, 0, 2)$, $(1, 1, 4, 2, 0)$ and $(2, 3, 2, 4, 0)$ at $p = 5$, the point $P_1$ is flag adapted of type $(4)$ for an algebraic flag $(u_1, g, f, Q)$, with $u_1 \in \{x, w, V_3\}$, a polynomial $f(x, w, V_3)$ of degree at most $3$ and a polynomial $g(x, w, V_3)$ of degree at most $2$. In each case $K = 1$ and $c_4 = 0$.

Node: SG000000BR · Lean: none

Status: proved here, with the flags computed and checked by exact identities over $\mathbb{F}_5$ for each member. Scripts: `flagB.py` and `verifyE.py` (note 48), and the referee's independent script `check48.py` (note 48a), each on all $200$ members.

*Proof.* The script `flagB.py` (mode `check`, $21$ s) does the following for each of the $200$ members.

1. It builds $Y$ in $(x, w, V_3, Q)$ and checks that $P_1$ is a zero, that the linear part has rank $3$ and fourth power $0$, and that $Y(Q) = 0$.
2. It solves, by exact linear algebra over $\mathbb{F}_5$, for a surface $f(x, w, V_3)$ of degree at most $3$ with $Y_0(f) = Af$, where $A$ has degree at most $1$ and $A(0) = 0$, and then for a curve $g$ of degree at most $2$ with $Y_0(g) = A'g + Bf$. The linear parts must make $(u_1, g, f, Q)$ an invertible change of parameters for some $u_1 \in \{x, w, V_3\}$.
3. It writes $E = U\cdot Y$ exactly in the parameters $u = (u_1, g, f, Q)$, where the unit $U$ clears the denominators of the inverse change of parameters.
4. It checks $E(u_4) = 0$, $E(u_3) \in (u_3, u_4)$, $E(u_2) \in (u_2, u_3, u_4)$, $E(0) = 0$ and $a_{i,i+1}(0) \ne 0$, and it computes the $\psi_i$, $K$ and $c$.

Its output is `{(1, (1, 1, 1, 99)): 200}`: for all $200$ members $K = 1$ and the orders of $\psi_1, \dots, \psi_4$ are $1, 1, 1, \infty$ (printed as $99$). The script `verifyE.py` ($28$ s) checks independently, for all $200$ members, the polynomial identities $E_i(u(x, w, V_3, Q)) = U(u)\cdot Y(u_i)$, that $U(P_1) \ne 0$, and that the Jacobian of $u$ at $P_1$ is invertible; its output is "members checked: 200 failures: 0". The referee's script `check48.py` searches and checks the flags of all $200$ members again, with independent code. These identities say that $u$ is a regular system of parameters at $P_1$, that $E$ is a unit multiple of $Y$, and that $E$ satisfies the hypotheses of Lemma 5.9.1 with $K = 1$ and $c_4 = 0$. By (5.9.a), $Y(f) = Af + f_{V_3}(1 + \gamma_3x)Q$ and $Y(g) = A'g + Bf + g_{V_3}(1 + \gamma_3x)Q$, so $V(Q) \supset V(f, Q) \supset V(g, f, Q)$ is an invariant flag of smooth algebraic germs. $\square$

The table lists one representative per class, for all $10$ classes, with $V = V_3$ and coefficients in $\mathbb{F}_5$. The columns are the class, $(\varepsilon, b_2, b_3)$, $u_1$, $g$, $f$, the cofactors $(A, A', B)$, the vector $c$ of $E$, the values $a_{i,i+1}(0)$ for $E$, and $U(0)$. The flags of the $50$ representatives are printed by `flagB.py` (mode `reps`), and the table is printed by `traceB.py`.

| class | $(\varepsilon, b_2, b_3)$ | $u_1$ | $g$ | $f$ | $(A, A', B)$ | $c$ | $a_{i,i+1}(0)$ | $U(0)$ |
|---|---|---|---|---|---|---|---|---|
| $(1,1,4,2,0)$ | $(2,1,2)$ | $V$ | $4V + 3w + 3V^2 + 3wV$ | $2V + 3w + x + 4V^2 + 2wV + 2w^2 + 2xV + 2w^2V + xV^2$ | $(4w, 4w, 1)$ | $(4,4,4,0)$ | $(2,3,1)$ | $3$ |
| $(1,2,4,0,2)$ | $(2,2,2)$ | $w$ | $V + 4w$ | $V + 3w + x$ | $(2w, 2w, 1)$ | $(2,2,2,0)$ | $(1,1,1)$ | $1$ |
| $(1,4,3,0,3)$ | $(3,3,3)$ | $w$ | $2V + w$ | $4V + 4w + x$ | $(3w, 3w, 1)$ | $(2,2,2,0)$ | $(2,4,1)$ | $4$ |
| $(2,1,4,0,2)$ | $(2,2,2)$ | $x$ | $V$ | $V + 4w + x$ | $(2w, 2w, 1)$ | $(2,2,2,0)$ | $(1,1,1)$ | $1$ |
| $(2,3,2,4,0)$ | $(4,2,4)$ | $V$ | $3V + 3w + 3V^2 + 4wV$ | $2V + 4w + 4x + 2V^2 + 3wV + 4w^2 + 4xV + 2w^2V + xV^2$ | $(3w, 3w, 1)$ | $(4,4,4,0)$ | $(2,2,4)$ | $2$ |
| $(3,3,3,0,3)$ | $(3,4,1)$ | $w$ | $2V + 3w$ | $4V + 3w + x + 4w^2$ | $(3w, w, 1)$ | $(1,4,2,0)$ | $(2,4,1)$ | $4$ |
| $(3,4,2,0,4)$ | $(4,4,4)$ | $w$ | $3V + 2w$ | $4V + 4w + x$ | $(4w, 4w, 1)$ | $(1,1,1,0)$ | $(3,4,1)$ | $4$ |
| $(3,4,4,0,2)$ | $(2,1,4)$ | $x$ | $w + 4x$ | $V + w + x + 4w^2$ | $(2w, 2w, 1)$ | $(2,2,2,0)$ | $(1,1,1)$ | $1$ |
| $(4,1,3,0,3)$ | $(3,3,3)$ | $w$ | $2V + 2w$ | $4V + w + x$ | $(3w, 3w, 1)$ | $(2,2,2,0)$ | $(2,4,1)$ | $4$ |
| $(4,3,2,0,4)$ | $(4,4,4)$ | $x$ | $3V$ | $4V + 3w + x$ | $(4w, 4w, 1)$ | $(1,1,1,0)$ | $(2,3,2)$ | $3$ |

In every class $c_4 = 0$ and $2c_1 + c_2 + c_3 + c_4 \ne 0$, as Corollary 5.9.5 requires. For the classes $(3, 3, 3, 0, 3)$ and $(3, 4, 4, 0, 2)$ we have $\gamma_2 = 0$ but $\varepsilon, b_2, b_3$ are not all equal, and $f$ needs the term $4w^2$; the curve $g$ is still linear. For $(1, 1, 4, 2, 0)$ and $(2, 3, 2, 4, 0)$ we have $\gamma_2 \ne 0$, $f$ is a cubic and $g$ a quadric, and after clearing denominators $E$ has degree $10$. The curve $\Gamma = V(g, f, Q)$ is not the singular curve $\Sigma$: on $\Gamma$, $E(u_1) = a_{11}u_1$ restricts to $c_1u_1^2 + O(u_1^3) \ne 0$.

### All class B points end

**Theorem 5.9.10 (the 200 members end).** Let $k$ be algebraically closed of characteristic $5$, let $D$ be one of the $200$ class B members with $e_3 \ne 0$, and let $\nu$ be a valuation centred at the origin with residue field $k$, of any rank. Then $D$ ends along $\nu$ after at most $12$ blowups of regular invariant centres:

1. $3$ chain centres, $4$ point blowups and the blowup of $\Gamma_a$, after which every point except $P_1$ is smooth or good;
2. at $P_1$, the $3$ chain centres of the flag $(u_1, g, f, Q)$, first $V(f, Q)$, then $V(g, f)$, then $V(u_1, g)$, with $g$, $f$ and $u_1$ the original functions in the chart that continues, and one point blowup.

Every centre is a regular algebraic subvariety of its chart. For the $80$ members of Theorem 5.9.9 the first centre $V(f, Q)$ at $P_1$ is not linear in $(x, v_2, v_3, v_4)$.

Node: SG000000BR · Lean: none

Status: proved here, with the list of members (Example 5.7.14) and the flags of Theorem 5.9.9 computed.

*Proof.* Step 1 is the argument of Corollary 5.7.13: Theorem 5.3.7, Theorem 5.3.16, part 2, and Corollary 5.5.4 end every branch of the chain sequence and the $4$ point blowups except the tie point, and Proposition 5.8.7, part 1, describes the points after the blowup of $\Gamma_a$. By Theorem 5.7.3, part 4, the singular points over the tie point are given by formulas in the parameters, so they have coordinates in $\mathbb{F}_5$, and the run of `e9b.py` in Example 5.7.14 sees them all: these members have exactly one bad point after the blowup of $\Gamma_a$, the (S1) point. An (S2) point needs $\delta_2 = e_2 = 0$ (Theorem 5.7.3 and Proposition 5.7.7), and these members have $e_2 \ne 0$. At $P_1$, $H' = (\text{unit})\cdot Y = (\text{unit})\cdot E$, and $E$ is flag adapted of type $(4)$ with $K = 1$ by Theorem 5.9.8 for $120$ members and by Theorem 5.9.9 for $80$ members, after the normalization of Lemma 5.9.1. The field is saturated and $p$-closed (Setting). By Theorem 5.3.7 the chain sequence ends every branch with a tie or a reversed inequality, and on the remaining branch it gives the chain logarithmic field. By Theorem 5.3.16, part 3, with $K = 1$ and $p = 5$, one point blowup ends every branch. These results hold for every $\nu$ centred at the point with residue field $k$, of any rank. The chain centres are tail ideals of a regular system of parameters in the charts, so they are regular and invariant. The flags are polynomial and the denominators are units, so the centres are defined in the local rings of the charts, not only in their completions. All identities used are over $\mathbb{F}_5$, so they hold over $k$. $\square$

**Corollary 5.9.11 (both families end).** Let $k$ be algebraically closed of characteristic $5$. Every $p$-closed member of the families of Examples 5.7.9 and 5.7.14 ends along every valuation centred at the origin with residue field $k$, after at most $12$ blowups of regular invariant centres. For the $13148$ members of Example 5.7.14 with $\gamma \ne 0$:

- $12116$ members end after the blowup of $\Gamma_a$, after at most $8$ blowups;
- $508$ members have a nilpotent (S2) point and end after at most $11$ (Proposition 5.7.15);
- $304$ members have an (S1) point of class A and end after at most $12$ (Proposition 5.7.16);
- $20$ members have an (S1) point of the class $(4, 0, 1, 1, 1)$ and end after at most $12$ (Proposition 5.7.18);
- $200$ members have an (S1) point of class B with $e_3 \ne 0$ and end after at most $12$ (Theorem 5.9.10).

The $817$ members of Example 5.7.9 end by Corollary 5.7.13.

Node: SG000000BR · Lean: none

Status: proved here, with the lists of Examples 5.7.9 and 5.7.14 computed.

*Proof.* The five numbers add up to $13148$, and the classes come from Example 5.7.14 and the sorting of `s1check.py` described before Proposition 5.7.16. Each line is the result named. $\square$

**Remark 5.9.12 (supporting computations).**

1. Algebraic and formal flags. Flag adaptedness and Theorem 5.3.16 also work with formal parameters, and Lemma 5.9.2 is stated for them. Artin approximation does not apply directly to the condition "$D(I) \subseteq I$", so a formal invariant flag would not obviously give algebraic centres. The flags of Theorems 5.9.8 and 5.9.9 are polynomial, so this question does not arise.
2. The script `resB.py` (note 48) passes the field $E$ of one member per class to two resolvers with all residues in $\mathbb{F}_5$ and depth at most $5$: `res2.resolve2` of note 47, and a variant that uses the chain centres and then a forced point blowup. For all $10$ classes both find $3$ chain centres and one logarithmic or point centre, $527$ end leaves, every branch ending by depth $4$, and no division exponent $-1$, in $2$ to $26$ s per class.
3. The script `run1.py` (note 48) looks for the invariant surface formally, weight by weight in chain coordinates with the weights $1, 2, 3, 4$. In all $10$ classes the linear systems are solvable up to the weight $26$ ($25$ s). This was the first evidence for the flags; the algebraic flags make it unnecessary.
4. The script `traceB.py` (note 48) computes $\Sigma$ as a series in $s = u_1$ modulo $s^8$ from $E$, and the trace of the Jacobian of $E$ along $\Sigma$. In all $10$ classes the trace has order $1$ with the leading coefficient $2c_1 + c_2 + c_3 + c_4$, as Lemma 5.9.2 says.

Status: computed. The proofs are Theorems 5.9.8 to 5.9.10.

### A proposed invariant and why it fails

At the $200$ points every flag has $K = 1$, while the start point has $K = p - 1$. So the pair (Jordan type, $-K$) goes up along these blocks, from $((4), -4)$ to $((4), -1)$, and $-K$ cannot be the second entry of a dropping invariant. But $K = 1$ is never in a pattern, while the given flag at the start point is in case 1. This suggests recording only whether a good flag exists.

**Definition 5.9.13 (good flags and the pair $\operatorname{inv}$).** Let $P$ be a nilpotent singular point of a saturated $p$-closed field with $p \ge 5$, of Jordan type $J(P)$. In this definition a flag is algebraic: its parameters lie in the local ring. A flag of type $(4)$ at $P$ is *good* if $K = \infty$, or if $K < \infty$ and $(K, c)$ is none of the three patterns of Theorem 5.3.16, part 2. For $J(P) = (4)$ put $\Delta(P) = 0$ if $P$ has a good flag, and $\Delta(P) = 1$ otherwise, including when $P$ is not flag adapted. Put $\operatorname{inv}(P) = ((4), \Delta(P))$ if $J(P) = (4)$, and $\operatorname{inv}(P) = J(P)$ otherwise, with the order
$$((4), 1) > ((4), 0) > (3, 1) > (2, 2) > (2, 1, 1) > \text{good or smooth}.$$

A flag with $c_4 \ne 0$, or with $K = 1$, or with $K = \operatorname{ord}_\Sigma\operatorname{tr}$ for a smooth curve $\Sigma$ in the singular locus (Corollary 5.9.4), is good.

**Proposition 5.9.14 (what is known about $\operatorname{inv}$).**

1. Points with $\operatorname{inv} = ((4), 0)$ are terminal: a point with a good flag ends after the chain sequence and at most $K$ point blowups if $K < \infty$, and after the chain sequence and one more blowup if $K = \infty$.
2. If $P$ is flag adapted and $\operatorname{inv}(P) = ((4), 1)$, then after the block of Proposition 5.8.7 every end point is smooth, good, of type $(3, 1)$, or an (S1) point of type $(4)$.
3. In the families of Examples 5.7.9 and 5.7.14 every (S1) point has $\Delta = 0$: it has a flag with $K = \infty$ (Propositions 5.7.11, 5.7.16 and 5.7.18) or $K = 1$ (Theorems 5.9.8 and 5.9.9). So at every start point of these families, either $\Delta = 0$ and the point is terminal by part 1, or $\operatorname{inv} = ((4), 1)$ and every end point of the block has $\operatorname{inv} \le ((4), 0)$, a strict drop.
4. If $P$ is flag adapted of type $(4)$ and the singular locus contains a smooth curve $\Sigma$ through $P$ with $\operatorname{ord}_\Sigma\operatorname{tr} = 1$, then $\Delta(P) = 0$. The number $\operatorname{ord}_\Sigma\operatorname{tr}$ does not depend on the flag.
5. Every type $(3, 1)$ point met in the families of Sections 5.7 and 5.8 ends after $3$ more blowups (Propositions 5.7.12, 5.7.15 and 5.8.5).

Node: SG000000BR · Lean: none

Status: proved here, with the lists of the families computed. The comparison in part 3 is between the start point and the end points of the block, not along the blowups inside it, where the tie point has type $(2, 1, 1)$.

*Proof.* 1. Normalize the flag by Lemma 5.9.1 and apply Theorem 5.3.16, parts 1 and 2. 2. This is Proposition 5.8.7. 3. The (S1) points of the families are those of Examples 5.7.9 and 5.7.14, and the results named give the flags. A flag with $K = \infty$ or $K = 1$ is good. 4. By Corollary 5.9.4 every flag has $K \le 1$, so $K = 1$, which is not a pattern. By Lemma 5.9.2, part 2, the trace along $\Sigma$ does not depend on the parameters. 5. These are the results named. $\square$

**Remark 5.9.15 (does the pair drop in general?).** Research note 48 proposed $\operatorname{inv}$ as an invariant that drops strictly at the end points of every block, as a candidate for the invariant asked for in open case 5 of Section 5.6. Proposition 5.9.14 proves the drop only for the type $(4)$ blocks of the families of Section 5.7. Definition 5.9.13 fixes $\operatorname{inv}$ at every point, but note 48 fixes the blocks only at flag adapted points of type $(4)$. Research note 51 tests the natural extension to other points, with two choices of blocks. Its referee report, note 51a, finds that neither test is a proved failure.

1. At the point $D_7$ of Example 5.9.18, take the single point blowup at the point $P_1$ of Remark 5.9.20 as a block. Then $\operatorname{inv}$ goes up, from $(3, 1)$ at $P_1$ to $((4), 0)$ at the points of the line $C$. But note 48 does not fix this block. The point blowup is not the only regular invariant centre at $P_1$, since centres need not lie in the singular locus. If the two point blowups at $D_7$ form one block, then $\operatorname{inv}$ drops, from $((4), 1)$ at $D_7$ to $((4), 0)$ on $C$ and $(2, 1, 1)$ at $Q$.
2. For $5$ classes of a linear family of type $(3, 1)$ at $p = 5$, the block "chain sequence and the logarithmic centre chosen by the resolver script" has tie end points of type $(3, 1)$, so $\operatorname{inv}$ does not drop strictly. This block is also a choice of the script.

So whether $\operatorname{inv}$, with suitable blocks at the points that are not flag adapted, drops at the end points of every block is open. A variant of note 51 that also records a good flag at type $(3, 1)$ drops in the computed cases, except at the point $Q$ of Remark 5.9.20 and at $10$ classes of the linear family where a good flag at the tie points is not checked. Section 5.10 removes the first exception: there the block at $Q$ is the weighted blowup, realized by two regular invariant centres, followed by the flag block at the one point that is left, and all its end points are smooth or multiplicative (Theorem 5.10.17). So the variant drops at $Q$, by the definition of this block (Remark 5.10.21). The type goes up inside the block, from $(2, 1, 1)$ to $(3, 1)$. Proposition 5.9.14 uses no result of note 51.

Status: open. Part 1 depends on a block convention that note 48 does not fix, so it is not a proved failure. Part 2 is computed (`t31rest.py` of note 51) for one choice of block.

**Problem 5.9.16 (the open points).** The following questions remain open.

1. Is every nilpotent (S1) point of Theorem 5.7.3, for arbitrary higher terms, flag adapted with $\Delta = 0$? By Proposition 5.9.14, part 4, it would be enough to find any flag when $\operatorname{ord}_\Sigma\operatorname{tr} = 1$. In the computed data the order is $1$ (class B with $e_3 \ne 0$) or $\infty$ (class A and the class $(4, 0, 1, 1, 1)$).
2. A theorem for type $(3, 1)$ points of $p$-closed fields: the analogue of Theorem 5.3.16 with an invariant chain surface, which can be non linear (Remark 5.8.6), and a coordinate logarithmic ideal. Every type $(3, 1)$ point computed in Sections 5.5, 5.7 and 5.8 ends in this way.
3. Points that are not flag adapted, in general: the cusp field (Theorem 5.4.7), Example 5.3.19, Example 5.5.11 and the point $D_7$ of Example 5.9.18 are examples. In particular: is there a bound for the number of blowups after which a point of type $(4)$ becomes flag adapted? For $D_7$ the number is $2$. (The point $Q$ of Remark 5.9.20 ends by Theorem 5.10.17, and Problem 5.10.34 lists what stays open for points with no flag.)
4. An invariant that drops at the end points of every block. By Remark 5.9.15, for the pair $\operatorname{inv}$ of Definition 5.9.13 this is open, and it first needs a choice of blocks at points that are not flag adapted.
5. Closed formulas for the non linear flags of Theorem 5.9.9 for every $p \ge 5$. The shape of $f$ (a term $w^2$ when $\gamma_2 = 0$ and $\varepsilon, b_2, b_3$ are not all equal, a cubic when $\gamma_2 \ne 0$) suggests that they exist.
6. The cases $p = 2, 3$ beyond the tie point problem (Remark 5.8.10).

Status: open.

### A point of type (4) with no flag

Open case 5 of Section 5.6 proposes a first centre at a point that is not flag adapted: a curve or a surface in the singular locus, or in the zero set of the degree $2$ obstruction. Here is a point of type $(4)$ with no flag whose singular locus is the point alone, and where the conjecture of that case fails. It comes from research note 51 and its referee report, note 51a. First we name the obstruction.

Let $P$ be a nilpotent singular point of type $(4)$ of a field $D$ on a regular local ring of dimension $4$. Take $z_1$ with $L^3\bar z_1 \ne 0$, where $L$ is the linear part acting on the cotangent space, and put $z_{i+1} = D(z_i)$ for $i = 1, 2, 3$. These are *companion parameters*, and
$$D = z_2\partial_1 + z_3\partial_2 + z_4\partial_3 + \varphi\,\partial_4, \qquad \varphi \in \mathfrak{m}^2.$$
Let $V = \langle z_1, \dots, z_4\rangle$, let $\bar L$ be the derivation of $\operatorname{Sym}^2V$ with $z_i \mapsto z_{i+1}$ for $i \le 3$ and $z_4 \mapsto 0$, and put
$$\mathrm{Ob}_2 = \operatorname{Sym}^2V \big/ \big(z_4V + \bar L\operatorname{Sym}^2V\big).$$
The *degree $2$ obstruction* of $D$ at $P$ is the class of the quadratic part $\varphi_2$ of $\varphi$ in $\mathrm{Ob}_2$.

**Lemma 5.9.17 (the degree 2 obstruction).** Let $p \ge 3$. The space $\mathrm{Ob}_2$ has dimension $2$, with basis $[z_1^2]$ and $[z_1z_3]$, and $[z_1z_2] = [z_2z_3] = [z_3^2] = 0$, $[z_2^2] = -[z_1z_3]$. So the obstruction of $\varphi_2 = \sum_{i \le j}c_{ij}z_iz_j$ is $c_{11}[z_1^2] + (c_{13} - c_{22})[z_1z_3]$. If $D$ is flag adapted at $P$, for algebraic or formal parameters, then the obstruction is $0$.

Node: SG000000BR · Lean: none

Status: proved here.

*Proof.* Modulo $z_4V$ the space $\operatorname{Sym}^2V$ is spanned by the $6$ monomials in $z_1, z_2, z_3$, and $\bar L\operatorname{Sym}^2V$ is spanned by $\bar L(z_1^2) = 2z_1z_2$, $\bar L(z_1z_2) = z_2^2 + z_1z_3$, $\bar L(z_1z_3) \equiv z_2z_3$, $\bar L(z_2z_3) \equiv z_3^2$; the other monomials give nothing new. These $4$ vectors are independent since $p \ne 2$, which gives the basis. Let $(z'_1, \dots, z'_4)$ be a flag. Then $D(z'_4) = a z'_4$ with $a(0) = 0$, so the linear part of $z'_4$ lies in the kernel $\langle \bar z_4\rangle$ of $L$. After scaling, $z'_4 = z_4 + q$ with $q \in \mathfrak{m}^2$. The quadratic part of $D(z'_4)$ is $\varphi_2 + \bar L(q_2)$, where $q_2$ is the quadratic part of $q$, and it lies in $z_4V$ because $a \in \mathfrak{m}$. So $\varphi_2 \in z_4V + \bar L\operatorname{Sym}^2V$. $\square$

**Example 5.9.18 (the point $D_7$).** Let $k$ be algebraically closed of characteristic $p = 7$, and let
$$D_7 = z_2\partial_1 + z_3\partial_2 + z_4\partial_3 + (z_1z_3 + 4z_2^2 + 2z_1^3)\partial_4$$
on $\mathbb{A}^4_k$, at the origin. Then:

1. $D_7$ is $p$-closed: $D_7^7 = 0$.
2. $D_7$ is saturated: the coefficients $z_2, z_3, z_4, \varphi$ have no common factor.
3. The linear part is $J_4$, so the point has type $(4)$.
4. The singular locus is $V(z_2, z_3, z_4, 2z_1^3) = \{0\}$.
5. The degree $2$ obstruction is $(1 - 4)[z_1z_3] = -3[z_1z_3] \ne 0$. So $D_7$ has no flag, algebraic or formal (Lemma 5.9.17).

Node: SG000000BR · Lean: none

Status: proved here, with the identity $D_7^7 = 0$ over $\mathbb{F}_7$ computed (`t4obs.py` of note 51, and `check51.py` of note 51a).

*Proof.* Part 1 is an exact identity over $\mathbb{F}_7$, so it holds over $k$. Parts 2 to 4 are read off the coefficients; $z_2$ and $z_3$ already have no common factor. Part 5: $c_{11} = 0$, $c_{13} = 1$ and $c_{22} = 4$, and $-3 \ne 0$ in $\mathbb{F}_7$. $\square$

So the conjecture of open case 5 of Section 5.6 is false as stated: the singular locus of $D_7$ contains no curve, and $-3[z_1z_3]$ is not a product of kernel parameters. Read on the cotangent space, the kernel of $L$ is $\langle\bar z_4\rangle$ and $[z_4^2] = 0$; read on tangent vectors, the kernel parameter is $z_1$ and $[z_1^2]$ is independent of $[z_1z_3]$. The conjecture was open, so this refutes a conjecture, not a proved result.

**Proposition 5.9.19 (no degree 2 obstruction at p = 5).** Let $k$ be algebraically closed of characteristic $5$, and let $D$ be saturated and $p$-closed at a nilpotent point of type $(4)$. Then the degree $2$ obstruction of $D$ at the point is $0$. At $p = 7$ the $p$-closed fields $J_4 + (c_{13}z_1z_3 + c_{22}z_2^2 + ez_1^3)\partial_4$ are those with $c_{22} = -3c_{13}$ and $e = 2c_{13}^2$, so their obstruction $4c_{13}[z_1z_3]$ is nonzero when $c_{13} \ne 0$.

Node: SG000000BR · Lean: none

Status: proved here, with three computed facts over $\mathbb{F}_p$: the fields of steps 1 and 2 of the proof are not $p$-closed (`t4obs.py` of note 51, and `check51.py`), and the Groebner bases of step 3 (`check51.py` of note 51a).

*Proof.* Use companion parameters. Give $z_i$ the weight $w_i$ with $w_{i+1} = w_i + 1$ and $w_1 \ge 1$, so that $J_4$ is homogeneous of degree $1$, and let $D_0$ be the part of $D$ of degree $1$. Since the weights are positive, the part of lowest weight of $D^p \wedge D$ is $D_0^p \wedge D_0$, so $D_0$ is $p$-closed. 1. With the weights $(4, 5, 6, 7)$, $D_0 = J_4 + c_{11}z_1^2\partial_4$. The change $z_i \mapsto s^iz_i$, $D \mapsto sD$ keeps $J_4$ and multiplies $c_{11}$ by $s^3$, so if $c_{11} \ne 0$ we may take $c_{11} = 1$. That field is not $p$-closed for $p = 5, 7$, so $c_{11} = 0$. 2. With the weights $(3, 4, 5, 6)$, $D_0 = J_4 + c_{12}z_1z_2\partial_4$, and in the same way $c_{12} = 0$. 3. With the weights $(2, 3, 4, 5)$, $D_0 = J_4 + (c_{13}z_1z_3 + c_{22}z_2^2 + ez_1^3)\partial_4$. The $p$-closed condition is a system of polynomial equations over $\mathbb{F}_p$ in $(c_{13}, c_{22}, e)$. Its reduced lexicographic Groebner basis is $\{e, c_{22}, c_{13}\}$ at $p = 5$ and $\{e - 2c_{13}^2, c_{22} + 3c_{13}\}$ at $p = 7$. A Groebner basis over $\mathbb{F}_p$ is one over $k$, so at $p = 5$ the only solution over $k$ is $0$. By Lemma 5.9.17 the obstruction is $c_{11}[z_1^2] + (c_{13} - c_{22})[z_1z_3] = 0$. At $p = 7$, $c_{13} - c_{22} = 4c_{13}$. $\square$

Lemma 5.9.17 gives only a necessary condition, so a zero degree $2$ obstruction does not give a flag. For types other than $(4)$ the test on the tail is one sided: the head of the flag can fail to exist when the tail exists. The point $Q$ of Remark 5.9.20 is an example. The field $D_7$ is the member $(c_{13}, c_{22}, e) = (1, 4, 2)$ of the curve at $p = 7$.

**Remark 5.9.20 (the blowups of $D_7$).** Research note 51 and note 51a compute the following. The computations are over $\mathbb{F}_7$, with a symbolic parameter for the points of a curve, so they hold over $k$.

1. The blowup of the origin gives one singular point $P_1$ over the origin. It has type $(3, 1)$ and no flag: in the chart $z_1 = x$, $z_i = xy_i$, the chain tail $y_4$ has the degree $2$ obstruction $2[x^2]$.
2. The blowup of $P_1$ gives a line $C \cong \mathbb{P}^1$ of singular points over the origin. Every point of $C$ but one has type $(4)$ and an algebraic flag with $K = \infty$, so $\Delta = 0$, and it ends by Proposition 5.9.14, part 1. So $D_7$ is flag adapted after $2$ point blowups at all its points of type $(4)$.
3. The remaining point $Q$ of $C$ has type $(2, 1, 1)$. The tail of its chain exists, but $Q$ has no flag, algebraic or formal: no head parameter exists, already to degree $2$. The blowup of $C$ gives over $Q$ a line of points of type $(2, 1, 1)$, all with a nonzero degree $2$ obstruction except one point where the linear part is $0$. None of $10$ regular invariant coordinate centres through $Q$ gives, after one blowup, only points that end or have type smaller than $(2, 1, 1)$.

Status: computed (`t4blow2.py`, `t4curve.py` and `t4inf.py` of note 51, and `check51.py` of note 51a). The absence of a flag at $Q$ is also proved by hand in note 51a. The point $Q$ ends after at most $5$ blowups, and $D_7$ after at most $7$, along each valuation with residue field $k$ (Theorem 5.10.17, Corollary 5.10.18).

### Exercises

1. Check the identities for $Y(f)$ and $Y(g)$ of Example 5.9.6, and write $Y(u_1)$ in the parameters $u$.
2. In Lemma 5.9.2, part 1, show by an example that $o_2 = K + 1$ can occur.
3. Prove Lemma 5.9.3 for case 3 directly from $t_4 = -(1 + K)t_2 - t_3$.
4. For the class $(1, 2, 4, 0, 2)$, compute $L^*$ and find a linear flag with $u_1 = w$. Compare with the table.
5. Check the row $(3, 4, 4, 0, 2)$ of the table: verify $Y_0(f) = 2wf$ for $f = V + w + x + 4w^2$ with the parameters of that class.
6. Show that the order of $\operatorname{tr}J|_\Sigma$ does not change under multiplication of $D$ by a unit and under a change of the parameter of $\Sigma$.

### What this section does not prove

- It does not prove that every (S1) point of an arbitrary case 1 tie point ends.
- It does not give the flags of Theorem 5.9.9 for $p \ne 5$.
- It does not give an invariant that drops at every block; for the pair $\operatorname{inv}$ this is open (Remark 5.9.15).
- It does not end the point $Q$ of Remark 5.9.20. Section 5.10 ends it (Theorem 5.10.17).
- It gives no Lean proof.

### Status

- Lemmas 5.9.1 to 5.9.3 and Corollaries 5.9.4 and 5.9.5 are proved here. Corollary 5.9.5 uses the computed fact $\delta_1(\varepsilon + 2b_2 + b_3) \ne 0$ for the $50$ representatives.
- Example 5.9.6, Lemma 5.9.7 and Theorem 5.9.8 are proved here, for every $p \ge 5$ in Lemma 5.9.7 and Theorem 5.9.8.
- Theorem 5.9.9 is proved here with computer-checked flags: `flagB.py`, `verifyE.py` and the referee's `check48.py`, all on the $200$ members.
- Theorem 5.9.10, Corollary 5.9.11 and Proposition 5.9.14 are proved here, with the lists computed. Remark 5.9.12 is computed evidence.
- Remark 5.9.15 and Problem 5.9.16 are open.
- Lemma 5.9.17 is proved here. Example 5.9.18 is proved here, with the identity $D_7^7 = 0$ computed. Proposition 5.9.19 is proved here, with three computed facts over $\mathbb{F}_p$ (`t4obs.py`, `check51.py`). Remark 5.9.20 is computed. The point $Q$ ends by Theorem 5.10.17 of Section 5.10.

### Notes and references

- [Mat] H. Matsumura, Commutative Ring Theory (1986). Used: regular systems of parameters, regular sequences and completions.
- [Jac] N. Jacobson, Lectures in Abstract Algebra III. Used: Hochschild's formula $(hD)^p = h^pD^p + (hD)^{p-1}(h)\,D$ for derivations in characteristic $p$.
- The results come from research note 48, with the fixes F1 to F11 of its referee report, note 48a. From note 48a we use: the saturation and $p$-closedness hypotheses in Corollary 5.9.4; the normalization of Lemma 5.9.1; the chain centres as the original functions in the chart that continues; the family for every $p \ge 5$ and the bound $p + 7$ in Theorem 5.9.8; the hypothesis that $k$ is algebraically closed; the algebraic flags in Definition 5.9.13; and the independent check `check48.py`. Remark 5.9.15 and Lemma 5.9.17 to Remark 5.9.20 come from research note 51, with the fixes F1 to F12 of its referee report, note 51a. From note 51a we use: the dependence of the failure at $D_7$ on the block convention (F8), the gap at the $10$ mixed classes (F10), Proposition 5.9.19 over $k$ (F11), and the absence of a flag at $Q$ (F12).
- The scripts `wp.py`, `fld.py`, `flag1.py`, `reps.py`, `run1.py`, `flagB.py`, `verifyE.py`, `traceB.py`, `resB.py` and `genlin.py` of note 48 and the list `out_e9b.txt` are kept in the working folder `g52b/flag`, with copies of the libraries of note 47. The referee's script `check48.py` is kept in the folder `ref48`, and its output in `out_check48.txt`; it is run as `nice python3 -I -B check48.py out_e9b.txt`. All are pure Python 3 with exact arithmetic over $\mathbb{F}_5$, or over $\mathbb{Z}$ for `genlin.py`, and are not in a repository at the time of writing.
- The scripts `t4obs.py`, `t4blow2.py`, `t4curve.py`, `t4inf.py`, `obs2.py` and `t31rest.py` of note 51 are kept in the working folder `g52-51`. They are pure Python 3 over $\mathbb{F}_p$. The referee's script `check51.py` is kept in the folder `ref51`, with its output `out_check51.txt`. It has its own polynomial code over $\mathbb{F}_p$, imports no module of note 51, uses `sympy` 1.14.0 for the Groebner bases, and is run as `nice python3 -I -B check51.py`. None of them is in a repository at the time of writing.
