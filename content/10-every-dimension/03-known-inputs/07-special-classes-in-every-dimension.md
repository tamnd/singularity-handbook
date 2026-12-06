---
title: "Special classes in every dimension"
nodes: [SG00000080, SG0000001S, SG0000001T]
sources: [Kat94, Niz06, ILO14, Bla12, Cut09, Tei14, MN26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Special classes in every dimension

This section states the known input G3.11: the classes of singularities that have a resolution, or local uniformization, in every dimension and in characteristic $p$. The book cites them and does not prove them. In Lean, G3.11 is the field `specialClasses` of the structure `Singularity.General.KnownInputs` (tamnd/singularity-lean#1260). It is a named proposition, `Singularity.General.SpecialClassesResolution`, with a follow-up issue for the statement: tamnd/singularity-lean#1251. One part of G3.11 is a 2026 preprint whose content is not verified. The section says so where it states that part.

Lean: the named proposition `Singularity.General.SpecialClassesResolution` covers all six classes below. None of them has a Lean statement yet.

### Log regular schemes

**Theorem 3.7.1 (G3.11, log regular schemes).** Let $X$ be a log regular scheme in the sense of Kato. Then there is a log blowup $Y \to X$ such that $Y$ is regular, $Y \to X$ is projective, and $Y \to X$ is an isomorphism over the open set of $X$ where the log structure is trivial.

Node: SG00000080

Status: known (cited). The references are Kato [Kat94] and Niziol [Niz06]. The theorem holds in each characteristic. It is the toroidal resolution of Kempf, Knudsen, Mumford and Saint-Donat in the language of log geometry. Volume 9, Section 3.21 uses it. The exact hypothesis on the base (excellent or quasi-excellent) must be copied from [Niz06] and from Exposé VIII of [ILO14] before the Lean statement is written.

### Binomial and toric varieties

**Theorem 3.7.2 (G3.11, binomial ideals).** Let $k$ be a field of any characteristic and let $J \subseteq k[x_1, \dots, x_n]$ be a binomial ideal. Then there is a log resolution (a principalization) of $J$ by blowups in combinatorial centers, which ends with a total transform that is locally monomial.

Node: SG0000001S

Status: known (cited). The references are Blanco [Bla12] (two papers, Part I and Part II) and Bierstone and Milman, Desingularization of toric and binomial varieties, J. Algebraic Geom. 15 (2006) 443 to 486. The algorithm of Blanco also treats binomials that are $p$-th powers, such as $z^p - x^\alpha$. The class is not stable under a change of coordinates: the change $z \mapsto z + h$ maps $z^p - x^\alpha$ to $z^p - (x^\alpha - h^p)$, which is a binomial only for special $h$.

**Remark 3.7.3 (toric varieties).** Blanco and Encinas give an embedded resolution of affine toric varieties over perfect fields of any characteristic, by blowups in combinatorial centers, independent of the choice of coordinates (Embedded desingularization of toric varieties, J. Symbolic Comput. 46 (2011), arXiv 0901.2211). Each toric variety has a toric resolution from a regular subdivision of its fan, in each characteristic.

Node: SG0000001T

### Tame quasi-ordinary singularities

A germ $f \in R[z]$, monic in $z$, over a regular local ring $R$ with regular parameters $x_1, \dots, x_n$, is quasi-ordinary if its discriminant in $z$ is a unit times a monomial in the $x_i$. It is tame if its splitting field is tame along $x_1 \cdots x_n = 0$.

**Theorem 3.7.4 (G3.11, tame quasi-ordinary singularities).** Let $R$ be a complete regular local ring, let $y_1, \dots, y_d$ be part of a regular system of parameters of $R$, let $K$ be the fraction field of $R$, and let $L/K$ be a finite extension of $K$ that is unramified outside $y_1 \cdots y_d = 0$ and tame along each $y_i = 0$. Then $L \subseteq K(y_1^{1/m}, \dots, y_d^{1/m})$ for some $m$ prime to $p$. The normalization of $R$ in $L$ is the quotient of a regular ring by an abelian group, so it is toric.

Lean: part of `Singularity.General.SpecialClassesResolution` (#1251).

Status: known (cited). The reference is Cutkosky [Cut09, Theorem 14.1 and Corollary 14.2]. With Theorem 3.7.1 it gives a toric embedded resolution of each tame quasi-ordinary hypersurface, in every dimension. In characteristic $p$ the wild quasi-ordinary class contains every Artin-Schreier equation $t^p - g^{p-1} t - f$ with $g$ a monomial, for each $f$. So a theorem for all quasi-ordinary hypersurfaces in characteristic $p$ would contain the wild core of Chapter 5.

### Orders below the characteristic

**Theorem 3.7.5 (G3.11, a Hilbert-Samuel bound below $p$).** Over a perfect field of characteristic $p$, there is a canonical resolution of each marked ideal for which the number $\bar M$ is less than $p$. Here $\bar M$ is a bound for the multiplicities of all marked ideals that the algorithm of characteristic 0 produces.

Lean: part of `Singularity.General.SpecialClassesResolution` (#1251).

Status: known (cited). The reference is Bierstone, Grigoriev, Milman and Wlodarczyk, Effective Hironaka resolution and its complexity, Asian J. Math. 15 (2011) 193 to 228. The arXiv version 1206.3090 adds an appendix on positive characteristic, with Theorem 7.0.4 (this theorem) and Corollary 7.0.6. Corollary 7.0.6 gives a bound $M(d, n, l)$, independent of $p$, such that each subvariety of $\mathbb{A}^n$ cut out by $l$ polynomials of degree less than $d$ has a canonical embedded resolution over a perfect field when $M(d, n, l) < p$. The printed text of the corollary says "of degree less than $n$". We read this as a typo for $d$. The hypothesis is on all the orders that the algorithm meets, and not on the multiplicity of the subvariety.

### Toric local uniformization of Abhyankar valuations

**Theorem 3.7.6 (G3.11, toric local uniformization).** Let $\nu$ be an Abhyankar valuation of a function field over an algebraically closed field, or a valuation whose value semigroup on a suitable model is finitely generated. Then $\nu$ has local uniformization by one toric modification of a suitable embedding.

Lean: part of `Singularity.General.SpecialClassesResolution` (#1251).

Status: known (cited). The reference is Teissier [Tei14]. The exact hypotheses (the ring, the residue field and the form of the embedding) must be copied from [Tei14] before the Lean statement is written (#1251). Compare Theorem 3.3.1, which gives local uniformization of Abhyankar valuations in each characteristic by other means.

### T-varieties of complexity at most three

**Theorem 3.7.7 (G3.11, $T$-varieties of complexity at most three).** Let $k$ be an algebraically closed field, let $T$ be a torus over $k$, and let $X$ be a normal variety over $k$ with an effective action of $T$ of complexity at most 3, that is, $\dim X - \dim T \le 3$. Then $X$ has an equivariant resolution.

Lean: part of `Singularity.General.SpecialClassesResolution` (#1251).

Status: cited from a 2026 preprint, content not verified. The reference is Martinez-Nunez [MN26]. The proof uses proper polyhedral divisors, divisorial fans, log resolutions in dimension at most 3 and toroidal resolution. Other texts of the project call this result a weak resolution. That name is ours, and the paper does not use it.

### The limit of the special classes

Each class above is a tame shadow of the problem. Each one stops at the same place: a step of degree $p$ with defect, written locally as $t^p - g^{p-1} t = f$ or as $t^p = f$, where $f$ cannot be simplified. This step occurs in each dimension at least 3. So a union of special classes cannot reach G0. The classes are still useful: they give end states and test families for each route, they give the tame half of each reduction, and they give a good locus that a global route can use as a boundary condition.

### Use in the tree

- Theorems 3.7.1 to 3.7.7 are the end states of the routes of Chapters 5, 9 and 10. The cell $(m, 0)$ of target G4 is the valuative shadow of the toroidal class.
- Appendix B uses them as test families.

### Notes and references

- [Kat94] K. Kato, Toric singularities, Amer. J. Math. 116 (1994).
- [Niz06] W. Nizioł, Toric singularities: log-blow-ups and global resolutions, J. Algebraic Geom. 15 (2006) 1 to 29.
- [Bla12] R. Blanco, Desingularization of binomial varieties in arbitrary characteristic, Part I, Math. Nachr. 285 (2012) 1316 to 1342, arXiv 0902.2887, and Part II, Q. J. Math. 63 (2012) 771 to 794, arXiv 1009.0636.
- E. Bierstone and P. Milman, Desingularization of toric and binomial varieties, J. Algebraic Geom. 15 (2006) 443 to 486. This paper is not yet a record of the map.
- R. Blanco and S. Encinas, Embedded desingularization of toric varieties, J. Symbolic Comput. 46 (2011), arXiv 0901.2211. This paper is not yet a record of the map.
- [Cut09] S. D. Cutkosky, Amer. J. Math. 131 (2009), arXiv math/0606530. Used: Theorem 14.1 and Corollary 14.2.
- E. Bierstone, D. Grigoriev, P. Milman and J. Włodarczyk, Effective Hironaka resolution and its complexity, Asian J. Math. 15 (2011) 193 to 228, arXiv 1206.3090. Used: Theorem 7.0.4 and Corollary 7.0.6 of the arXiv version. This paper is not yet a record of the map.
- [Tei14] B. Teissier, arXiv 1401.5204.
- [MN26] Martínez-Núñez, arXiv 2611.18258 (2026 preprint, content not verified).
- [ILO14] L. Illusie, Y. Laszlo and F. Orgogozo (eds.), Astérisque 363 to 364 (2014), arXiv 1207.3648. Used: Exposé VIII.
