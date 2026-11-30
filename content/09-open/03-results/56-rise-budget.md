---
title: A budget for the rises
nodes: [SG0000009R, SG0000009T, SG000000CR]
sources: [Hir67, CP19]
status: drafted
drafted_by: writer
reviewed_by: []
---
## A budget for the rises

This section reports the fifty-sixth research result. It continues Sections 3.44 and 3.51 on the question of Remark 3.30.21: is the number of rises on a branch of Rule 61.9' bounded? Section 3.51 asked for one possible answer, Direction B (Question 3.51.16): the value of $\omega$ at the start of a rise goes down from one rise to the next. Here we look for a quantity that each rise uses up and that the steps between two rises do not give back. We call such a quantity a *budget* for the rises. The section does not find a budget, and it does not answer the question.

The results are of three kinds. First, some bounds hold on every branch at rational points [P]. A rise starts only at a point with $\delta \in \mathbb Z$ and $\delta \ge 2$ (Proposition 3.56.1). Under the cap $\delta \le 2$, every rise except the last one is a curve rise of a special kind (Proposition 3.56.2). No step to the origin of a chart rises (Proposition 3.56.3). Second, the climb between two rises satisfies an inequality (Lemma 3.56.4 and Proposition 3.56.5) [P]. This inequality proves Direction B for one pair of rises, under two hypotheses (H1) and (H2) on the climb, when $\omega \ge \frac54$ at the first start. If Direction B holds on a branch, then the branch has at most $B\,\omega_1$ rises (Proposition 3.56.7). Third, we test 23 candidates for a budget on the germs of Section 3.51 [C]. Only $\omega$ never goes up at a step that is not a rise. Only three candidates are smaller at the second rise start than at the first (Proposition 3.56.9). After a rise, the climb can reach points where all three candidates are as large as before, and these points do not rise (Proposition 3.56.11). So the slope data alone cannot prove Direction B (Remark 3.56.12).

The germ $W_7$ of Section 3.51 is the germ $W$ of Theorem 3.44.6. The results come from research note 116, the task R2 of tamnd/singularity#362, and from its referee check, research note 116a, the task R4 of the same issue. The check repeated all the computations with an independent program, written from the definitions. This section applies all twelve fixes of the check (see the Status).

### Motivation

Conjecture 4.4.6 of Volume 7 says that every sequence of Rule 61.9' is finite. Along a branch, $\omega$ goes down or stays the same at each step, except at a rise. So a proof along these lines needs two things: a bound on the number of rises, and the finiteness of the runs on which $\omega$ is constant (Remark 3.51.17). This section is about the first thing.

The usual tool for such a bound is a budget. Each rise uses up some amount of a nonnegative quantity, and no other step gives this amount back. Theorem 3.38.4 says where a rise gets its increase: from the slopes $\mu_k$ of the boundary components that the new point leaves. A divisorial step lowers $\delta$ by $1$. Between two rises the branch goes down to $\delta \in (1, 2)$ and climbs back to $\delta = 2$ (Corollary 3.42.8). So the natural candidates measure the boundary, the room in $\delta$ above the slopes, the arithmetic of the slopes, or the Newton polyhedron. We test 23 of them on the computer. We also prove what the slope data give on the climb. The answer is precise. The slope data bound one pair of rise starts. This bound is sharp on the data. And the data contain climbs that give back every candidate that passes the other tests.

### Setting

We keep the setting of Sections 3.38, 3.40, 3.42 and 3.51. So $p$ is an odd prime, $k$ is a perfect field of characteristic $p$, $R = k[[x_0, x_1, x_2]]$, and $f = z^{2p} + a_1 z^{2p-1} + \dots + a_{2p}$ at a point $\xi$ of multiplicity $2p$, with a boundary $E \subseteq \{0, 1, 2\}$ and a simultaneously prepared coordinate $z$. The slopes are $\delta = \delta(1,1,1)$ and $\mu_k = \delta(e_k)$, and $\omega = \delta - \sum_{k \in E} \mu_k$ (Definition 4.4.1 of Volume 7). Put $B = \operatorname{lcm}(1, \dots, 2p)$. So $B = 60$ for $p = 3$. A step $\xi \to \xi'$ of Rule 61.9' (Definition 4.4.5 of Volume 7) is a *rise* if $\omega(\xi') > \omega(\xi)$, and then $\xi$ is a *rise start*. A *point rise* blows up the closed point, and a *curve rise* blows up a curve. All points are $k$-rational, as in Sections 3.38 to 3.42.

For a step to the chart of $x_j$ we use the notation of Section 3.40: the point $x_k / x_j = \lambda_k$ and $z / x_j = \nu$, the set $K = \{k \ne j : \lambda_k \ne 0\}$, where $k$ runs over the center for a curve, the set $E_0 = E \setminus (K \cup \{j\})$, and the new boundary $E' = \{j\} \sqcup E_0$. The step goes to the *origin of the chart* if $K = \emptyset$. We use these facts.

- (F1) Theorem 3.40.6. A rise is a main step, and its center is the closed point or an $\omega$-constant curve. It has $\nu = 0$, $K \cap E \ne \emptyset$ and $\delta(\xi) \in \mathbb Z$. For a curve rise this means $K = \{l\}$ with $l \in E$. Also $\omega(\xi) > 0$ at a rise start: if $\omega(\xi) = 0$, then Theorem 4.4.13 of Volume 7 keeps $\omega = 0$ at all later points.
- (F2) Lemma 3.42.1: a point has multiplicity $2p$ if and only if $\delta \ge 1$. Theorem 3.42.4: let $\delta(\xi) = 1$ and $\omega(\xi) > 0$. Then no step from $\xi$ rises. On a branch from $\xi$, a point has $\delta = 1$ if all the points before it, from $\xi$ on, have $\omega > 0$.
- (F3) Lemma 3.42.3. A divisorial step along $V(z, x_k)$, with $\mu_k \ge 1$, goes only to the origin of the chart. There $\delta' = \delta - 1$, $\mu_k' = \mu_k - 1$, the other $\mu_l$ do not change, and $E' = E \cup \{k\}$. Also $\omega' = \omega$ if $k \in E$, and $\omega' = \omega - \mu_k$ if $k \notin E$.
- (F4) Lemma 3.42.5. If $\delta(\eta) - \lfloor \mu_k(\eta) \rfloor \le 1$ for some $k$, then no branch through $\eta$ has a rise at $\eta$ or after $\eta$.
- (F5) Corollary 3.42.7. A point rise $\xi \to \xi'$ with $\delta(\xi') \le \delta(\xi)$ is the last rise on every branch through it.
- (F6) Proposition 3.38.3 with $\nu = 0$. A point step has $\delta(\xi') \le 2\delta - 1 - \mu_j \le 2\delta - 1$. A curve step with third index $m$ has $\delta(\xi') \le 2\delta - 1 - \mu_j - \mu_m$.
- (F7) The proof of Theorem 3.38.4 with $\nu = 0$. The slopes at $\xi'$ are suprema over the coordinates. So after a point step, $\mu_j(\xi') \ge \delta - 1$, and $\mu_k(\xi') \ge \mu_k$ for each $k \in E_0$. After a step along an $\omega$-constant curve $V(z, x_j, x_l)$ with third index $m$, $\mu_j(\xi') \ge \delta - \mu_m - 1$, and $\mu_m = 0$ if $m \notin E$ (the proof of Proposition 3.40.5).
- (F8) Remark 4.4.2 (6) of Volume 7: if $\delta > 1$, then each point of multiplicity $2p$ over the center has $\nu = 0$. Definition 4.4.5 (1) of Volume 7: if some $\mu_k \ge 1$, then the rule takes a divisorial step. So a main step has $\mu_k < 1$ for each $k$.
- (F9) Corollary 3.38.5 (2): if $\omega(\xi) > 0$, then $\omega$ does not go up at a step to the origin of a chart. If $\omega(\xi) = 0$, then Theorem 4.4.13 of Volume 7 keeps $\omega = 0$. Remark 3.38.12: a divisor that leaves the boundary never comes back.
- (F10) Corollary 3.42.8 (2). Let a point rise $\xi \to \eta$ with $\delta(\xi) = 2$ be followed by a later rise on the branch. Then $\delta(\eta) \in (2, 3) \setminus \mathbb Z$, and the next step is the divisorial step along $V(z, x_j)$. It goes to a point $\eta''$ with $\delta(\eta'') = \delta(\eta) - 1$, $\omega(\eta'') = \omega(\eta)$ and $E(\eta'') = E(\eta)$. We apply the corollary to the part of the branch from $\xi$ on. So $\xi \to \eta$ need not be the first rise of the branch.
- (F11) Remark 4.4.3 of Volume 7: $\delta$, each $\mu_k$ and $\omega$ lie in $\frac1B \mathbb Z$.

