---
title: How the book is organized
nodes: []
sources: [Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## How the book is organized

The book has seven parts, and their order is the order of the proof of Theorem 1.6.4. Part I states the problem and the main theorem, and Chapter 2 takes the whole method through one example. Part II builds the tools: algebra in characteristic $p$ (Chapter 3), valuations (Chapter 4), Hahn fields and non-archimedean analysis (Chapter 5), blowups, normal crossings and toric geometry (Chapter 6), and the space of seminorms, the normalized link, on which the method works (Chapter 7). Part III, Chapters 8 to 12, [proves, under Statement P (Section 11.2), that resolution follows from local data on the link]{.unproved latex-cmd="hbwarn"}. Part IV, Chapters 13 to 17, treats Statement M. Part V, Chapters 18 to 21, treats Statements F and C. Part VI, Chapters 22 and 23, assembles the main theorem over F-finite fields and passes to fields of class (FU). Part VII, Chapters 24 and 25, compares the method with other approaches and lists the open problems.

### The dependency chart

**Figure 1.7.1 (the dependency chart).** An arrow $A \to B$ means that $B$ uses $A$.

| Arrow | What is used |
|---|---|
| Part I $\to$ Part II | the problem and the notation |
| Part II $\to$ Part III | Chapters 3 to 7 |
| Part II $\to$ Part IV | Chapters 3 and 4, Sections 5.1 to 5.3, and Sections 6.3 to 6.5 |
| Part II $\to$ Part V | Chapters 3, 4 and 5, and parts of Chapters 6 and 7 |
| Parts III, IV and V $\to$ Part VI | the reduction theorem and the local statements |
| Parts I to VI $\to$ Part VII | everything |
| Chapter 3 $\to$ Chapter 4 $\to$ Chapter 5 | inside Part II; Chapter 4 needs Sections 3.1, 3.2 and 3.6 |
| Chapters 3 and 4 $\to$ Chapter 6 | only Sections 3.4 and 3.5, and Sections 4.1 and 4.2 |
| Chapters 4 and 6 $\to$ Chapter 7 | Sections 4.1 and 4.2, and Sections 6.1 to 6.4 |
| Chapter 17 $\to$ Chapter 20 | Proposition 20.4.5 uses Corollary 17.4.2 |
| Chapter 19 $\dashrightarrow$ Chapter 17 | dashed: Statement F implies Statement T over a perfect field (proved in Lean) |

The dashed arrow is different in kind from the others. As text, Part IV does not use Part V: Chapter 17 states Statement T as an input (Statement 17.2.9) and proves Statement M over perfect fields from Statements X and T (Theorem 17.5.1). As mathematics, the two parts are not independent. Over a perfect field Statement F implies Statement T: this answers Question 25.2.2, by a proof in Lean that Chapter 19 outlines. So in the present state of knowledge Statement M comes from Statement T, and over a perfect field Statement T comes from Statement F, which is open. In transcendence degree at most $3$, Statement T is proved without Part V, from resolution theorems proved outside the book (Corollary 17.2.14); the dashed arrow matters from transcendence degree $4$ on. The arrow from Chapter 17 to Chapter 20 records the one place where Part V uses Part IV as text: Proposition 20.4.5 derives from Corollary 17.4.2, that is from Statements X and T, the monomialization at all embeddings that Statement C assumes, so the known cases of Statement C in Chapter 21 carry the hypotheses of Theorem 17.5.1.

Part III depends only on Part II. Chapter 10 contains no algebraic geometry: it proves an abstract patching theorem on a compact space and can be read alone, after Chapter 9 has shown what it is for.

### Where the Statements enter

In the proof of the main theorem, Statements M, F and C are used in two places only. Question 8.4.3 asks whether they give property (R) at every valuative point of the link; the book does not answer it, and the main theorem assumes a positive answer. Chapter 22 assembles the main theorem from the Statements and this answer. Chapter 23 uses them only through Theorem 22.1.1. The rest of Part III does not use the Statements. Its interface is property (R): Theorem 8.5.1 assumes property (R) at every valuative point and gives one blowup that resolves. Chapters 9 to 12 prove it with one other input, Statement P of Section 11.2, which collects the inputs of the triple induction of Chapter 11 that the book does not prove; the main theorem assumes it as well. Theorem 12.3.1, the last step from global property (R) to one blowup, needs no hypothesis. So Part III is a theorem under Statement P, and it would apply to any other proof of property (R).

Statements O, X and T enter in Part IV: O and X in Chapter 16, as the general steps of the two wild cases of the one variable step, and T in Chapter 17. Statements O and X are proved in Lean over perfect fields (Sections 16.5 and 16.6). Theorem 17.5.1 assumes Statements X and T and proves Statement M over perfect fields, and Theorem 22.1.3 states the main theorem over perfect fields without Statement M, since Statement X is proved in Lean there. Statements F and C are stated and studied in Part V, in Chapters 19 and 21; their known cases are proved there.

### Reading paths

The preface suggests three paths.

1. *The whole book*, in order. This is the path of the proof.
2. *The architecture*: Parts I to III. A reader who wants to see why resolution follows from property (R), what the three local statements are meant to supply, and how one blowup arises from local data by compactness, can stop after Chapter 12, treating the Statements as black boxes. Of Part II this path needs Sections 3.2 to 3.4, Sections 4.1 to 4.3, Section 5.1, and Chapters 6 and 7.
3. *Local uniformization*: Parts I, II and IV. A reader interested in monomialization of valuations in characteristic $p$, and in how defect enters it, can read Chapters 3 and 4, Sections 5.1 to 5.3 and Sections 6.3 to 6.5, look up the form of Statement M in Section 8.3, and then read Chapters 13 to 17.

Appendix A states the results used without proof, with exact references, and Appendix C gives hints and solutions for the exercises.
