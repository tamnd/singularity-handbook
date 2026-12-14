---
title: Patching systems and the eight hypotheses
nodes: [SG0V101001, SG0V101002, SG0V101003, SG0V101004, SG0V101005, SG0V101006, SG0V101007, SG0V101008, SG0V101009]
sources: [Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Patching systems and the eight hypotheses

The route in this section follows the anonymous Lean proof posted by Bhatt and Kollár [Anon26].

Chapter 9 ended with a description of what a blowup achieves at a point of the link: it controls an ideal there, and control is closed under products, sums and powers, it is transitive, and it is stable under log refinement. The patching problem is to produce one ideal that controls a given ideal at every point of the compact link, starting from ideals that do so near each point. Gluing ideals is not like gluing functions. Control is not linear in the ideal, a blowup does not restrict to an open subset of the link, and the set where a blowup controls an ideal is in general closed rather than open (Section 9.4). This section isolates the structure that survives these difficulties: a compact space, a lattice of real functions that play the role of the functions $\log|J|$, a set of models with a visibility relation, and families of such data over cubes of auxiliary variables, which play the role of homotopies. The section ends with eight hypotheses on such a structure. Section 10.2 states the theorem that they imply, and Chapter 11 studies them for the link of a frame, where several of them are parts of the open Statement P.

### Variables and patching systems

The proof of the patching theorem works with families of models parametrized by cubes. A family over a cube is a model on a bigger space, the product of the link with the cube, and we need a supply of coordinates for such cubes. Two kinds of coordinates occur: cube coordinates, which parametrize the boxes of the induction and range over $[-1, 0]$, and auxiliary coordinates, which are created by the local hypotheses and may range over longer intervals.

**Definition 10.1.1 (variables).** The set of *variables* is $V = \mathbb N \sqcup (\mathbb N \times \mathbb N)$. Elements $l \in \mathbb N$ are *cube variables*, with bound $N_l = 1$. Elements $(j, e) \in \mathbb N \times \mathbb N$ are *auxiliary variables*, with bound $N_{(j,e)} = e + 1$. For $i \in \mathbb N$ we write $[i] = \{0, 1, \dots, i - 1\}$, a set of cube variables.

Node: SG0V101001 · Lean: `Singularity.Patching.Var`

The coordinate of a variable $v$ will take values in $[-N_v, 0]$. Every bound is a positive integer, and for every $e$ there are infinitely many auxiliary variables with bound $e + 1$, so a hypothesis can always ask for a fresh variable with a prescribed bound. The set $[0]$ is empty.

**Definition 10.1.2 (patching system).** A *patching system* $\mathcal G$ consists of the following data, for all finite sets $R \subseteq S \subseteq T$ of variables.

- (D1) A compact Hausdorff space $L_S$, and continuous maps $p_{ST} : L_T \to L_S$ with $p_{SS} = \mathrm{id}$ and $p_{RS}\,p_{ST} = p_{RT}$.
- (D2) A set $\Phi_S$ of continuous functions $L_S \to \mathbb R_{\le 0}$, the *log functions*. It contains the constants $0$ and $-1$; it is closed under sums, under maxima of two functions, under multiplication by positive rationals and under pullback $p_{ST}^* : \Phi_S \to \Phi_T$; and for each $v \in S$ it contains a *coordinate* $\ell_v$, with values in $[-N_v, 0]$ and with $p_{ST}^*\ell_v = \ell_v$.
- (D3) A nonempty set $M_S$ of *models*; restriction maps $M_S \to M_T$, written $s \mapsto s|_T$, of which no functoriality is assumed; a log function $\lambda_s \in \Phi_S$ for each model $s$, with $\lambda_{s|_T} = p_{ST}^*\lambda_s$; and for $s \in M_S$ and $\lambda \in \Phi_S$ a subset $\mathrm{Vis}_s(\lambda) \subseteq L_S$. We say that $s$ *sees* $\lambda$ at $z$ if $z \in \mathrm{Vis}_s(\lambda)$.
- (D4) A relation $\rho(t, W; z)$ between models $t, W \in M_S$ and points $z \in L_S$, the *radius relation*.

These data satisfy the following *visibility axioms*, for all $s, t \in M_S$, $\lambda, \mu, \alpha, \beta \in \Phi_S$ and $q \in \mathbb Q_{>0}$.

- (V1) $\mathrm{Vis}_s(\lambda) \subseteq \mathrm{Vis}_s(0)$, and $\mathrm{Vis}_s(0) \subseteq \mathrm{Vis}_s(\lambda_s) \cap \mathrm{Vis}_s(-1) \cap \bigcap_{v \in S}\mathrm{Vis}_s(\ell_v)$.
- (V2) $\mathrm{Vis}_s(\lambda + \mu) = \mathrm{Vis}_s(\lambda) \cap \mathrm{Vis}_s(\mu)$, $\mathrm{Vis}_s(q\lambda) = \mathrm{Vis}_s(\lambda)$, and $\mathrm{Vis}_s(\lambda) \cap \mathrm{Vis}_s(\mu) \subseteq \mathrm{Vis}_s(\max(\lambda, \mu))$.
- (V3) $\mathrm{Vis}_t(\lambda_s) \cap \mathrm{Vis}_s(\lambda) \subseteq \mathrm{Vis}_t(\lambda)$.
- (V4) (locality) If $z \in \mathrm{Vis}_s(\alpha) \cap \mathrm{Vis}_s(\beta) \cap \mathrm{Vis}_s(\lambda)$, and $\lambda = \mu$ on the level set $\{z' : (\alpha - \beta)(z') = (\alpha - \beta)(z)\}$, then $z \in \mathrm{Vis}_s(\mu)$.
- (V5) $p_{ST}^{-1}\mathrm{Vis}_s(\lambda) \subseteq \mathrm{Vis}_{s|_T}(p_{ST}^*\lambda)$.