### Bounds on every branch

**Proposition 3.56.1 (no rise below $\delta = 2$).** Let $\xi \to \xi'$ be a rise. Then $\delta(\xi) \in \mathbb Z$ and $\delta(\xi) \ge 2$. So no rise starts at a point with $\delta < 2$. In particular, if all points of a branch from a point $\eta$ on have $\delta < 2$, then no rise starts at $\eta$ or after $\eta$. [P]

*Proof.* By (F1), $\delta(\xi) \in \mathbb Z$ and $\omega(\xi) > 0$. The point $\xi$ has multiplicity $2p$, so $\delta(\xi) \ge 1$ by Lemma 3.42.1. Assume $\delta(\xi) = 1$. Since $\omega(\xi) > 0$, Theorem 3.42.4 applies, and no step from $\xi$ rises. This is a contradiction. So $\delta(\xi) \ge 2$. $\square$

**Proposition 3.56.2 (curve rises that are the last ones, and the cap $\delta \le 2$).** Let $\xi \to \xi'$ be a curve rise along $V(z, x_j, x_l)$ with third index $m$, and let $\xi'$ be in the chart of $x_j$. Put $\delta = \delta(\xi)$ and $\delta' = \delta(\xi')$.

1. If $m \notin E$ and $\delta' \le \delta$, then no branch through $\xi'$ has a rise at $\xi'$ or after $\xi'$.
2. If $m \in E$ and $\delta' \le \delta - 1$, then no branch through $\xi'$ has a rise at $\xi'$ or after $\xi'$.
3. Let a branch have $\delta \le 2$ at each point. Then each rise on it, except the last one, is a curve rise with $l \in E$, $m \in E$, $\lambda_l \ne 0$, $\delta(\xi) = 2$ and $\delta' \in (1, 2]$. So if the branch has no curve rise of this kind, then it has at most one rise.

[P]

*Proof.* By (F1), $\nu = 0$ and $\delta \in \mathbb Z$. By (F7), $\mu_j(\xi') \ge \delta - 1 - \mu_m$, with $\mu_m = 0$ if $m \notin E$.

(1) Here $\mu_j(\xi') \ge \delta - 1$, and $\delta - 1$ is an integer. So $\lfloor \mu_j(\xi') \rfloor \ge \delta - 1$, and $\delta' - \lfloor \mu_j(\xi') \rfloor \le \delta - (\delta - 1) = 1$. Now (F4) at $\xi'$ gives the claim.

(2) The step is a main step by (F1), so $\mu_m < 1$ by (F8). So $\mu_j(\xi') > \delta - 2$, and $\delta - 2$ is an integer. So $\lfloor \mu_j(\xi') \rfloor \ge \delta - 2$, and $\delta' - \lfloor \mu_j(\xi') \rfloor \le (\delta - 1) - (\delta - 2) = 1$. Now (F4) at $\xi'$ gives the claim.

(3) Let $\xi \to \xi'$ be a rise on the branch that is not the last one. By Proposition 3.56.1, $\delta(\xi) \ge 2$, so $\delta(\xi) = 2$ by the cap. Also $\delta' \le 2 = \delta(\xi)$ by the cap. A point rise with $\delta' \le \delta(\xi)$ is the last rise by (F5). So the rise is a curve rise. By (F1), $K = \{l\}$ with $l \in E$, so $\lambda_l \ne 0$. If $m \notin E$, then by (1) no rise follows. This is a contradiction, so $m \in E$. If $\delta' \le 1$, then by (2) no rise follows. So $\delta' \in (1, 2]$. $\square$

