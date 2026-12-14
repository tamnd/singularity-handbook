---
title: The hypotheses are needed
nodes: []
sources: [Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The hypotheses are needed

Theorem 10.2.1 has many hypotheses, and this section shows that some of them cannot be dropped. Three examples are given. In each of them all the data of Definition 10.1.2 are present, all the axioms (V1) to (V5) hold, all but one of the remaining requirements hold, and the conclusion of the theorem fails. In the first, the space is not compact; in the second, P8 fails; in the third, P1 fails. For P2 to P7 we know no such example (Remark 10.5.4).

In all three examples every model sees all log functions on one and the same set, its valid locus, so the axioms are easy to check. In each, the conclusion of the theorem fails for the following reason. Take $\alpha = \beta = 0$ and $x = -1$. Then the set $\{\alpha - \beta \le x\}$ is empty, so the hypothesis of Theorem 10.2.1 holds for every $s_0$. Let $\lambda$ be the log function named in the example. The theorem would give a model $s$ with $\mathrm{Vis}_s(\lambda) = L_\emptyset$, that is, a model valid everywhere, and there is none. In particular Corollary 10.2.2 fails as well.

### Compactness

**Example 10.5.1 (compactness is needed).** Let $L_\emptyset = (0, 1]$ and, for a finite set $S$ of variables, $L_S = (0, 1] \times \prod_{v \in S}[-N_v, 0]$, with the projections as the maps $p_{ST}$. Write $z_0 \in (0, 1]$ for the first coordinate of a point $z$. Let $\lambda$ be the function $z \mapsto -z_0$, and let $\Phi_S$ be the smallest set of functions $L_S \to \mathbb R_{\le 0}$ that contains $0$, $-1$, $\lambda$ and the coordinates $\ell_v$ for $v \in S$ and is closed under the operations of (D2). The models are the positive integers: $M_S = \{1, 2, 3, \dots\}$ for every $S$, restriction is the identity, $\lambda_s = 0$, and
$$\mathrm{Vis}_s(\mu) = \{z \in L_S : z_0 \ge 1/s\} \qquad \text{for every } \mu \in \Phi_S.$$
Finally $\rho(t, W; z)$ holds if and only if $z \in \mathrm{Val}(t) \cap \mathrm{Val}(W)$.

These data satisfy every requirement of Definitions 10.1.2 and 10.1.9 except one: the spaces $L_S$ are Hausdorff but not compact. The axioms (V1) to (V5) hold because every visible set of $s$ is the set $\{z_0 \ge 1/s\}$, which does not depend on the log function and is the preimage of a subset of $L_\emptyset$. For instance (V3) reads $\{z_0 \ge 1/t\} \cap \{z_0 \ge 1/s\} \subseteq \{z_0 \ge 1/t\}$. The matching sets are
$$\mathrm{Mt}(s, t) = \{z_0 \ge 1/\min(s, t)\},$$
and the interior of $\{z_0 \ge 1/s\}$ in $L_S$ is $\{z_0 > 1/s\}$, also for $s = 1$, where it is empty. The function $\lambda$ is injective on $L_\emptyset$, and on $L_S$ the function $\lambda$ together with the coordinates separates points, so all level fibres are points. We check the hypotheses.

- P1. Take $r = \max(s, t)$. Then $\mathrm{Mt}(r, s) = \mathrm{Val}(s)$ and $\mathrm{Mt}(r, t) = \mathrm{Val}(t)$, and $s$ is valid on $C \cap \{\psi \le y\}$ and $t$ on $C \cap \{\psi \ge x\}$ because they see $\psi$ there.
- P2. Take $r = \max(\Xi, s_1, s_2)$. If $\Xi$ sees $\lambda$ on the point $\Gamma_w$, then $w_0 \ge 1/\Xi \ge 1/r$, so $r$ sees every log function at $w$. If $s \in \{s_1, s_2\}$ sees $\psi$ at $w$, then $w_0 \ge 1/s$, and $\mathrm{Mt}(r, s) = \{z_0 \ge 1/s\}$ because $r \ge s$.
- P3 holds with $D = 2$. Every element of $\Phi_\emptyset$ is built from $0$, $-1$ and $-z_0$ by sums, maxima and positive rational multiples, so it is a maximum of finitely many functions $-p z_0 - q$ with $p, q \in \mathbb Q_{\ge 0}$, and its value at $w$ lies in $\mathbb Q + \mathbb Q w_0$. The same holds for differences.
- P4. Take $U = \emptyset$ and $W = \Xi$. The set $Q$ is nonempty and level fibres are points, so the hypothesis gives a point over $w$ in $\mathrm{Vis}^\circ_\Xi(p^*\lambda) = \mathrm{Val}^\circ(\Xi)$, and hence $w_0 > 1/\Xi$. Then every point over $w$ lies in $\mathrm{Val}(\Xi) = \mathrm{Vis}_\Xi(p^*\lambda)$, and $\rho(\Xi|_{[i]}, \Xi; z)$ holds at these points, since $\Xi|_{[i]} = \Xi$ is valid there.
- P5. Take an auxiliary variable $v \notin S$ with bound $N_v = 2$, the reals $l_0 = -7/4$ and $l_1 = -5/4$, and $X = \max(t, W)$. At a point over $z \in \mathrm{Val}(t)$ we have $z_0 \ge 1/t \ge 1/X$, which gives (i) and, since $\mathrm{Mt}(X, t) = \{z_0 \ge 1/t\}$, also (ii). For (iii), $\rho(t, W; z)$ gives $z_0 \ge 1/W$, and $\mathrm{Mt}(X, W) = \{z_0 \ge 1/W\}$.
- P6. Take $Z' = Z + 1$. Then $C \subseteq \{z_0 \ge 1/Z\} \subseteq \{z_0 > 1/(Z + 1)\} = \mathrm{Vis}^\circ_{Z'}(\psi)$, and $\mathrm{Vis}_Z(\psi) = \{z_0 \ge 1/Z\} = \mathrm{Mt}(Z', Z)$. The condition on independent values is not needed.
- P7. Take $t_l = s_l + 1$. Then $K_l \subseteq \{z_0 > 1/s_l\} \subseteq \{z_0 > 1/t_l\}$, which is the first conclusion; the second is trivial, because all visible sets of $s_l$ coincide; and $K_l \cap \{\psi \le a'\} \subseteq \mathrm{Mt}^\circ(s_l, s_0) = \{z_0 > 1/\min(s_l, s_0)\} \subseteq \mathrm{Mt}^\circ(t_l, t_0)$.
- P8. Take an integer $s > 1/w_0$. Then $\mathrm{Fib}(w) = \{w\} \subseteq \{z_0 > 1/s\} = \mathrm{Vis}^\circ_s(\lambda')$ for every $\lambda'$.

But $\mathrm{Vis}_s(\lambda) = [1/s, 1] \ne L_\emptyset$ for every model $s$, so the conclusion of Theorem 10.2.1 fails. Over every compact subset $K$ of $L_\emptyset$ there is a model valid on $K$, since $K \subseteq [\varepsilon, 1]$ for some $\varepsilon > 0$. What breaks is the end of the proof of Proposition 10.4.5: the open sets $\{\beta_v < b_v\}$, one around each point $v$, cover $L_\emptyset$, but no finitely many of them do.

**Example 10.5.2 (P8 is needed).** Take the data of Example 10.5.1 with the compact space $L_\emptyset = [0, 1]$ in place of $(0, 1]$, so $L_S = [0, 1] \times \prod_{v \in S}[-N_v, 0]$, again with $\lambda(z) = -z_0$ and $\mathrm{Vis}_s(\mu) = \{z_0 \ge 1/s\}$. Now the data form a patching system. The interior of $\{z_0 \ge 1/s\}$ is again $\{z_0 > 1/s\}$, the level fibres are points, and the checks of P1 to P7 in Example 10.5.1 apply word for word; in P4, the hypothesis cannot hold for $w = 0$, so there is nothing to check. P8 fails at $w = 0$: $\mathrm{Fib}(0) = \{0\}$, and $0 \notin \{z_0 > 1/s\} \supseteq \mathrm{Val}^\circ(s)$ for every $s$. The conclusion fails, since $\mathrm{Vis}_s(\lambda) = [1/s, 1]$. Here the proof of Proposition 10.4.5 has no model near the level fibre of $0$ to start from.

### Gluing

**Example 10.5.3 (P1 is needed).** Let $L_\emptyset = \{0, 1\}$, a discrete space with two points, and $L_S = \{0, 1\} \times \prod_{v \in S}[-N_v, 0]$, with the projections; write $z_0 \in \{0, 1\}$ for the first coordinate. Let $\lambda$ be the function with $\lambda(z) = -1$ if $z_0 = 0$ and $\lambda(z) = -2$ if $z_0 = 1$, and let $\Phi_S$ be the smallest set of functions that contains $0$, $-1$, $\lambda$ and the coordinates and is closed under the operations of (D2). There are two models, $M_S = \{a, b\}$ for every $S$, restriction is the identity, $\lambda_a = \lambda_b = 0$, and for every $\mu \in \Phi_S$
$$\mathrm{Vis}_a(\mu) = \{z_0 = 0\}, \qquad \mathrm{Vis}_b(\mu) = \{z_0 = 1\}.$$
Finally $\rho(t, W; z)$ holds if and only if $t = W$ and $z \in \mathrm{Val}(t)$.

The axioms (V1) to (V5) hold as in Example 10.5.1. The valid loci $\{z_0 = 0\}$ and $\{z_0 = 1\}$ are open and closed, so every visible and matching set is open, and
$$\mathrm{Mt}(a, a) = \{z_0 = 0\}, \qquad \mathrm{Mt}(b, b) = \{z_0 = 1\}, \qquad \mathrm{Mt}(a, b) = \emptyset.$$
The function $\lambda$ separates the two points of $L_\emptyset$, so the level fibres in $L_\emptyset$ are points. We check the hypotheses other than P1.

- P2. Take $r = \Xi$. If $\Xi$ sees $\lambda$ on $\Gamma_w$, then $\Xi$ is valid over $w$, so $r$ sees $\lambda$ at $w$. If $s \in \{s_1, s_2\}$ satisfies $\Gamma_w \subseteq \mathrm{Mt}(\Xi, s|_T)$, then $s = \Xi$, since $\Gamma_w$ is not empty and distinct models never match; and $w \in \mathrm{Mt}(s, s)$ because $s$ sees $\psi$ at $w$.
- P3 holds with $D = 1$: the values at a point of $L_\emptyset$ of $0$, $-1$ and $\lambda$ are rational, hence so are the values of all PL functions.
- P4. Take $U = \emptyset$ and $W = \Xi$. The hypothesis gives a point over $w$ in $\mathrm{Vis}^\circ_\Xi(p^*\lambda) \subseteq \mathrm{Val}(\Xi)$, so all points over $w$ lie in $\mathrm{Val}(\Xi) = \mathrm{Vis}_\Xi(p^*\lambda)$, and there $\rho(\Xi, \Xi; z)$ holds.
- P5. Take $v$, $l_0$ and $l_1$ as in Example 10.5.1, and $X = t$. Every point over a point of $\mathrm{Val}(t)$ lies in $\mathrm{Val}(t) = \mathrm{Mt}(t, t) = \mathrm{Vis}_t(\lambda_t)$, whatever its last coordinate, which gives (i) and (ii). If $K_0 \ne \emptyset$, then $W = t$ by the definition of $\rho$, and (iii) is (ii); if $K_0 = \emptyset$, (iii) is empty.
- P6. Take $Z' = Z$: the set $\mathrm{Vis}_Z(\psi) = \mathrm{Val}(Z)$ is open and equals $\mathrm{Mt}(Z, Z)$.
- P7. Take $t_l = s_l$. All visible sets of $s_l$ coincide and are open, which gives the first two conclusions, and the third is the hypothesis $K_l \cap \{\psi \le a\} \subseteq \mathrm{Mt}^\circ(s_l, s_0)$.
- P8. Take $s = a$ if $w = 0$ and $s = b$ if $w = 1$.

P1 fails. Take $C = L_\emptyset$, $\psi = \lambda - 0$, $x = -7/4$, $y = -5/4$, $s = b$ and $t = a$. Then $C \cap \{\psi \le y\} = \{1\}$, where $b$ sees $\psi$; $C \cap \{\psi \ge x\} = \{0\}$, where $a$ sees $\psi$; and $C \cap \{x \le \psi \le y\} = \emptyset$. A model $r$ as in P1 would match $b$ at $1$ and $a$ at $0$, so it would be valid at both points, and neither model is. The conclusion of the theorem fails, since no model sees $\lambda$ at both points. Here P3 holds with $D = 1$, so Proposition 10.2.4 would apply if P1 held. Its proof starts from the models $a$ near $0$ and $b$ near $1$, given by P8, and joins them across a level of a PL function that separates the two points; that level is empty, and joining two models across an empty band is exactly what P1 does and what fails here.

| example | compact | P1 | P3 | P8 | conclusion |
|---|---|---|---|---|---|
| 10.5.1 | no | yes | $D = 2$ | yes | fails |
| 10.5.2 | yes | yes | $D = 2$ | fails at $0$ | fails |
| 10.5.3 | yes | fails | $D = 1$ | yes | fails |

In all three examples P2 to P7 hold, P3 with the value of $D$ in the table, so the examples say nothing about these hypotheses.

**Remark 10.5.4 (what is not known).** We do not know whether any one of the hypotheses P2 to P7 can be dropped from Theorem 10.2.1 when all the others are kept. P3 is used only to stop the induction of Section 10.4, through Lemma 10.3.1(b), and P2, P4, P5 and P6 only in Propositions 10.4.2 and 10.4.4, but this does not show that they are needed. The question concerns the abstract theorem only. For the link of a frame, Chapter 11 proves P3 directly (Proposition 11.3.3), takes P1 and P2 from Statement P (Questions 11.3.4 and 11.3.5), and obtains the other hypotheses from property (R) at points, from Statement P and from an induction over frames, so the application does not depend on the answer.