Node: SG0V101002 · Lean: `Singularity.Patching.PatchingSystem`

The set $\mathrm{Val}(s) = \mathrm{Vis}_s(0)$ is the *valid locus* of $s$. A superscript $\circ$ denotes interiors: $\mathrm{Vis}^\circ_s(\lambda)$ is the interior of $\mathrm{Vis}_s(\lambda)$ in $L_S$, and $\mathrm{Val}^\circ(s)$ is the interior of $\mathrm{Val}(s)$. No axiom concerns the radius relation $\rho$. It is produced by one hypothesis (P4) and consumed by another (P5), and it serves only to pass information between them. We write $L_i = L_{[i]}$, $M_i = M_{[i]}$ and $p : L_T \to L_\emptyset$ for the projection when $T$ is clear from the context; for a model $s \in M_S$ and $T \supseteq S$ we often write $s|$ for $s|_T$.

The motivating example is the link of a frame, which Section 11.3 treats. There $L_\emptyset$ is the normalized link, $\Phi_\emptyset$ is the set of positive rational multiples of the functions $w \mapsto \log|J|_w$ for stable ideals $J$, a model is a stable ideal $I$, standing for the normalized blowup of $I$, with $\lambda_I = \log|I|$, and $\mathrm{Vis}_I(\log|J|)$ is the set of points at which $I$ controls $J$ (Definition 9.2.3). Axiom (V1) is Proposition 9.2.5(5), (V2) is Proposition 9.2.5(1) to (3) together with Proposition 9.4.5, and (V3) is the transitivity of control, Proposition 9.3.7. The constant $-1$ is $\log|\pi|$. The spaces $L_S$ for $S \ne \emptyset$ are links of the cube frames of Definition 11.1.7, frames with more variables, and Section 11.3 makes them into a patching system.

The simplest example is the *trivial system*. Let $L_S = \prod_{v \in S}[-N_v, 0]$, with the projections as the maps $p_{ST}$ (so $L_\emptyset$ is a point), let $\Phi_S$ be the smallest set of functions that contains $0$, $-1$ and the coordinate functions $\ell_v$ and is closed under the operations of (D2), let $M_S = \{*\}$ with $*|_T = *$ and $\lambda_* = 0$, let $\mathrm{Vis}_*(\lambda) = L_S$ for every $\lambda$, and let $\rho$ be always true. Every axiom holds, because every visible set is the whole space.

Visibility must not depend on the size of a log function, only on its shape, and this is what (V2) says. For a non-example, add to the trivial system a second model $t$ with $t|_T = t$, $\lambda_t = 0$ and $\mathrm{Vis}_t(\mu) = \{z : \mu(z) \ge -1/2\}$. Then $\mathrm{Val}(t) = \mathrm{Vis}_t(0) = L_S$ but $\mathrm{Vis}_t(-1) = \emptyset$, so (V1) fails, and (V2) fails as well, since $\mathrm{Vis}_t(-1/2) = L_S$ while $\mathrm{Vis}_t(2 \cdot (-1/2)) = \emptyset$.

### Matching

Two models agree at a point when each sees the log function of the other there. For blowups of ideals this says that each ideal is controlled by the other, which for normalized blowups means that the two blowups coincide above a neighbourhood of the centre of the point. Agreement is the relation along which models are glued.

**Lemma 10.1.3 (matching).** For $s, t \in M_S$ put $\mathrm{Mt}(s, t) = \mathrm{Vis}_s(\lambda_t) \cap \mathrm{Vis}_t(\lambda_s)$, and say that $s$ and $t$ *match* at $z$, written $s \approx_z t$, if $z \in \mathrm{Mt}(s, t)$. Let $r, s, t \in M_S$ and $\lambda \in \Phi_S$.

1. $\mathrm{Mt}(s, s) = \mathrm{Val}(s)$ and $\mathrm{Mt}(s, t) = \mathrm{Mt}(t, s) \subseteq \mathrm{Val}(s) \cap \mathrm{Val}(t)$.
2. Matching is transitive, and models that match see the same log functions: the inclusions (10.1) below hold.
3. The inclusions of (1) and (2) hold for interiors: $\mathrm{Mt}^\circ(s, t) \subseteq \mathrm{Val}^\circ(s)$, $\mathrm{Mt}^\circ(r, s) \cap \mathrm{Mt}^\circ(s, t) \subseteq \mathrm{Mt}^\circ(r, t)$ and $\mathrm{Mt}^\circ(s, t) \cap \mathrm{Vis}^\circ_t(\lambda) \subseteq \mathrm{Vis}^\circ_s(\lambda)$.
4. For $T \supseteq S$, $p_{ST}^{-1}\mathrm{Mt}(s, t) \subseteq \mathrm{Mt}(s|_T, t|_T)$ and $p_{ST}^{-1}\mathrm{Mt}^\circ(s, t) \subseteq \mathrm{Mt}^\circ(s|_T, t|_T)$.
5. If $\lambda_s = \lambda_t$, then $\mathrm{Val}(s) \cap \mathrm{Val}(t) \subseteq \mathrm{Mt}(s, t)$. In particular, for $S \subseteq T \subseteq T'$, the models $s|_{T'}$ and $(s|_T)|_{T'}$ match on $p_{ST'}^{-1}\mathrm{Val}(s)$, and $s|_S$ matches $s$ on $\mathrm{Val}(s)$.