Part (3) is a partial bound for the cap $\delta \le 2$. The open case is a chain of curve rises with $l, m \in E$. No curve rise is known (Remark 3.42.12), and none occurs in the computed trees (Proposition 3.56.9 (2)). Section 3.63 closes this case: a curve rise has $\mu_m = 0$ (Corollary 3.63.4), a rise with $\delta(\xi') \le \delta(\xi)$ is the last one (Corollary 3.63.5), and so a branch with $\delta \le 2$ at each point has at most one rise (Theorem 3.63.6).

**Proposition 3.56.3 (chart origins and the boundary).**

1. No step to the origin of a chart is a rise. So a toric branch with any boundary $E$, in the sense of Definition 4.5.20 of Volume 7, has no rise. In particular, the $\omega$-constant loop of $W_N$ (Proposition 4.4.16 of Volume 7) has no rise on it, and each rise in the tree of $W_N$ leaves the loop at a point with $K \ne \emptyset$.
2. Each rise $\xi \to \xi'$ removes from the boundary a component $V(x_k)$ with $k \in K \cap E$ and $\mu_k > 0$. The point $\xi'$ is not on the strict transform of $V(x_k)$, and this divisor never comes back to the boundary.

[P]

*Proof.* (1) At the origin of a chart $K = \emptyset$, and (F9) applies: if $\omega(\xi) > 0$, then $\omega$ does not go up by Corollary 3.38.5 (2), and if $\omega(\xi) = 0$, then $\omega$ stays $0$ by Theorem 4.4.13 of Volume 7. Each step of a toric branch goes to the origin of a chart. The loop of $W_N$ is a toric branch with boundary $\{0, 2\}$ by Remark 4.4.17 (1) of Volume 7. A rise has $K \cap E \ne \emptyset$ by (F1), so it goes to a point with $K \ne \emptyset$.

(2) At a rise start $\omega(\xi) > 0$ by (F1), so Corollary 3.38.5 (1) applies. It gives an index $k \in E$ of the center, with $k \ne j$ and $\mu_k > 0$, such that $\xi'$ is not on the strict transform of $V(x_k)$. So $\lambda_k \ne 0$, and $k \in K \cap E$. By Remark 3.38.12 the divisor never comes back. $\square$

So a rise uses up a boundary component. But the boundary is not a budget. Each step adds its exceptional divisor to the boundary (Remark 3.38.12), and the computations show that the climb gives the boundary back. On every computed branch the boundary at each rise start is $\{0, 2\}$, at the first and at the second rise of the branch [C] (Proposition 3.56.9 (2)). Also $|E|$ goes up at 2100 steps to the origin of a chart in the computed trees [C] (Proposition 3.56.9 (3)). The sum $L = \sum_{k \in E} \mu_k$ is even larger at the second start: $\frac{14}{15}$, against $\frac7{10}$ or $\frac56$ at the first start [C].

### The climb after a rise from $\delta = 2$

**Lemma 3.56.4 (the two-chart bound).** Let $\zeta_0 \to \zeta_1 \to \dots \to \zeta_n$ be blowups of the closed point, at rational points of multiplicity $2p$, with $\delta(\zeta_t) > 1$ for $t < n$. Let the step $\zeta_t \to \zeta_{t+1}$ go to the chart of $x_{j_t}$, in the coordinates at $\zeta_t$, with the set $K_t$ and $E_0^{(t)} = E(\zeta_t) \setminus (K_t \cup \{j_t\})$. Let $0 \le s \le n - 2$, put $a = j_s$ and $b = j_{n-1}$, and assume that $a \in E_0^{(t)}$ for each $t$ with $s < t \le n - 1$. Then $a \ne b$, $a, b \in E(\zeta_n)$, and
$$\mu_a(\zeta_n) \ge \delta(\zeta_s) - 1, \qquad \mu_b(\zeta_n) \ge \delta(\zeta_{n-1}) - 1, \qquad \omega(\zeta_n) \le \delta(\zeta_n) - (\delta(\zeta_s) - 1) - (\delta(\zeta_{n-1}) - 1).$$
[P]

*Proof.* By (F8), $\nu = 0$ at each step, since $\delta(\zeta_t) > 1$. The step $s$ goes to the chart of $x_a$. So $a \in E(\zeta_{s+1})$, and $\mu_a(\zeta_{s+1}) \ge \delta(\zeta_s) - 1$ by (F7). Let $s < t \le n - 1$. Then $a \in E_0^{(t)} \subseteq E(\zeta_{t+1})$, and (F7) gives $\mu_a(\zeta_{t+1}) \ge \mu_a(\zeta_t)$. By induction on $t$, $a \in E(\zeta_n)$ and $\mu_a(\zeta_n) \ge \delta(\zeta_s) - 1$. The last step goes to the chart of $x_b$. So $b \in E(\zeta_n)$, and $\mu_b(\zeta_n) \ge \delta(\zeta_{n-1}) - 1$ by (F7). Since $s \le n - 2$, the index $t = n - 1$ satisfies $s < t$, so $a \in E_0^{(n-1)}$. This set does not contain $j_{n-1} = b$, so $a \ne b$. Each $\mu$ is at least $0$. So
$$\omega(\zeta_n) = \delta(\zeta_n) - \sum_{k \in E(\zeta_n)} \mu_k(\zeta_n) \le \delta(\zeta_n) - \mu_a(\zeta_n) - \mu_b(\zeta_n). \qquad \square$$

In words: the chart $a$ of an early step puts a large slope $\mu_a$ into the boundary, the condition on $E_0^{(t)}$ keeps it there, and the last chart $b$ adds a second large slope. Together they cap $\omega$ at the end.

**Proposition 3.56.5 (the climb inequality).** Let $\xi \to \eta$ be a point rise with $\delta(\xi) = 2$, in the chart of $x_j$. Put $\delta' = \delta(\eta)$ and $E_0 = E(\xi) \setminus (K \cup \{j\})$. Assume that a second rise follows $\xi \to \eta$ on the branch. Let $\eta''$ be the point after $\eta$, as in (F10). Let $\xi_2$ be the first point after $\eta''$ with $\delta \ge 2$. Write the part of the branch from $\eta''$ to $\xi_2$ as $\eta'' = \zeta_0 \to \zeta_1 \to \dots \to \zeta_n = \xi_2$, with the step $\zeta_t \to \zeta_{t+1}$ in the chart of $x_{j_t}$ and with $E_0^{(t)}$ as in Lemma 3.56.4. Assume $\delta(\xi_2) = 2$. By the proof below, this holds if the second rise starts at $\xi_2$. Assume also:

- (H1) each step $\zeta_t \to \zeta_{t+1}$ is a blowup of the closed point;
- (H2) $a = j_0$ and $b = j_{n-1}$ are different, and $a \in E_0^{(t)}$ for $1 \le t \le n - 1$. So the first chart stays in the boundary. If $n \ge 2$, then the second condition gives $a \ne b$, as in the proof of Lemma 3.56.4. The first condition excludes $n = 1$.

Then:

1. $n \ge 2$, $\delta(\zeta_{n-1}) \ge \frac32$, and $\delta' \ge 2 + 2^{-n}$;
2. $\omega(\xi_2) \le \frac72 - \delta' \le \frac32 - 2^{-n}$, and for $n = 2$, $\omega(\xi_2) \le 5 - \delta' - \delta(\zeta_1) \le \frac54$;
3. $\omega(\xi) < \delta' - 1 - \sum_{k \in E_0} \mu_k(\xi)$;
4. $\omega(\xi) + \omega(\xi_2) < \frac52 - \sum_{k \in E_0} \mu_k(\xi)$. In particular, if $\omega(\xi) \ge \frac54$, then $\omega(\xi_2) < \omega(\xi)$;
5. the second rise starts at $\xi_2$ or at a later point $\xi^{(2)}$, and $\omega(\xi^{(2)}) \le \omega(\xi_2)$. So $\omega$ at the next rise start is at most $\omega(\xi_2)$, and (4) holds with $\xi^{(2)}$ in place of $\xi_2$.

[P]

*Proof.* First we find the shape of the climb. By (F10), $\delta' \in (2, 3) \setminus \mathbb Z$, the step $\eta \to \eta''$ is divisorial, and $\delta(\zeta_0) = \delta' - 1 \in (1, 2)$. By Proposition 3.56.1, no point among $\eta, \zeta_0, \zeta_1, \dots, \zeta_{n-1}$ starts a rise: $\delta(\eta) \notin \mathbb Z$, and the other points have $\delta < 2$ by the choice of $\xi_2$. So the second rise starts at $\xi_2$ or later. In particular $\xi_2$ exists, since the second rise starts at a point with $\delta \ge 2$. Next, $\omega > 0$ at $\zeta_0, \dots, \zeta_{n-1}$. Indeed, if $\omega = 0$ at one of them, then Theorem 4.4.13 of Volume 7 keeps $\omega = 0$ at all later points, and no rise follows. Now let $t < n$. If $\delta(\zeta_t) < 1$, then $\zeta_t$ does not have multiplicity $2p$ (Lemma 3.42.1). If $\delta(\zeta_t) = 1$, then Theorem 3.42.4 (2) gives $\delta(\xi_2) = 1$, since $\omega > 0$ at $\zeta_t, \dots, \zeta_{n-1}$. This contradicts $\delta(\xi_2) \ge 2$. So $\delta(\zeta_t) \in (1, 2)$ for each $t < n$. By (F8), each step of the climb has $\nu = 0$. By (H1) and (F6),
$$\delta(\zeta_{t+1}) - 1 \le 2\,(\delta(\zeta_t) - 1) \quad \text{for } 0 \le t < n. \tag{$\ast$}$$
In particular $\delta(\xi_2) \le 2\,\delta(\zeta_{n-1}) - 1 < 3$. If the second rise starts at $\xi_2$, then $\delta(\xi_2) \in \mathbb Z$ by Proposition 3.56.1, so $\delta(\xi_2) = 2$. This proves the claim before (H1).

(1) Since $a \ne b$, we have $n \ge 2$. By ($\ast$) for $t = n - 1$, $1 = \delta(\xi_2) - 1 \le 2\,(\delta(\zeta_{n-1}) - 1)$, so $\delta(\zeta_{n-1}) \ge \frac32$. By ($\ast$) for all $t$, $1 \le 2^n (\delta(\zeta_0) - 1) = 2^n (\delta' - 2)$. So $\delta' \ge 2 + 2^{-n}$.

(2) By (H1), (H2) and $\delta(\zeta_t) > 1$ for $t < n$, Lemma 3.56.4 applies with $s = 0$. Since $\delta(\zeta_0) = \delta' - 1$ and $\delta(\xi_2) = 2$, it gives
$$\omega(\xi_2) \le 2 - (\delta' - 2) - (\delta(\zeta_{n-1}) - 1) = 5 - \delta' - \delta(\zeta_{n-1}).$$
With $\delta(\zeta_{n-1}) \ge \frac32$ this is at most $\frac72 - \delta'$. By (1), $\frac72 - \delta' \le \frac32 - 2^{-n}$. For $n = 2$ we have $\zeta_{n-1} = \zeta_1$ and $\delta' \ge \frac94$ by (1). So $\omega(\xi_2) \le 5 - \delta' - \delta(\zeta_1) \le 5 - \frac94 - \frac32 = \frac54$.

(3) By (F1), the rise has $\nu = 0$, and $E(\eta) = \{j\} \sqcup E_0$. By (F7), $\mu_j(\eta) \ge \delta(\xi) - 1 = 1$, and $\mu_k(\eta) \ge \mu_k(\xi)$ for each $k \in E_0$. So $\omega(\eta) \le \delta' - 1 - \sum_{k \in E_0} \mu_k(\xi)$. The step is a rise, so $\omega(\xi) < \omega(\eta)$.

(4) Add (2) and (3): $\omega(\xi) + \omega(\xi_2) < (\delta' - 1 - \sum_{k \in E_0} \mu_k(\xi)) + (\frac72 - \delta') = \frac52 - \sum_{k \in E_0} \mu_k(\xi)$. If $\omega(\xi) \ge \frac54$, then $\omega(\xi_2) < \frac52 - \omega(\xi) \le \frac54 \le \omega(\xi)$.

(5) We showed at the start that the second rise starts at $\xi_2$ or at a later point $\xi^{(2)}$. No step from $\xi_2$ to $\xi^{(2)}$ is a rise, so $\omega$ does not go up on this part of the branch. So $\omega(\xi^{(2)}) \le \omega(\xi_2)$. $\square$

The hypothesis (H1) only excludes curve steps. Each step of the climb is a main step. Indeed, a divisorial step from $\zeta_t$ goes to $\delta(\zeta_t) - 1 < 1$ by (F3). So the next point does not have multiplicity $2p$ (Lemma 3.42.1), and the climb cannot reach $\xi_2$. A monomial step needs $\omega = 0$, and $\omega > 0$ on the climb. A main step blows up the closed point or a curve, since a surface $V(z, x_k)$ is permissible only if $\mu_k \ge 1$ (Remark 4.4.2 (4) of Volume 7). So (H1) says exactly that no step of the climb is a curve step. The computations show that (H1) can fail on a climb (Proposition 3.56.10).

The proposition does not use the hypothesis (H) of Definition 3.51.2. The bound $\mu_a(\xi_2) \ge \delta' - 2$ of Lemma 3.56.4 is the inequality half of Theorem 3.51.6 (1), here without (H). When the climb is the W cycle of Definition 3.51.1 and (H) holds, the two results meet. Theorem 3.51.6 (2) gives $\omega(\xi_2) \ge 8 - 3\delta'$, and with (2) above this forces $\delta' \ge \frac94$. Part (1) gives the same bound for $n = 2$ without (H).

What does a rise use up? A rise needs a large $\delta'$, since $\omega(\xi) < \delta' - 1$ by (3). The excess $\delta' - 2$ goes into $\mu_a(\zeta_1)$. The hypothesis (H2) keeps it in the boundary up to $\xi_2$, and there it caps $\omega(\xi_2)$ by (2). So the sum $\omega(\xi) + \omega(\xi_2)$ is below $\frac52$. This bounds one pair of rise starts, but it does not bound a chain of them. For example, the value $\omega = \frac76$ at every start satisfies (4), since $\frac76 + \frac76 = \frac73 < \frac52$. Remark 3.56.12 shows that (2) and (3) are sharp on the data.

### A worked example

We follow Proposition 3.56.5 on the branch of Theorem 3.44.6. This is the germ $W = W_7$, with the branch $\xi_0 \to N \to N_0 \to N_1 \to N_2 \to N_3$ and the two rises $\xi_0 \to N$ and $N_2 \to N_3$. All numbers below come from the table of Theorem 3.44.6, so the example is proved [P].

The first rise $\xi = \xi_0 \to \eta = N$ is a point step in the chart of $x_0$ with $K = \{2\}$. So $j = 0$ and $E_0 = \{0, 2\} \setminus (\{2\} \cup \{0\}) = \emptyset$. Here $\delta(\xi) = 2$, $\omega(\xi) = \frac{13}{10}$ and $\delta' = \frac73$. Part (3) says $\frac{13}{10} < \frac73 - 1 = \frac43$. In fact $\omega(N) = \frac43$, so the bound $\omega(\eta) \le \delta' - 1$ of the proof is an equality.

The next step is the divisorial step along $V(z, y_0)$ to $\eta'' = N_0 = \zeta_0$. It has $\delta(N_0) = \frac43 = \delta' - 1$ and $\omega(N_0) = \frac43$. Then the branch climbs. The point $\zeta_1 = N_1$ is the origin of the chart of $y_0$, with $\delta = \frac85$. The point $\zeta_2 = N_2$ is the origin of the chart of $y_2$, with $\delta = 2$. So $\xi_2 = N_2$, $n = 2$, $j_0 = 0$ and $j_1 = 2$. Both steps blow up the closed point, so (H1) holds. The step $N_1 \to N_2$ goes to the origin of a chart, so $K_1 = \emptyset$ and $E_0^{(1)} = E(N_1) \setminus \{2\} = \{0\}$. So $a = 0 \in E_0^{(1)}$ and $b = 2 \ne a$, and (H2) holds. The second rise starts at $\xi_2 = N_2$.

Now we check the bounds. Part (1): $\delta(\zeta_1) = \frac85 \ge \frac32$ and $\delta' = \frac73 \ge \frac94$. Lemma 3.56.4 gives $\mu_0(N_2) \ge \delta(N_0) - 1 = \frac13$ and $\mu_2(N_2) \ge \delta(N_1) - 1 = \frac35$. The table has $\mu_0(N_2) = \frac13$ and $\mu_2(N_2) = \frac35$, so both bounds are equalities. Part (2) gives $\omega(N_2) \le 5 - \frac73 - \frac85 = \frac{16}{15}$, and the table has $\omega(N_2) = \frac{16}{15}$. So (2) is an equality too. Part (4) gives $\omega(N_2) < \frac52 - \frac{13}{10} = \frac65$. Since $\frac65 < \frac{13}{10}$, the value of $\omega$ goes down from the first rise start to the second. This follows from $\omega(\xi_0)$ and the shape of the climb alone.

The second rise $N_2 \to N_3$ is again a point step in the chart of $y_0$ with $K = \{2\}$ and $E_0 = \emptyset$. Part (3) reads $\frac{16}{15} < \frac{13}6 - 1 = \frac76$, and $\omega(N_3) = \frac76$. For a third rise, a climb from $N_3$ must come back to $\delta = 2$. If this climb satisfies (H1) and (H2), then part (1) with $\delta' = \frac{13}6$ needs $\frac16 \ge 2^{-n}$, so $n \ge 3$. In the computed trees every climb after a rise to $\frac{13}6$ falls to $\delta \le 1$ [C] (Proposition 3.56.10).

### The computed branches and the conditional bound

**Corollary 3.56.6 (the computed branches).** The implication is [P], and the hypotheses are [C]. Consider the 12 computed branches with two rises of Proposition 3.56.9: two each in $W_7$, $V$, $Q_1 + P z$ and $S_3$, and four in $U$. The computations show the following on each of them. The first rise is a point rise from $\delta = 2$ with $E_0 = \emptyset$. The climb has $n = 2$ point steps in the charts $a = 0$ and $b = 2$, and $\delta(\xi_2) = 2$. So (H1) and (H2) hold. The second rise starts at $\xi_2$, except on two branches of $U$, where it starts five steps later at a point with the same $\omega = \frac{16}{15}$. Given these facts:

1. For $W_7$, $V$, $Q_1 + P z$ and $U$, the first start has $\omega(\xi) = \frac{13}{10} \ge \frac54$. So $\omega < \frac65$ at the second start, and $\omega$ goes down from the first start to the second. The computed value is $\frac{16}{15}$.
2. For $S_3$, the first start has $\omega(\xi) = \frac76 < \frac54$. Here Proposition 3.56.5 gives only $\omega(\xi_2) \le \frac54$. The computed value is $\frac{16}{15}$.

*Proof.* Since $E_0 = \emptyset$, Proposition 3.56.5 (4) reads $\omega(\xi) + \omega(\xi_2) < \frac52$, and part (5) carries the bound from $\xi_2$ to the second rise start. For $\omega(\xi) = \frac{13}{10}$ this gives $\omega < \frac65$ at the second start. For $\omega(\xi) = \frac76$, part (4) gives only $\omega(\xi_2) < \frac43$, and part (2) with $n = 2$ gives $\omega(\xi_2) \le \frac54$. $\square$

For $W_7$ the two branches are the branch of Theorem 3.44.6 with $\lambda' = 1$ and $\lambda' = 2$. So for $W_7$ the hypotheses are proved, as in the worked example. The branches of $Q_1 + P z$ have the same slope data at the rise starts and on the climb [C].

**Proposition 3.56.7 (the conditional bound).** Let a branch have the rise starts $\xi^{(1)}, \xi^{(2)}, \dots$ in this order, and let $\xi_0$ be its first point. Assume that $\omega(\xi^{(i+1)}) < \omega(\xi^{(i)})$ for each $i$. So the answer to Question 3.51.16 is yes on this branch. Then the branch has at most $B\,\omega(\xi^{(1)}) \le B\,\omega(\xi_0)$ rises. For $p = 3$ the bound is $60\,\omega_1$ with $\omega_1 = \omega(\xi^{(1)})$, for example $78$ for $\omega_1 = \frac{13}{10}$. [P]

*Proof.* By (F1), $\omega(\xi^{(i)}) > 0$, and by (F11), $\omega(\xi^{(i)}) \in \frac1B \mathbb Z$. Each rise has its own start, and by the assumption the values $\omega(\xi^{(i)})$ are distinct. They lie in $\frac1B \mathbb Z \cap (0, \omega(\xi^{(1)})]$, and this set has $B\,\omega(\xi^{(1)})$ elements. No step before $\xi^{(1)}$ is a rise, so $\omega$ does not go up before $\xi^{(1)}$, and $\omega(\xi^{(1)}) \le \omega(\xi_0)$. $\square$

This is the bound stated after Question 3.51.16, with a proof for each odd $p$. It needs Direction B, which is open.

### The candidates for a budget

We test these 23 quantities at each point:

- $\omega$, $\delta$, $\mu_0$, $\mu_1$, $\mu_2$;
- the boundary: $|E|$, $L = \sum_{k \in E} \mu_k$, $L_{\max} = \max_{k \in E} \mu_k$ (with $L_{\max} = 0$ if $E = \emptyset$), and $\mathrm{cap} = \max_j \big(\sum_{k \in E,\, k \ne j} \mu_k - [j \notin E]\, \mu_j\big)$, the largest rise that Theorem 3.38.4 allows over all charts;
- mixed: $\omega + L_{\max}$, $\omega + \mathrm{cap}$, $\omega - L_{\max}$, and $\kappa = \delta - 1 - L_{\max}$;
- arithmetic: the denominators of $\delta$ and of $\omega$, and $\omega$ times its denominator;
- the polyhedron: the number of monomials on the $\delta$-face, $\operatorname{ord}_{x_0} a_2$, $\operatorname{ord}_{x_0} a_6 / 6$, $\operatorname{ord}_{x_2} a_6 / 6$, and the curve slopes $\delta(\mathbb 1_{12})$, $\delta(\mathbb 1_{01})$, $\delta(\mathbb 1_{02})$.

The loop of $W_N$ lowers the exponent $\operatorname{ord}_{x_0} a_2$ by $1$ (Proposition 4.4.16 (1) of Volume 7). So this exponent is a candidate for a budget of the runs. A point *could start a rise* if $\delta \in \mathbb Z$, $\delta \ge 2$, $\omega > 0$ and the rule takes a main step there. By (F1) and Proposition 3.56.1, each rise start has these properties. There are three tests.

- (T1) The candidate never goes up at a step that is not a rise. Then it is a monovariant.
- (T2) On each branch with two rises, the candidate is smaller at the second rise start than at the first.
- (T3) After a rise, the candidate is smaller at each later point that could start a rise than at the last rise start. Then it is a budget that the climb does not give back.

The quantity $\omega$ passes T1 by the definition of a rise. The next candidate does not raise $\delta - 1$ above the boundary at a divisorial step.

**Proposition 3.56.8 (the room above the boundary).** Put $\kappa = \delta - 1 - L_{\max}$.

1. The quantity $\kappa$ does not go up at a divisorial step. It goes down by at least $1$, unless the step is along $V(z, x_k)$ with $k \in E$ and $\mu_k = L_{\max}$. [P]
2. In the computed trees of Proposition 3.56.9, $\kappa$ goes down at each rise, it never goes up at a divisorial step or at a step to a point off the origin of a chart, and it goes up at many steps to the origin of a chart [C]. With ties: rule, the 8 trees have 78 rises and 360 steps to a chart origin where $\kappa$ goes up. With ties: all, the 7 complete trees ($W_7$, $V$, $Q_1 + P z$, $S_3$, $W_8$, $W_9$ and $U$) have 62 rises, all with $\kappa$ down, and 12670 steps to a chart origin where $\kappa$ goes up. Without $U$ these numbers are 57 and 12602. At the two rise starts of each of the 12 branches with two rises, $\kappa$ is $\frac12$ and then $\frac25$.

*Proof of (1).* Let the step be along $V(z, x_k)$ with $\mu_k \ge 1$. By (F3), $\delta' = \delta - 1$, $\mu_k' = \mu_k - 1$, the other $\mu$ do not change, and $E' = E \cup \{k\}$. So $L_{\max}' \ge \mu_i$ for each $i \in E$ with $i \ne k$, and $L_{\max}' \ge \mu_k - 1$. If $k \notin E$, then $L_{\max}' \ge L_{\max}$, and $\kappa' = \delta - 2 - L_{\max}' \le \kappa - 1$. If $k \in E$ and $L_{\max} = \mu_i$ for some $i \in E$ with $i \ne k$, then again $L_{\max}' \ge L_{\max}$ and $\kappa' \le \kappa - 1$. If $k \in E$ and $\mu_k = L_{\max}$, then $L_{\max}' \ge L_{\max} - 1$, and $\kappa' \le \delta - 2 - (L_{\max} - 1) = \kappa$. $\square$

So in the computed trees, $\kappa$ fails T1 only at the origins of charts [C]. Part (1) proves this only for the divisorial steps. For example, at the root of each germ $\delta = 2$ and $\kappa = \frac12$, and the step to the origin of the chart of $x_0$ gives $\delta' = \frac83$ and $\kappa' = \frac23$ [C]. A proof that $\kappa$ goes down at each rise is not known [O]. At a point rise $\xi \to \eta$, $j \in E(\eta)$ and $\mu_j(\eta) \ge \delta - 1$ by (F7), so $\kappa(\eta) \le \delta' - \delta$. But $\kappa(\xi) = \delta - 1 - L_{\max}(\xi)$, and nothing forces $\delta' - \delta < \delta - 1 - L_{\max}(\xi)$.

### The computations

The following computations are exact, over $\mathbb F_3$, at rational points, with $p = 3$ [C]. The germs are $W_7$, $W_8$, $W_9$, $W_{11}$, $V$, $Q_1 + P z$, $S_3$ and $U$ of the Setting of Section 3.51, with $E = \{0, 2\}$ at the root. A tree follows all $\mathbb F_3$-rational points of multiplicity $6$ over each center, and all $\nu$. As in Proposition 3.51.15, "ties: rule" follows only the center that the tie-break of Definition 4.4.5 (3) of Volume 7 chooses, and "ties: all" follows every tied center. A node with $\omega = 0$ is counted but not expanded, since Theorem 4.4.13 of Volume 7 applies there. A step that is not a rise is "div" if it is divisorial, "orig" if it goes to the origin of a chart ($K = \emptyset$), and "lam" otherwise. The rises are counted apart. The programs of note 116 and the independent program of note 116a give the same numbers. Both use the library of research note 114a for the preparation and the rule.

**Proposition 3.56.9 (the candidate tests).** [C]

1. *The trees.* Each tree in the table is complete. The tree of $W_{11}$ with ties: all was not computed.

| germ | ties: rule, nodes | rises | branches with two rises | ties: all, nodes | rises | branches with two rises |
|---|---|---|---|---|---|---|
| $W_7$ | $1331$ | $10$ | $2$ | $22933$ | $10$ | $2$ |
| $V$ | $469$ | $3$ | $2$ | $563$ | $3$ | $2$ |
| $Q_1 + P z$ | $1873$ | $12$ | $2$ | $69559$ | $12$ | $2$ |
| $S_3$ | $1676$ | $10$ | $2$ | $68562$ | $10$ | $2$ |
| $W_8$ | $1788$ | $10$ | $0$ | $82309$ | $10$ | $0$ |
| $W_9$ | $2357$ | $12$ | $0$ | $305281$ | $12$ | $0$ |
| $W_{11}$ | $3521$ | $16$ | $0$ | not computed | | |
| $U$ | $1100$ | $5$ | $4$ | $1396$ | $5$ | $4$ |

The trees with ties: all have the same rises as the trees with ties: rule, with the same phase, depth and slope data before and after each rise. For $W_7$, Proposition 3.44.14 (1) reports the same rises, $8$ in the phase $0$ and $2$ in the phase $1$, in another convention for the free coordinates, with $2103$ nodes.

2. *The rises.* Each of the 78 rises with ties: rule, and each of the 62 rises with ties: all, is a point step with $\nu = 0$ from $\delta = 2$ to the chart of $x_0$ at $\lambda = (0, 0, \pm 1)$. It has $K = \{2\}$, $E = \{0, 2\}$ and $E_0 = \emptyset$. No rise is a curve rise. The table gives the values of $\omega$ at the rise starts, with the number of rises and the depths. The phase is as in Definition 3.51.1 (6).

| germ | phase $0$ (first rise on the path) | phase $1$ (second rise on the path) |
|---|---|---|
| $W_7$ | $\frac{13}{10}$ (2, depth 0), $\frac76$ (6, depths 5, 10, 15) | $\frac{16}{15}$ (2, depth 4, $\delta' = \frac{13}6$) |
| $V$ | $\frac{13}{10}$ (1) | $\frac{16}{15}$ (2, depth 4, $\delta' = \frac73$) |
| $Q_1 + P z$ | $\frac{13}{10}$ (2), $\frac{17}{15}$ (2, depth 4, $\delta' = \frac{13}6$), $\frac76$ (6) | $\frac{16}{15}$ (2, depth 4, $\delta' = \frac{13}6$) |
| $S_3$ | $\frac76$ (8, depths 0, 5, 10, 15) | $\frac{16}{15}$ (2, depth 4, $\delta' = \frac{13}6$) |
| $W_8$, $W_9$, $W_{11}$ | $\frac{13}{10}$ (2), $\frac76$ (8, 10 and 14) | none |
| $U$ | $\frac{13}{10}$ (1) | $\frac{16}{15}$ (2 at depth 4 with $\delta' = \frac73$, 2 at depth 9 with $\delta' = \frac{13}6$) |

All rises of the phase $0$ go to $\delta' = \frac73$ and $\omega' = \frac43$, except the rises from $\frac{17}{15}$ in $Q_1 + P z$, which go to $\delta' = \frac{13}6$ and $\omega' = \frac76$. On the 12 branches with two rises, the first start is the root, and $E = \{0, 2\}$ at both starts.

3. *Test T1.* The table gives, over the 8 trees with ties: rule, the number of steps that are not rises at which the candidate goes up, and the behaviour at the 78 rises. The steps that are not rises are 1000 "div", 8714 "orig" and 4315 "lam" steps.

| candidate | up at div | up at orig | up at lam | at the 78 rises (up/same/down) |
|---|---|---|---|---|
| $\omega$ | $0$ | $0$ | $0$ | $78/0/0$ |
| $\delta$ | $0$ | $848$ | $63$ | $78/0/0$ |
| $\mu_0$ | $0$ | $644$ | $2726$ | $78/0/0$ |
| $\mu_1$ | $0$ | $1183$ | $652$ | $0/78/0$ |
| $\mu_2$ | $0$ | $579$ | $0$ | $0/0/78$ |
| $\lvert E \rvert$ | $0$ | $2100$ | $28$ | $0/0/78$ |
| $L$ | $0$ | $3204$ | $2530$ | $78/0/0$ |
| $L_{\max}$ | $0$ | $1487$ | $3126$ | $78/0/0$ |
| $\mathrm{cap}$ | $0$ | $3111$ | $3988$ | $78/0/0$ |
| $\omega + L_{\max}$ | $0$ | $671$ | $438$ | $78/0/0$ |
| $\omega + \mathrm{cap}$ | $0$ | $778$ | $644$ | $78/0/0$ |
| $\omega - L_{\max}$ | $1000$ | $1462$ | $32$ | $0/0/78$ |
| $\kappa$ | $0$ | $360$ | $0$ | $0/0/78$ |
| denominator of $\delta$ | $0$ | $2270$ | $1442$ | $78/0/0$ |
| denominator of $\omega$ | $0$ | $1082$ | $329$ | $0/0/78$ |
| $\omega$ times its denominator | $0$ | $889$ | $102$ | $0/0/78$ |
| monomials on the face | $0$ | $1539$ | $429$ | $60/8/10$ |
| $\operatorname{ord}_{x_0} a_2$ | $0$ | $599$ | $2055$ | $78/0/0$ |
| $\operatorname{ord}_{x_0} a_6 / 6$ | $0$ | $623$ | $2712$ | $78/0/0$ |
| $\operatorname{ord}_{x_2} a_6 / 6$ | $0$ | $569$ | $0$ | $0/0/78$ |
| $\delta(\mathbb 1_{12})$ | $0$ | $1226$ | $30$ | $0/0/78$ |
| $\delta(\mathbb 1_{01})$ | $0$ | $656$ | $1216$ | $78/0/0$ |
| $\delta(\mathbb 1_{02})$ | $0$ | $1104$ | $1550$ | $78/0/0$ |

Only $\omega$ has no up at all. At the "div" steps, every candidate except $\omega - L_{\max}$ has no up. At the "lam" steps, exactly $\omega$, $\mu_2$, $\kappa$ and $\operatorname{ord}_{x_2} a_6 / 6$ have no up. At the "orig" steps, only $\omega$ has no up. The six complete trees with ties: all of note 116, namely $W_7$, $V$, $Q_1 + P z$, $S_3$, $W_8$ and $W_9$, have the same pattern of zero and nonzero cells.

4. *Test T2.* The table gives the candidates at the first and at the second rise start of the 12 branches with two rises (trees with ties: rule).

| germ | $\omega$ | $\mu$ | $L$ | $\mathrm{cap}$ | $\kappa$ | $\omega - L_{\max}$ | $\operatorname{ord}_{x_0} a_2$ | $\delta(\mathbb 1_{12})$ | $\delta'$ at the two rises |
|---|---|---|---|---|---|---|---|---|---|
| $W_7$, $Q_1 + P z$ | $\frac{13}{10} \to \frac{16}{15}$ | $(\frac15, \frac12, \frac12) \to (\frac13, \frac12, \frac35)$ | $\frac7{10} \to \frac{14}{15}$ | $\frac12 \to \frac35$ | $\frac12 \to \frac25$ | $\frac45 \to \frac7{15}$ | $7 \to 5$ | $\frac32 \to \frac32$ | $\frac73$, $\frac{13}6$ |
| $V$ | $\frac{13}{10} \to \frac{16}{15}$ | $(\frac15, \frac12, \frac12) \to (\frac13, \frac12, \frac35)$ | $\frac7{10} \to \frac{14}{15}$ | $\frac12 \to \frac35$ | $\frac12 \to \frac25$ | $\frac45 \to \frac7{15}$ | $9 \to 7$ | $\frac43 \to \frac32$ | $\frac73$, $\frac73$ |
| $S_3$ | $\frac76 \to \frac{16}{15}$ | $(\frac13, \frac12, \frac12) \to (\frac13, \frac12, \frac35)$ | $\frac56 \to \frac{14}{15}$ | $\frac12 \to \frac35$ | $\frac12 \to \frac25$ | $\frac23 \to \frac7{15}$ | $7 \to 5$ | $\frac32 \to \frac32$ | $\frac73$, $\frac{13}6$ |
| $U$ (2 branches) | $\frac{13}{10} \to \frac{16}{15}$ | $(\frac15, \frac16, \frac12) \to (\frac13, \frac16, \frac35)$ | $\frac7{10} \to \frac{14}{15}$ | $\frac8{15} \to \frac{23}{30}$ | $\frac12 \to \frac25$ | $\frac45 \to \frac7{15}$ | $9 \to 7$ | $\frac56 \to \frac32$ | $\frac73$, $\frac73$ |
| $U$ (2 branches) | $\frac{13}{10} \to \frac{16}{15}$ | $(\frac15, \frac16, \frac12) \to (\frac13, \frac16, \frac35)$ | $\frac7{10} \to \frac{14}{15}$ | $\frac8{15} \to \frac{23}{30}$ | $\frac12 \to \frac25$ | $\frac45 \to \frac7{15}$ | $9 \to 18$ | $\frac56 \to \frac32$ | $\frac73$, $\frac{13}6$ |

Over the 12 branches, the 23 candidates behave as follows. The candidates $\omega$, $\kappa$ and $\omega - L_{\max}$ go down on all 12. The exponent $\operatorname{ord}_{x_0} a_2$ goes down on 10, and it goes up from $9$ to $18$ on the two branches of $U$ with the second rise at depth 9. The candidate $\omega + L_{\max}$ goes down on 10 and stays the same on 2 ($S_3$). The candidate $\omega + \mathrm{cap}$ goes down on 6 and stays the same on 6 ($S_3$ and $U$). The candidates $\delta$, $\mu_1$, $|E|$, the number of monomials on the face, the denominator of $\delta$, $\operatorname{ord}_{x_0} a_6 / 6$ and $\delta(\mathbb 1_{02})$ stay the same. The candidates $\mu_2$, $L$, $L_{\max}$, $\mathrm{cap}$, the denominator of $\omega$, $\omega$ times its denominator and $\operatorname{ord}_{x_2} a_6 / 6$ go up. The candidates $\mu_0$ and $\delta(\mathbb 1_{01})$ go up on 10 and stay the same on 2. The candidate $\delta(\mathbb 1_{12})$ stays the same on 6 and goes up on 6. So only $\omega$, $\kappa$ and $\omega - L_{\max}$ pass T2. At $\delta = 2$ the last two are $1 - L_{\max}$ and $\omega - L_{\max}$, and they pass because $L_{\max}$ goes up from $\frac12$ to $\frac35$.

On each of the 12 branches, the first four steps from the first rise start are the same. The rise goes to $N = (\delta, \mu_0, \mu_2, \omega, E) = (\frac73, 1, 0, \frac43, \{0\})$ in the chart of $x_0$ at $\lambda = (0, 0, 1)$. The divisorial step along $x_0$ goes to $N_0 = (\frac43, 0, 0, \frac43, \{0\})$. The origin of the chart of $x_0$ is $N_1 = (\frac85, \frac13, 0, \frac{19}{15}, \{0\})$. The origin of the chart of $x_2$ is $\xi_2 = (2, \frac13, \frac35, \frac{16}{15}, \{0, 2\})$. Here $\mu_1 = \frac12$, except in $U$, where $\mu_1 = \frac16$. On $W_7$ these are the points $N$, $N_0$, $N_1$ and $N_2$ of Theorem 3.44.6. The second rise starts at $\xi_2$, except on two branches of $U$. On these two branches the path goes on from $\xi_2$ with $\omega = \frac{16}{15}$, through $\delta = \frac83, \frac53, \frac73, 3$ and a divisorial step, back to the slope data of $\xi_2$. The second rise starts there, at depth 9.

**Proposition 3.56.10 (the climb pieces).** [C] A *piece* is a part $\xi \to \eta \to \eta'' \to \zeta_1 \to \dots \to \zeta_n = \xi_2$ of a path in a tree, with these properties: $\xi \to \eta$ is a point rise from $\delta = 2$ to $\delta' > 2$, the first or the second rise on the path; $\eta \to \eta''$ is divisorial; the later steps blow up the closed point and have $\delta < 2$ before $\xi_2$; and $\xi_2$ is the first point with $\delta = 2$. A piece needs no second rise, so the trees with one rise on each branch also have pieces. The test checks (1), (2) and (4) of Proposition 3.56.5 on the pieces with (H2), and the case $n = 2$ of (2) with equality. The table has the number of pieces, the number with (H2), the values of $n$ (value: number), the number of pieces with equality in the case $n = 2$ of (2), and the number of failed inequalities.

| germ | ties | pieces | with (H2) | $n$ | equality | failures |
|---|---|---|---|---|---|---|
| $W_7$ | rule | $4$ | $4$ | $2$: $4$ | $4$ | $0$ |
| $W_7$ | all | $4$ | $4$ | $2$: $4$ | $4$ | $0$ |
| $V$ | rule | $3$ | $2$ | $2$: $2$, $3$: $1$ | $2$ | $0$ |
| $V$ | all | $3$ | $2$ | $2$: $2$, $3$: $1$ | $2$ | $0$ |
| $Q_1 + P z$ | rule | $4$ | $4$ | $2$: $4$ | $4$ | $0$ |
| $Q_1 + P z$ | all | $4$ | $4$ | $2$: $4$ | $4$ | $0$ |
| $S_3$ | rule | $4$ | $4$ | $2$: $4$ | $4$ | $0$ |
| $S_3$ | all | $4$ | $4$ | $2$: $4$ | $4$ | $0$ |
| $W_8$ | rule | $6$ | $6$ | $2$: $6$ | $6$ | $0$ |
| $W_8$ | all | $6$ | $6$ | $2$: $6$ | $6$ | $0$ |
| $W_9$ | rule | $8$ | $8$ | $2$: $8$ | $8$ | $0$ |
| $W_9$ | all | $8$ | $8$ | $2$: $8$ | $8$ | $0$ |
| $W_{11}$ | rule | $15$ | $12$ | $2$: $12$, $3$: $3$ | $12$ | $0$ |
| $U$ | rule | $2$ | $2$ | $2$: $2$ | $2$ | $0$ |
| $U$ | all | $2$ | $2$ | $2$: $2$ | $2$ | $0$ |

No inequality of Proposition 3.56.5 fails on a piece where it applies. Every piece has $\delta' = \frac73$, so part (1) is far from sharp there. Every piece with (H2) has $n = 2$ and the charts $(0, 2)$. It has equality in Lemma 3.56.4 and in the case $n = 2$ of Proposition 3.56.5 (2), that is, $\omega(\xi_2) = 5 - \delta' - \delta(\zeta_1)$. The values are $\delta(\zeta_1) = \frac32$ with $\omega(\xi_2) = \frac76$, and $\delta(\zeta_1) = \frac85$ with $\omega(\xi_2) = \frac{16}{15}$. In the trees of the table other than $W_{11}$, all pieces but one have $n = 2$. The one other piece is in $V$, after the rise from $\frac{16}{15}$. It has the charts $(0, 0, 2)$, so it uses the chart of $x_0$ twice and (H2) fails, and it ends at $\omega = 1$. In $W_{11}$, three pieces have $n = 3$ and the charts $(0, 0, 0)$, so (H2) fails. They end at $\delta = 2$ with $\omega = \frac65$ and $E = \{0\}$.

The table counts only the climbs by point steps that end at $\delta = 2$. The trees have other climbs after a point rise from $\delta = 2$. The trees with ties: rule have climbs with a curve step: 2 in $W_8$, 1 in $W_9$, 2 in $U$ and 5 in $W_{11}$. The tree of $U$ with ties: all also has 2 of them. All of these climbs come after a rise from $\omega = \frac{13}{10}$ or $\frac76$. They end at $\delta = 2$ with $\omega = \frac2{15}$ ($W_8$), $\frac16$ ($W_9$, $W_{11}$) or $\frac3{10}$ ($U$) and $E = \{0, 1, 2\}$, or at $\delta = \frac{11}5$ or $\frac83$. In $W_8$, $W_9$ and $W_{11}$ each step of these climbs goes to the origin of a chart, the curve steps included. Also $W_9$ and $W_{11}$ each have one climb by point steps to $\delta = \frac{13}5$. The climbs after the rises to $\delta' = \frac{13}6$ all fall to $\delta \le 1$. No inequality of Proposition 3.56.5 that applies fails on these climbs, and none of them ends at a rise start. So (H1) fails on some computed climbs, but on no branch with two rises.

**Proposition 3.56.11 (the climb-back test).** [C] This is test T3 for $\omega$. After a rise on a path, take each later point that could start a rise, and compare its $\omega$ with $\omega$ at the last rise start on the path. The table counts these points with a lower, an equal and a higher value. The last column counts the points among them that start a rise.

| germ | ties | lower | equal | higher | rising (lower/equal/higher) |
|---|---|---|---|---|---|
| $W_7$ | rule | $4$ | $2$ | $0$ | $1/0/0$ |
| $W_7$ | all | $4$ | $2$ | $0$ | $1/0/0$ |
| $V$ | rule | $6$ | $0$ | $1$ | $1/0/0$ |
| $V$ | all | $7$ | $0$ | $1$ | $1/0/0$ |
| $Q_1 + P z$ | rule | $4$ | $2$ | $0$ | $1/0/0$ |
| $Q_1 + P z$ | all | $4$ | $2$ | $0$ | $1/0/0$ |
| $S_3$ | rule | $3$ | $3$ | $0$ | $1/0/0$ |
| $S_3$ | all | $3$ | $3$ | $0$ | $1/0/0$ |
| $W_8$ | rule | $15$ | $4$ | $0$ | $0/0/0$ |
| $W_8$ | all | $15$ | $4$ | $0$ | $0/0/0$ |
| $W_9$ | rule | $32$ | $6$ | $0$ | $0/0/0$ |
| $W_9$ | all | $63$ | $6$ | $0$ | $0/0/0$ |
| $W_{11}$ | rule | $73$ | $10$ | $0$ | $0/0/0$ |
| $U$ | rule | $21$ | $0$ | $1$ | $2/0/0$ |
| $U$ | all | $24$ | $0$ | $1$ | $2/0/0$ |

The "equal" points have the slope data $(\delta, \mu, \omega, E) = (2, (\frac13, \frac12, \frac12), \frac76, \{0, 2\})$. They come after a rise from a point with the same slope data, as in Example 3.42.9. They differ in $\operatorname{ord}_{x_0} a_2$, which takes the values $4$ to $8$ in $W_{11}$. The "higher" points are the point $R$ of $V$ (Theorem 3.51.13) and its analogue in $U$, at depth 8, after the second rise. They have $\delta = 2$, $\omega = \frac76 > \frac{16}{15}$, $E = \{0, 2\}$, $\mu = (\frac13, \frac12, \frac12)$ in $V$ and $\mu = (\frac13, \frac16, \frac12)$ in $U$. So they have $\kappa = \frac12 > \frac25$ and $\omega - L_{\max} = \frac23 > \frac7{15}$. No "equal" or "higher" point starts a rise, and each point that starts a rise is "lower". So Direction B holds on the data. But the three candidates that pass T2, namely $\omega$, $\kappa$ and $\omega - L_{\max}$, fail T3. The climb gives them back fully at some points, and these points do not rise. So the weak form of Direction B is false on the data. This weak form says: after a rise, no later point that could start a rise has $\omega$ at least the value at the last rise start. For $R$, Section 3.51 gives the reason why no point over $R$ rises: extra initial monomials block a rise (Lemma 3.51.12 and Proposition 3.51.14). This reason is in the germ, not in its slope data.

**Remark 3.56.12 (the inequalities are sharp).** [C] In Proposition 3.56.10, equality holds in Lemma 3.56.4 at the end $\xi_2$ of each piece with (H2). In $V$ and $U$ there is a piece from $\omega(\xi) = \frac{16}{15}$ to $\omega(\xi_2) = \frac76$, with $\xi_2 = R$ in $V$. It has $E_0 = \emptyset$, and $\frac{16}{15} + \frac76 = \frac{67}{30} < \frac52$. So its numbers satisfy the inequality of Proposition 3.56.5 (4), but $\omega(\xi_2) > \omega(\xi)$. So when $\omega(\xi) < \frac54$, the inequality $\omega(\xi_2) < \omega(\xi)$ does not follow from Lemma 3.56.4, (F6) and (F7). The point $R$ has the same slope data as the loop starts of $W$ that rise (Section 3.51), and $R$ does not rise. With Remark 3.42.10 this gives the conclusion: a proof of Direction B, or of any bound on the rises, must use an invariant of the germ that is finer than its slope data. The shadow test of Proposition 3.44.4 uses more of the germ, but it is not an invariant that each rise uses up (Remark 3.44.15).

### Where Direction B stands

Direction B is Question 3.51.16: along every branch of Rule 61.9', does the value of $\omega$ at the start of a rise decrease strictly from one rise to the next? This section does not answer it. It adds the following evidence.

- [P] Proposition 3.56.5 proves the decrease for one pair of rises, when the first rise is a point rise from $\delta = 2$, the climb satisfies (H1) and (H2), $\delta(\xi_2) = 2$, and $\omega \ge \frac54$ at the first start. When $\omega < \frac54$, it gives only $\omega(\xi_2) \le \frac32 - 2^{-n}$.
- [P] If the answer is yes on a branch, then the branch has at most $B\,\omega_1$ rises (Proposition 3.56.7). For $p = 3$ this is the bound $60\,\omega_1$ stated after Question 3.51.16.
- [C] The decrease holds on the 12 computed branches with two rises: $\frac{13}{10} \to \frac{16}{15}$ on 10 branches, and $\frac76 \to \frac{16}{15}$ on the two branches of $S_3$ (Proposition 3.56.9 (4)). On the 10 branches with $\omega = \frac{13}{10}$ at the first start, it follows from Proposition 3.56.5 and the computed shape of the climb (Corollary 3.56.6).
- [C] Of the 23 candidates, only $\omega$, $\kappa$ and $\omega - L_{\max}$ pass T2, and all three fail T3 (Propositions 3.56.9 and 3.56.11).
- [C] The inequalities from the slope data are sharp on the data, so a proof must use more of the germ (Remark 3.56.12).

Remark 3.44.15 keeps the question of Remark 3.30.21 open and says that a bound on the number of rises needs a new idea. This section adds two things to that remark: the conditional bound of Proposition 3.56.7, and the negative result of test T3 in Proposition 3.56.11.

### The place on the map

The section belongs to the track M2 of Section 2.5, as Section 3.51 does. The main statement of the track is Conjecture 4.4.6 of Volume 7 (node SG0000009T), which is open. The open entry of the track is the bound on the rises of Remark 3.30.21. The section adds bounds on every branch [P], an inequality for the climb under hypotheses [P], a conditional bound [P], and computations [C]. It uses the termination at $\omega = 0$, Theorem 4.4.13 of Volume 7 (node SG0000009R), at the points with $\omega = 0$. Theorem 4.5.21 of Volume 7 (node SG000000CR) says that a toric branch with any boundary is finite, and Proposition 3.56.3 (1) adds that it has no rise. The new statements of this section have no nodes yet.

### What is open

1. A bound on the number of rises on a branch [O], also under the cap $\delta < 3$. Under this cap, Proposition 3.56.1 and (F10) give the shape of each climb, and Proposition 3.56.5 bounds one pair of rise starts. But the slope data do not exclude a chain with $\omega = \frac76$ at each start. So Remark 3.30.21 stays open. Section 3.63 shows that every rise except the last one has $\delta(\xi') > \delta(\xi)$, and that under the cap $\delta \le 2$ a branch has at most one rise (Theorem 3.63.6).
2. Question 3.51.16 in general [O]. It is [C] on the computed branches, and [P] only in the case of Proposition 3.56.5 with $\omega(\xi) \ge \frac54$.
3. Under the cap $\delta \le 2$, a chain of curve rises with $l, m \in E$ (Proposition 3.56.2 (3)) [O]. No curve rise is known (Remark 3.42.12). Section 3.63 closes this item (Corollaries 3.63.4 and 3.63.5).
4. The hypotheses (H1) and (H2) of Proposition 3.56.5 are not proved [O]. A climb step can be a curve step: this occurs in the trees of $W_8$, $W_9$, $U$ and $W_{11}$, but not on a branch with two rises (Proposition 3.56.10). The second point step can also leave the boundary component of the first, as in the piece of $V$ without (H2). Then Lemma 3.56.4 gives less.
5. The behaviour of $\kappa$ at the rises (Proposition 3.56.8 (2)) [O].
6. Rise starts with $\delta \ge 3$. No computed tree has one, and Proposition 3.56.5 does not cover them.
7. The computations have limits. The tree of $W_{11}$ with ties: all was not computed. Note 116a did not compute the shadows at the "equal" and "higher" points of Proposition 3.56.11. All programs use the library of research note 114a for the preparation and the rule, so the trees have one implementation of Rule 61.9'. Research note 114a compared this library with the program of note 114. All points are rational, and all trees use the coordinates of the charts.

### Status

The results are new in research note 116, the task R2 of tamnd/singularity#362. Before this section was written, research note 116a, the task R4 of tamnd/singularity#362, checked note 116 line by line. It wrote its own program from the definitions. It did not import or run the programs of note 116, and it compared the outputs only at the end. It found the proofs correct, and it reproduced every computed number of note 116 that it checked. The numbered results 116.1 to 116.12 of note 116 are the results 3.56.1 to 3.56.12 here, in the same order. The check gave twelve fixes, which this section applies. (1) Proposition 3.56.10 counts only the climbs by point steps that end at $\delta = 2$. It lists the other climbs of the trees, with the curve steps in $W_8$, $W_9$, $U$ and $W_{11}$ and the three climbs with $n = 3$ in $W_{11}$, and it has the row of $W_{11}$. The statement that all pieces but one have $n = 2$ is made for the trees other than $W_{11}$. Item 4 of the open list says that a climb step can be a curve step, but not on a branch with two rises. (2) The germ $W_7$ is named as the germ $W$ of Theorem 3.44.6, and its branches with two rises are the branch of that theorem with $\lambda' = 1$ and $\lambda' = 2$ (the worked example and Corollary 3.56.6). Proposition 3.56.9 (1) compares the tree with Proposition 3.44.14 (1). Remark 3.56.12 cites Remark 3.42.10 and the shadow test of Proposition 3.44.4, and the open status cites Remarks 3.44.15 and 3.30.21. (3) The proof of Proposition 3.56.5 shows that $\delta(\xi_2) = 2$ if the second rise starts at $\xi_2$, with $\delta(\xi_2) \le 2\,\delta(\zeta_{n-1}) - 1 < 3$ from (F6). (4) The proofs of Propositions 3.56.1 and 3.56.5 say where $\omega > 0$ comes from, so that Theorem 3.42.4 applies: (F1) at a rise start, and Theorem 4.4.13 of Volume 7 on the climb. (5) The text after Proposition 3.56.5 says that (H1) only excludes curve steps, since a divisorial step cannot occur on the climb. (6) Proposition 3.56.5 lets the second rise start at $\xi_2$ or later, takes $\xi_2$ as the first point after $\eta''$ with $\delta \ge 2$, assumes $\delta(\xi_2) = 2$, and bounds $\omega$ at the next rise start by $\omega(\xi_2)$. (7) The statement that $\kappa$ fails T1 only at the origins of charts is marked [C], and it rests on Proposition 3.56.8 (2). (8) The tree of $U$ with ties: all is complete, with 1396 nodes. Its rows are in Propositions 3.56.9, 3.56.10 and 3.56.11, the row of $S_3$ with ties: all is in Proposition 3.56.10, and Proposition 3.56.8 (2) counts 62 rises and 12670 steps to a chart origin with $\kappa$ up. (9) Proposition 3.56.3 has only the parts (1) and (2). The reason why $|E|$ is not a budget is computed: $E = \{0, 2\}$ at every computed rise start, and $|E|$ goes up at 2100 steps to a chart origin. (10) Lemma 3.56.4 does not assume $a \ne b$. It proves $a \ne b$ from $a \in E_0^{(n-1)}$. In Proposition 3.56.5, the condition $a \ne b$ of (H2) only excludes $n = 1$. (11) Corollary 3.38.5 assumes $\omega > 0$, so (F9) and the proof of Proposition 3.56.3 cite Theorem 4.4.13 of Volume 7 for the case $\omega = 0$. (12) The text after the T2 table in Proposition 3.56.9 (4) covers all 23 candidates, with $\mathrm{cap}$ and $\delta(\mathbb 1_{12})$. Following the list of what the handbook needs in note 116a, Propositions 3.56.1 and 3.56.2 are stated as in note 116, Proposition 3.56.2 (3) is the partial bound for $\delta \le 2$ and its open case is item 3 of the open list, Lemma 3.56.4 and Proposition 3.56.5 keep (H1) and (H2) as hypotheses, Proposition 3.56.7 is the conditional bound with $B = 60$ for $p = 3$, and the computations are marked [C]. The section on Direction B points to Remark 3.44.15. The check did not compute the tree of $W_{11}$ with ties: all or the shadows, and it used the same library for the rule as note 116. An outside expert has not yet read the result. Remark 3.30.21 stays open.

### Notes and references

The results are in research notes 116 and 116a, which continue Sections 3.38, 3.40, 3.42, 3.44 and 3.51, Volume 7, Sections 4.4 and 4.5, and research notes 114 and 114a. The slopes $\delta$ and $\mu_k$ are slopes of the characteristic polyhedron of Hironaka, computed for monomial weights, and the solvable vertices are those that the preparation removes.

- [Hir67] H. Hironaka, Characteristic polyhedra of singularities, J. Math. Kyoto Univ. 7 (1967), 251-293. The polyhedron and its vertices, and the solvable vertices that the preparation removes.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535. The use of the characteristic polyhedron for the invariants in dimension 3.

We do not know a published source for the candidates, the tests, the two-chart bound or the climb inequality.
