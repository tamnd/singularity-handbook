---
title: Non-archimedean analysis
nodes: []
sources: [BGR, Neu, Tem13, Thu07, FJ04]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Non-archimedean analysis

Absolute values here are non-archimedean, and a complete field is a field complete for such an absolute value. Chapters 5 and 14 to 21 work inside a large complete field; the first four entries below are the facts about complete fields and their finite extensions that the book quotes. The last entry concerns the space of seminorms of Chapter 7, where the absolute value on $k$ is trivial, and is stated without being used.

**A.5.1 (finite-dimensional normed spaces).** Let $K$ be a field complete for a nontrivial absolute value and $V$ a finite-dimensional $K$-vector space with a norm. Then all norms on $V$ are equivalent and $V$ is complete. Consequently a finite-dimensional $K$-subspace of a normed $K$-space is closed in it, and a finite extension of $K$ is complete for every absolute value extending that of $K$.

*Reference:* [BGR, Section 2.3], in particular [BGR, Section 2.3.3]. *Used in:* Sections 16.4, 17.6 and 19.3.

**A.5.2 (unique extension of a complete absolute value).** Let $K$ be complete for an absolute value $\lvert\cdot\rvert$. Then $\lvert\cdot\rvert$ has exactly one extension to every algebraic extension of $K$; on a finite extension $L$ of degree $n$ it is $\lvert\alpha\rvert = \lvert N_{L/K}(\alpha)\rvert^{1/n}$.

*Reference:* [Neu, Chapter II, Theorem 4.8]. *Used in:* Section 5.3.

**A.5.3 (completions of algebraically closed fields).** The completion of an algebraically closed valued field is algebraically closed.

*Reference:* [BGR, Proposition 3.4.1/3]. *Used in:* Section 17.2.

**A.5.4 (Temkin's theorem on fields of type 4).** Let $C$ be a complete valued field that is deeply ramified, which in characteristic $p$ means perfect and not discretely valued, and let $E$ be a one-dimensional analytic $C$-field of type 4 in the sense of [Tem13, Section 3.2]. Then there are a subfield $l \subseteq E$ finite over $C$ and an element $T \in E$ such that $E$ is the closure of $l(T)$.

*Reference:* [Tem13, Theorem 3.2.3]; deeply ramified fields are defined in [Tem13, Section 3.1]. *Used in:* Section 19.3.

**A.5.5 (Thuillier's deformation retraction).** Let $k$ be a perfect field and $(X, \pi)$ an snc pair. Then the skeleton $\operatorname{Sk}(X, \pi)$ is a strong deformation retract of the link $\mathcal L(X, \pi)$, by a homotopy that ends with the retraction $r$, and the link has the homotopy type of the dual complex of $V(\pi)$.

*Reference:* [Thu07]. Thuillier proves this for toroidal embeddings in the space $X^\beth$; the text states the form above as Theorem 7.5.5. Example 7.5.6(6) states in the same way that the fibres of the retraction of E6 over rational points are trees, the relative form of the valuative tree of [FJ04]. *Used in:* Section 7.5, for orientation; no proof in the book uses either statement.