$$\mathrm{Mt}(r, s) \cap \mathrm{Mt}(s, t) \subseteq \mathrm{Mt}(r, t), \qquad \mathrm{Mt}(s, t) \cap \mathrm{Vis}_t(\lambda) \subseteq \mathrm{Vis}_s(\lambda). \tag{10.1}$$

Node: SG0V101003 · Lean: `Singularity.Patching.PatchingSystem.mt_trans`

Lean: the other parts are `Singularity.Patching.PatchingSystem.mt_self`, `Singularity.Patching.PatchingSystem.mt_comm`, `Singularity.Patching.PatchingSystem.mt_subset_val_left`, `Singularity.Patching.PatchingSystem.mt_subset_val_right`, `Singularity.Patching.PatchingSystem.vis_of_mt`, `Singularity.Patching.PatchingSystem.interior_mt_self`, `Singularity.Patching.PatchingSystem.mem_interior_mt_symm`, `Singularity.Patching.PatchingSystem.interior_mt_subset_val_left`, `Singularity.Patching.PatchingSystem.interior_mt_subset_val_right`, `Singularity.Patching.PatchingSystem.interior_mt_trans`, `Singularity.Patching.PatchingSystem.interior_vis_of_mt`, `Singularity.Patching.PatchingSystem.preimage_mt_subset`, `Singularity.Patching.PatchingSystem.mem_mt_of_logFn_eq` and `Singularity.Patching.PatchingSystem.mem_mt_res_res`.

Item 5 is how the proof copes with the absence of functoriality: restricting in two steps and restricting at once give models that need not be equal, but they match wherever the original model was valid.

*Proof.* (1) By (V1), $\mathrm{Vis}_s(\lambda_s) \subseteq \mathrm{Val}(s) \subseteq \mathrm{Vis}_s(\lambda_s)$, so $\mathrm{Mt}(s, s) = \mathrm{Vis}_s(\lambda_s) = \mathrm{Val}(s)$. The definition of $\mathrm{Mt}$ is symmetric in $s$ and $t$, and $\mathrm{Vis}_s(\lambda_t) \subseteq \mathrm{Val}(s)$, $\mathrm{Vis}_t(\lambda_s) \subseteq \mathrm{Val}(t)$ by (V1).

(2) Axiom (V3) with the pair $(r, s)$ and the log function $\lambda_t$ gives $\mathrm{Vis}_r(\lambda_s) \cap \mathrm{Vis}_s(\lambda_t) \subseteq \mathrm{Vis}_r(\lambda_t)$, and (V3) with the pair $(t, s)$ and $\lambda_r$ gives $\mathrm{Vis}_t(\lambda_s) \cap \mathrm{Vis}_s(\lambda_r) \subseteq \mathrm{Vis}_t(\lambda_r)$. A point of $\mathrm{Mt}(r, s) \cap \mathrm{Mt}(s, t)$ lies in all four sets on the left, hence in $\mathrm{Vis}_r(\lambda_t) \cap \mathrm{Vis}_t(\lambda_r) = \mathrm{Mt}(r, t)$. Axiom (V3) with the pair $(s, t)$ and $\lambda$ gives $\mathrm{Vis}_s(\lambda_t) \cap \mathrm{Vis}_t(\lambda) \subseteq \mathrm{Vis}_s(\lambda)$, and $\mathrm{Mt}(s, t) \subseteq \mathrm{Vis}_s(\lambda_t)$.

(3) The interior of an intersection of two sets is the intersection of the interiors, and taking interiors preserves inclusions. Apply this to the inclusions of (1) and (2).

(4) By (V5) and (D3), $p_{ST}^{-1}\mathrm{Vis}_s(\lambda_t) \subseteq \mathrm{Vis}_{s|_T}(p_{ST}^*\lambda_t) = \mathrm{Vis}_{s|_T}(\lambda_{t|_T})$, and symmetrically, so $p_{ST}^{-1}\mathrm{Mt}(s, t) \subseteq \mathrm{Mt}(s|_T, t|_T)$. Since $p_{ST}$ is continuous, $p_{ST}^{-1}\mathrm{Mt}^\circ(s, t)$ is an open subset of $\mathrm{Mt}(s|_T, t|_T)$, hence of its interior.

(5) By (V1), $\mathrm{Val}(s) \subseteq \mathrm{Vis}_s(\lambda_s) = \mathrm{Vis}_s(\lambda_t)$ and $\mathrm{Val}(t) \subseteq \mathrm{Vis}_t(\lambda_t) = \mathrm{Vis}_t(\lambda_s)$, which gives the first claim. For the second, both $s|_{T'}$ and $(s|_T)|_{T'}$ have log function $p_{ST'}^*\lambda_s = p_{TT'}^*p_{ST}^*\lambda_s$ by (D1) and (D3). By (V5) applied to $\lambda = 0$, $p_{ST'}^{-1}\mathrm{Val}(s) \subseteq \mathrm{Val}(s|_{T'})$, and $p_{ST'}^{-1}\mathrm{Val}(s) = p_{TT'}^{-1}p_{ST}^{-1}\mathrm{Val}(s) \subseteq p_{TT'}^{-1}\mathrm{Val}(s|_T) \subseteq \mathrm{Val}((s|_T)|_{T'})$. The first claim applies. For the last claim apply the first to $s|_S$ and $s$: $\lambda_{s|_S} = p_{SS}^*\lambda_s = \lambda_s$, and $\mathrm{Val}(s) \subseteq \mathrm{Val}(s|_S)$ by (V5). $\square$

We use (10.1) constantly, usually without comment, in the form: if $r \approx s$ and $s \approx t$ at a point then $r \approx t$ there, and if $s \approx t$ at a point where $t$ sees $\lambda$ then $s$ sees $\lambda$ there. In the trivial system $\mathrm{Mt}(*, *) = L_S$. In the non-example above with the second model $t$, $\mathrm{Mt}(*, t) = \mathrm{Vis}_*(0) \cap \mathrm{Vis}_t(0) = L_S$, yet $*$ sees $-1$ everywhere and $t$ nowhere: (10.1) fails, and so does (V3), with the pair $(t, *)$ and the log function $-1$.

### PL functions

A level set of a single log function is too coarse a place to glue. The proof glues along level sets of differences of log functions, which for a frame are functions such as $\log|a| - \log|b|$, the logarithm of a quotient. These differences carry their presentation with them, because a model may see a difference without seeing the two terms, and the proof needs the terms.

**Definition 10.1.4 (PL functions).** A *PL function* on $L_S$ is a pair $(\alpha, \beta)$ of log functions $\alpha, \beta \in \Phi_S$, written $\psi = \alpha - \beta$ and identified with this function of $z \in L_S$ whenever only its values matter. A model $s \in M_S$ *sees* $\psi$ at $z$ if it sees both $\alpha$ and $\beta$ at $z$. The set of PL functions is $\mathrm{PL}_S$, and the pullback of $\psi$ along $p_{ST}$ is $p_{ST}^*\psi = p_{ST}^*\alpha - p_{ST}^*\beta$.

Node: SG0V101004 · Lean: `Singularity.Patching.PatchingSystem.PLFun`

In the trivial system with $S = \{v\}$, the PL function $\ell_v - \tfrac12(-1)$ is the function $\ell_v + \tfrac12$ on $[-N_v, 0]$. Every element of $\Phi_S$ in the trivial system is continuous and piecewise affine with rational slopes, since $0$, $-1$ and the coordinates are, and sums, maxima, positive rational multiples and pullbacks preserve this property. So every PL function there is piecewise affine, and the continuous function $\ell_v^2$ is not a PL function.

**Lemma 10.1.5 (the PL lattice).** The set of functions on $L_S$ defined by elements of $\mathrm{PL}_S$ is a $\mathbb Q$-vector lattice of continuous functions that contains the rational constants. More precisely, with $\psi = \alpha - \beta$ and $\psi' = \alpha' - \beta'$, the presentations
$$\psi + \psi' = (\alpha + \alpha') - (\beta + \beta'), \qquad q\psi = q\alpha - q\beta \ (q \in \mathbb Q_{>0}), \qquad -\psi = \beta - \alpha,$$
$$\max(\psi, \psi') = \max(\alpha + \beta', \alpha' + \beta) - (\beta + \beta'), \qquad \min(\psi, \psi') = -\max(-\psi, -\psi'),$$
$$q = 0 - q(-1) \ (q > 0), \qquad q = |q|(-1) - 0 \ (q < 0), \qquad 0 = 0 - 0$$
are PL functions with the indicated values, and a model that sees $\psi$ and $\psi'$ at $z$ sees each of these presentations at $z$. A model sees the presentations of the rational constants on its valid locus.

Node: SG0V101005 · Lean: in parts, below

Lean: the functions defined by PL functions form a $\mathbb Q$-vector space, `Singularity.Patching.PatchingSystem.plSubmodule`, closed under maxima and minima, `Singularity.Patching.PatchingSystem.max_mem_plSubmodule` and `Singularity.Patching.PatchingSystem.min_mem_plSubmodule`, of continuous functions, `Singularity.Patching.PatchingSystem.continuous_of_mem_plSubmodule`, that contains the rational constants, `Singularity.Patching.PatchingSystem.const_mem_plSubmodule`. The presentations are `Singularity.Patching.PatchingSystem.PLFun.add`, `Singularity.Patching.PatchingSystem.PLFun.smul`, `Singularity.Patching.PatchingSystem.PLFun.negate`, `Singularity.Patching.PatchingSystem.PLFun.sup`, `Singularity.Patching.PatchingSystem.PLFun.inf` and `Singularity.Patching.PatchingSystem.PLFun.const`, with the indicated values `Singularity.Patching.PatchingSystem.PLFun.eval_add`, `Singularity.Patching.PatchingSystem.PLFun.eval_smul`, `Singularity.Patching.PatchingSystem.PLFun.eval_negate`, `Singularity.Patching.PatchingSystem.PLFun.eval_sup`, `Singularity.Patching.PatchingSystem.PLFun.eval_inf` and `Singularity.Patching.PatchingSystem.PLFun.eval_const`. A model that sees $\psi$ and $\psi'$ at $z$ sees each presentation at $z$: `Singularity.Patching.PatchingSystem.visPL_add`, `Singularity.Patching.PatchingSystem.visPL_smul`, `Singularity.Patching.PatchingSystem.visPL_negate`, `Singularity.Patching.PatchingSystem.visPL_sup` and `Singularity.Patching.PatchingSystem.visPL_inf`, and also the difference, `Singularity.Patching.PatchingSystem.visPL_sub`. A model sees the constants on its valid locus, `Singularity.Patching.PatchingSystem.val_subset_visPL_const`.

*Proof.* The value identities are arithmetic; for the maximum, $\max(\alpha - \beta, \alpha' - \beta') + \beta + \beta' = \max(\alpha + \beta', \alpha' + \beta)$. The terms of each presentation lie in $\Phi_S$ by (D2). If $s$ sees $\alpha, \beta, \alpha', \beta'$ at $z$, it sees their sums, positive rational multiples and maxima at $z$ by (V2), hence the terms of every presentation in the list. A model sees $0$ and $-1$ on its valid locus by (V1), hence $q(-1)$ there by (V2). $\square$

The presentation of $\max(\psi, \psi')$ is not the obvious one, and it matters: in the link example, seeing $\max(\alpha + \beta', \alpha' + \beta)$ is weaker than seeing the four terms separately, and Lemma 10.1.5 only goes in the direction we need.

**Definition 10.1.6 (universally seen, dominated).** A PL function $\psi \in \mathrm{PL}_S$ is *universally seen* if for every finite $T \supseteq S$ every model in $M_T$ sees $p_{ST}^*\psi$ at every point of its valid locus. It is *dominated* by $\lambda \in \Phi_S$ if for every finite $T \supseteq S$ every model in $M_T$ sees $p_{ST}^*\psi$ at every point where it sees $p_{ST}^*\lambda$. A log function $\mu$ is a *summand* of $\lambda$ if $\lambda = \mu + \kappa$ for some $\kappa \in \Phi_S$.

Node: SG0V101006 · Lean: `Singularity.Patching.PatchingSystem.PLFun.IsUnivSeen`

By Lemma 10.1.5, applied in each $L_T$ to the pulled back presentations, the universally seen PL functions are closed under the operations of that lemma, and so are the PL functions dominated by a fixed $\lambda$. By (V1) the rational constants and the coordinates $\ell_v - 0$ are universally seen, and so are their $\mathbb Q$-linear combinations and the maxima and minima of these. By (V1) again, $\mathrm{Vis}_s(\lambda) \subseteq \mathrm{Val}(s)$, so a universally seen function is dominated by every $\lambda$. If $\mu$ and $\nu$ are summands of $\lambda$, then $p_{ST}^*\mu$ and $p_{ST}^*\nu$ are summands of $p_{ST}^*\lambda$, and by (V2) a model that sees $p_{ST}^*\lambda$ sees them, so $\mu - \nu$ is dominated by $\lambda$. For example, in the link example $\log|a| - \log|b|$ is dominated by $\log|J| + \log|a| + \log|b|$ for any stable ideals $J$, $(a)$, $(b)$, and in the trivial system every PL function is universally seen.

For a non-example, consider the link of the frame $(\mathbb A^2, (xy))$ with the trivial torus, and the stable ideal $J = (x + y) + (x, y)^2$, which contains $xy$. Let $w$ be the second point of Example 9.5.4, with $|x|_w = |y|_w = e^{-1/2}$ and $|x + y|_w = e^{-1}$, so $|J|_w = e^{-1}$. The unit ideal $\mathcal O$ is valid at every point, but it does not control $J$ at $w$: the coefficient $x$ of $X_1$ in $\tau(x + y) = x(1 + X_1) + y(1 + X_2)$ has norm $e^{-1/2} > |J|_w$, as computed there. So $\log|J| - 0$ is not universally seen.

### Level fibres, independent levels and boxes

No log function can tell apart two points with the same values of all log functions, and no model can either, by (V4). The proof therefore never looks at single points but at the sets of points that the log functions cannot separate.

**Definition 10.1.7 (level fibres, saturated sets).** The *level fibre* of $z \in L_S$ is
$$\mathrm{Fib}(z) = \{z' \in L_S : \lambda(z') = \lambda(z) \text{ for all } \lambda \in \Phi_S\}.$$
A subset of $L_S$ is *saturated* if it is compact and a union of level fibres.

Node: SG0V101007 · Lean: `Singularity.Patching.PatchingSystem.IsSaturated`

Every PL function is constant on each level fibre. A level fibre is an intersection of level sets of continuous functions, hence closed, hence compact and saturated. If $K$ is saturated and $\psi \in \mathrm{PL}_S$, then $K \cap \{\psi \le a\}$, $K \cap \{\psi \ge a\}$ and $K \cap \{\psi = a\}$ are saturated, since they are closed in $K$ and unions of level fibres; finite unions of saturated sets are saturated. The empty set and $L_S$ are saturated.

In E6, the frame $(\mathbb A^2, (xy))$ with the bidegree torus of Example 9.5.1, every point $w$ of the link has $|xy|_w = e^{-1}$, so $a(w) = -\log|x|_w \in [0, 1]$ and $-\log|y|_w = 1 - a(w)$. The log functions are functions of $a$, and $a = -\log|x|$ is one of them, so the level fibres are the sets $\{a = a_0\}$, the fibres of the retraction of the link onto its skeleton segment (Section 7.5). For a non-example, the closed set $\{w : |x + y|_w \le e^{-1}\}$ is compact but not saturated: it contains the second point of Example 9.5.4, at $a = 1/2$, but not the skeleton point $w_{1/2}$ of the same level fibre, where $|x + y| = \max(|x|, |y|) = e^{-1/2}$.

The induction of Section 10.4 runs on a quantity that measures how special a saturated set is: the number of rationally independent irrational values that PL functions take on it.

**Definition 10.1.8 (independent levels, boxes).** A set $K \subseteq L_\emptyset$ has *$k$ independent levels* if there are $\varphi_1, \dots, \varphi_k \in \mathrm{PL}_\emptyset$ and reals $c_1, \dots, c_k$ such that $\varphi_l = c_l$ on $K$ for each $l$ and $1, c_1, \dots, c_k$ are linearly independent over $\mathbb Q$. A *box* is a sequence $B = ([lo_l, hi_l])_{l \in \mathbb N}$ of intervals with $-1 < lo_l < hi_l < 0$. For $K \subseteq L_\emptyset$, a box $B$ and $i \in \mathbb N$, with $p : L_i \to L_\emptyset$,
$$\mathrm{Box}_i(K, B) = \{z \in L_i : p(z) \in K,\ \ell_l(z) \in [lo_l, hi_l] \text{ for } l < i\},$$
$$\partial\mathrm{Box}_i(K, B) = \{z \in \mathrm{Box}_i(K, B) : \ell_l(z) \in \{lo_l, hi_l\} \text{ for some } l < i\}.$$

Node: SG0V101008 · Lean: `Singularity.Patching.PatchingSystem.boxSet`

Every set has $0$ independent levels, the empty set has $k$ independent levels for every $k$, and a subset of a set with $k$ independent levels has $k$ independent levels. For $i = 0$, $\mathrm{Box}_0(K, B) = K$ and $\partial\mathrm{Box}_0(K, B) = \emptyset$. If $K$ is saturated, so are $\mathrm{Box}_i(K, B)$ and $\partial\mathrm{Box}_i(K, B)$: they are closed in the compact space $p^{-1}(K)$ because the coordinates are continuous, and they are unions of level fibres because $p^*$ maps $\Phi_\emptyset$ into $\Phi_{[i]}$, so $p$ maps level fibres into level fibres, and because the coordinates are log functions.

On E6, every PL function is a continuous function of $a$ that is affine with rational coefficients on the pieces of a subdivision of $[0, 1]$ at finitely many rational points, since each $\log|J|$ is. The set $K = \{a = 1/\sqrt 2\}$ has one independent level: $\varphi = \log|y| - \log|x| = 2a - 1$ is constant on $K$ with value $\sqrt 2 - 1$, and $1, \sqrt 2 - 1$ are linearly independent over $\mathbb Q$. The level fibre $\{a = 1/3\}$ has no independent level, because every PL function takes a rational value at a rational point of $[0, 1]$.

### The eight hypotheses

The hypotheses must be local, so that a frame can verify them from local algebra: each one is about a neighbourhood of one level fibre, one band between two levels, or one slice. They must also be strong enough to drive an induction. Each of them is the abstract form of a geometric operation on ideals, listed in the table after the definition.

**Definition 10.1.9 (the eight hypotheses).** Let $\mathcal G$ be a patching system and $D \ge 1$ an integer. In P1 to P6 the visible sets and matching sets are the sets $\mathrm{Vis}$ and $\mathrm{Mt}$ themselves; in P7 and P8 they are their interiors.

- **P1 (gluing).** Let $C \subseteq L_S$, $\psi = \alpha - \beta \in \mathrm{PL}_S$, reals $x < y$ and $s, t \in M_S$. If $s$ sees $\psi$ on $C \cap \{\psi \le y\}$, $t$ sees $\psi$ on $C \cap \{\psi \ge x\}$, and $C \cap \{x \le \psi \le y\} \subseteq \mathrm{Mt}(s, t)$, then some $r \in M_S$ has $C \cap \{\psi \le y\} \subseteq \mathrm{Mt}(r, s)$ and $C \cap \{\psi \ge x\} \subseteq \mathrm{Mt}(r, t)$.
- **P2 (slice gluing).** Let $T = S \sqcup \{v\}$, $\alpha, \beta, \lambda \in \Phi_S$, $\psi = \alpha - \beta$, $\Xi \in M_T$ and $s_1, s_2 \in M_S$. There is $r \in M_S$ with the following property, for every $w \in L_S$ with $-N_v < \psi(w) < 0$, where $\Gamma_w = \{u \in p_{ST}^{-1}(w) : \ell_v(u) = \psi(w)\}$: if $\Xi$ sees $p_{ST}^*\alpha$, $p_{ST}^*\beta$ and $p_{ST}^*\lambda$ on $\Gamma_w$, then $r$ sees $\lambda$ at $w$, and $w \in \mathrm{Mt}(r, s)$ for each $s \in \{s_1, s_2\}$ that sees $\psi$ at $w$ and satisfies $\Gamma_w \subseteq \mathrm{Mt}(\Xi, s|_T)$.
- **P3 (rational rank at most $D$).** For every $w \in L_\emptyset$, the $\mathbb Q$-vector space $\{\psi(w) : \psi \in \mathrm{PL}_\emptyset\}$ has dimension at most $D$.
- **P4 (local box condition).** Let $i \in \mathbb N$, $w \in L_\emptyset$, $\Xi \in M_i$, $\lambda \in \Phi_\emptyset$, $Q \subseteq (-1, 0)^{[i]}$ compact and nonempty, and $B$ a box, such that every $z \in L_i$ with $p(z) \in \mathrm{Fib}(w)$ and $(\ell_l(z))_{l<i} \in Q$ lies in $\mathrm{Vis}^\circ_\Xi(p^*\lambda)$. Then there are a finite set $U$ of auxiliary variables, a point $c \in \prod_{u \in U}(-N_u, 0)$ and a model $W \in M_{[i] \cup U}$ such that every $z \in L_{[i] \cup U}$ with $p(z) \in \mathrm{Fib}(w)$, $\ell_u(z) = c_u$ for $u \in U$ and $\ell_l(z) \in [lo_l, hi_l]$ for $l < i$ lies in $\mathrm{Vis}_W(p^*\lambda)$, and satisfies $\rho(\Xi|_{[i] \cup U}, W; z)$ if in addition $(\ell_l(z))_{l<i} \in Q$.
- **P5 (extension by a variable).** Let $t, W \in M_S$ and $K_0 \subseteq \mathrm{Val}(t)$ with $\rho(t, W; z)$ for all $z \in K_0$. Then there are a variable $v \notin S$, reals $-N_v < l_0 < l_1 < -1$ and a model $X \in M_{S \cup \{v\}}$ such that, for every $u \in L_{S \cup \{v\}}$, with $z = p(u)$ and $l = \ell_v(u)$: (i) if $z \in K_0$ and $l \ge l_0$, then $u \in \mathrm{Vis}_X(p^*\lambda_t)$; (ii) if $z \in \mathrm{Val}(t)$ and $l \ge -1$, then $u \in \mathrm{Mt}(X, t|)$; (iii) if $z \in K_0$ and $l_0 \le l \le l_1$, then $u \in \mathrm{Mt}(X, W|)$.
- **P6 (independent thickening).** Let $Z \in M_S$, $\psi \in \Phi_S$ and $C \subseteq \mathrm{Vis}_Z(\psi)$ such that at every $z \in C$ there are $|S| + 1$ log functions seen by $Z$ at $z$ whose values at $z$ are linearly independent over $\mathbb Q$. Then some $Z' \in M_S$ has $C \subseteq \mathrm{Vis}^\circ_{Z'}(\psi)$ and $\mathrm{Vis}_Z(\psi) \subseteq \mathrm{Mt}(Z', Z)$.
- **P7 (family principalization on $L_i$).** Let $i \in \mathbb N$, $K_0, K_1, \dots, K_n \subseteq L_i$ saturated, $\psi \in \mathrm{PL}_{[i]}$, reals $a' < a$, $\lambda \in \Phi_{[i]}$ and $s_0, \dots, s_n \in M_i$ with $K_l \subseteq \mathrm{Vis}^\circ_{s_l}(\psi)$ for $0 \le l \le n$ and $K_l \cap \{\psi \le a\} \subseteq K_0 \cap \mathrm{Mt}^\circ(s_l, s_0)$ for $1 \le l \le n$. Then there are $t_0, \dots, t_n \in M_i$ such that for every $l$: $K_l \subseteq \mathrm{Vis}^\circ_{t_l}(\lambda) \cap \mathrm{Vis}^\circ_{t_l}(\lambda_{s_l})$; $K_l \cap \mathrm{Vis}^\circ_{s_l}(\lambda) \subseteq \mathrm{Vis}^\circ_{s_l}(\lambda_{t_l})$; and $K_l \cap \{\psi \le a'\} \subseteq \mathrm{Mt}^\circ(t_l, t_0)$ if $l \ge 1$. The case $n = 0$ is allowed.
- **P8 (charts near level fibres).** For $w \in L_\emptyset$ and $\lambda \in \Phi_\emptyset$ there is $s \in M_\emptyset$ with $\mathrm{Fib}(w) \subseteq \mathrm{Vis}^\circ_s(\lambda)$.

We say that $\mathcal G$ *satisfies P1 to P8* if these hold for all data as stated, with P3 for the given $D$.

Node: SG0V101009 · Lean: `Singularity.Patching.PatchingSystem.Hypotheses`

The following table gives, for each hypothesis, the geometric operation it abstracts for the link of a frame (Chapter 11) and the places of the proof that use it.

| Hypothesis | Geometric meaning for a frame | Used in |
|---|---|---|
| P1 | gluing two ideals along a level of a quotient of two ideals | Lemma 10.3.5, Propositions 10.2.4 and 10.4.4 |
| P2 | specializing a parameter of a family of ideals | Lemma 10.3.6 |
| P3 | Abhyankar's inequality for the rational rank | Lemma 10.3.1(b), Proposition 10.2.4 |
| P4 | a chart over a box near one level fibre | Proposition 10.4.4 |
| P5 | a homotopy in a new variable | Proposition 10.4.4 |
| P6 | thickening a family at independent values | Proposition 10.4.4 |
| P7 | principalization in a family, compatible along a level | Propositions 10.2.4, 10.4.3 and 10.4.5 |
| P8 | a chart that works near one level fibre | Propositions 10.2.4 and 10.4.5 |

Lemma 10.3.6 is used in Propositions 10.4.2 and 10.4.4, and Lemma 10.3.5 in every proof of Section 10.4. P7 deserves a word. The conditions "$t_l$ sees $\lambda$ and $\lambda_{s_l}$" and "$s_l$ sees $\lambda_{t_l}$ where it already saw $\lambda$" are the abstract form of "$t_l$ refines $s_l$, resolves $\lambda$, and agrees with $s_l$ where $s_l$ already resolved $\lambda$", and the last condition says that the construction can be made compatible for a family of models that already agree over $\{\psi \le a\}$. In the trivial system every hypothesis holds with the unique model, $U = \emptyset$ in P4 and $\rho$ always true, and P3 holds with $D = 1$, because $L_\emptyset$ is a point at which every PL function takes a rational value.

**Example 10.1.10 (the patching system of E6).** We compute the part of the patching system of E6 that lives over $S = \emptyset$. Stable ideals are the monomial ideals that contain a power of $xy$. With $a = -\log|x|$ as above, for $J$ generated by monomials $x^{i_k}y^{j_k}$,
$$\log|J|_w = \max_k\big(-i_k a(w) - j_k(1 - a(w))\big) = -\min_k\big(i_k a(w) + j_k(1 - a(w))\big).$$
So $\Phi_\emptyset$ consists of positive rational multiples of maxima of finitely many affine functions of $a$ with integer coefficients; these functions are convex in $a$ and piecewise affine. Every PL function is continuous and piecewise affine in $a$, with finitely many rational break points, rational slopes and rational values at the break points; conversely every such function is a difference of two convex ones of the same kind, hence a PL function after the constants are adjusted by multiples of $-1$. The level fibres are the sets $\{a = a_0\}$. Every model is valid everywhere and sees every log function everywhere (Example 9.5.1), so $\mathrm{Vis}_s(\lambda) = L_\emptyset$ and $\mathrm{Mt}(s, t) = L_\emptyset$ for all models $s, t$ and all $\lambda$.

The hypotheses that only involve $L_\emptyset$ can be checked at once. P1 for $S = \emptyset$ holds with any $r$, since all matching sets are the whole space. P7 on $L_0 = L_\emptyset$ holds with $t_l = s_l$, and P8 with any $s$. P3 holds with $D = 2$: the value of a PL function at $w$ is $p\,a(w) + q$ with $p, q \in \mathbb Q$, so the values lie in $\mathbb Q + \mathbb Q a(w)$. The hypotheses P2, P4, P5 and P6 involve the spaces $L_S$ with $S \ne \emptyset$, which are defined in Section 11.1 (Definition 11.1.7). Sections 11.3 and 11.4 discuss them for frames, where they are parts of the open Statement P.

Let us determine the sets with independent levels. If $\varphi \in \mathrm{PL}_\emptyset$ is constant on a nonempty $K$ with an irrational value $c$, then on each affine piece of $\varphi$ the equation $\varphi = c$ has at most one solution, and none on a piece where $\varphi$ is constant, because constant pieces have rational values. So $a(K)$ is a finite set $\{a_1, \dots, a_m\}$, and on the piece containing $a_j$ we have $c = p_j a_j + q_j$ with $p_j \ne 0$ rational, so every $a_j$ is irrational and lies in $\mathbb Q + \mathbb Q c$. Conversely, if $a_1 < \dots < a_m$ are irrational and $a_j = u_j + v_j a_1$ with $u_j, v_j \in \mathbb Q$, $v_j \ne 0$, choose rationals $r_j < a_j < r'_j$ with $r'_j < r_{j+1}$, put $\varphi = (a - u_j)/v_j$ on $[r_j, r'_j]$, and interpolate affinely between the rational values at $r'_j$ and $r_{j+1}$ (and constantly outside $[r_1, r'_m]$). The result is a PL function with $\varphi(a_j) = a_1$ for all $j$. Hence a nonempty saturated $K$ has one independent level if and only if $a(K)$ is a finite set of irrationals contained in one coset $\mathbb Q + \mathbb Q a_1$, for instance $\{a = 1/\sqrt 2\}$ or $\{a = 1/2 - \sqrt 2/4\} \cup \{a = 1/2 + \sqrt 2/4\}$, on which $|2a - 1| = \sqrt 2/2$. No nonempty set has two independent levels, since $1, c_1, c_2$ would be three independent elements of the two dimensional space $\mathbb Q + \mathbb Q a(w)$ at a point $w \in K$. The abstract patching theorem is trivial for E6, but the example fixes the vocabulary on a space that we can draw.

The data of a patching system are now in place: compact spaces with log functions, models with visible sets, the matching calculus (10.1), PL functions with their presentations, saturated sets and boxes, and the eight hypotheses. Section 10.2 states what they give.
