---
title: "Counterexamples to Two Extremal Claims for the Complementary Diminished Sombor Index"
author: "Jack Laclair"
date: "November 2026"
---

## Abstract

For a graph $G$ with vertex degrees $d(\cdot)$, the hyperbolic Sombor index is $\mathrm{HSO}(G)=\sum_{uv\in E(G)}\sqrt{d(u)^2+d(v)^2}\,/\min\{d(u),d(v)\}$, and the complementary diminished Sombor index $\mathrm{CDSO}(G)$ is obtained by replacing the minimum with the maximum. In the concluding remarks of a recent paper, Albalahi, Das, Ali, Barman and Hamza report numerical tests suggesting that, among connected graphs of order $n$ and cyclomatic number $\ell\ge 1$, a graph minimising $\mathrm{CDSO}$ has a vertex adjacent to all other vertices; they further state the belief that, for $\ell\ge 2$, the minimum and maximum degrees of a graph maximising $\mathrm{CDSO}$ lie in $\{2,3\}$. We show that both statements are false, and that each fails for infinitely many orders.

For $\ell=1$ and every $n\ge 7$ we construct a unicyclic graph $H_n$ with $\mathrm{CDSO}(H_n)<\mathrm{CDSO}(S_n^+)$, where $S_n^+$ is the unique unicyclic graph of order $n$ with a dominating vertex. The gap increases to the constant $1+\sqrt2-(\sqrt{13}+\sqrt{10})/3\approx 0.15827$. For $\ell=2$ and every $n\ge 5$ we construct a bicyclic graph $G_n$ with a pendant vertex whose $\mathrm{CDSO}$ exceeds that of every bicyclic graph with all degrees in $\{2,3\}$ by exactly $\sqrt2+\sqrt{10}/3-2\sqrt{13}/3\approx 0.06461$. An exhaustive census of all connected graphs with at most 8 vertices, extended to larger orders for $\ell\le 3$, locates further failures of the $\mathrm{CDSO}$ half of Statement A for every $\ell\in\{2,3,4,5\}$. The $\mathrm{HSO}$ halves of both statements are consistent with all of our data and, for $\ell\le 2$, follow from results of Das and Ahmad.

**Keywords:** hyperbolic Sombor index; complementary diminished Sombor index; degree-based topological index; extremal graph; cyclomatic number; counterexample.

**2020 Mathematics Subject Classification:** 05C07, 05C09, 05C35, 05C92.

## 1. Introduction

Degree-based topological indices assign to a graph $G$ a number of the form $\sum_{uv\in E(G)}\varphi(d(u),d(v))$ for a symmetric function $\varphi$. They are a central object of chemical graph theory, where they serve as molecular descriptors [9, 11]. The Sombor index $\mathrm{SO}(G)$, with $\varphi(x,y)=\sqrt{x^2+y^2}$, was introduced by Gutman [6] from a geometric reading of an edge as the vector $(d(u),d(v))$. It has since generated a large family of variants, among them the Euler [8], diminished [7] and augmented [2] Sombor indices.

Two recent members of this family normalise the Euclidean length of the degree vector by one of its coordinates. Barman and Das [3] introduced the hyperbolic Sombor index

$$\mathrm{HSO}(G)=\sum_{uv\in E(G)}\frac{\sqrt{d(u)^2+d(v)^2}}{\min\{d(u),d(v)\}},$$

and Albalahi, Das, Ali, Barman and Hamza [1] studied its counterpart, the complementary diminished Sombor index (a complementary index in the sense of Furtula and Oz [10])

$$\mathrm{CDSO}(G)=\sum_{uv\in E(G)}\frac{\sqrt{d(u)^2+d(v)^2}}{\max\{d(u),d(v)\}}.$$

Each edge contributes to $\mathrm{CDSO}$ a value in the half-open interval $(1,\sqrt2\,]$. The contribution equals $\sqrt2$ exactly when the two end-degrees coincide, and it approaches 1 as the ratio of the smaller to the larger end-degree tends to 0. $\mathrm{CDSO}$ therefore rewards degree-regular edges and penalises unbalanced ones. $\mathrm{HSO}$ behaves in the opposite way, since each of its edge contributions is at least $\sqrt2$.

In [1] the authors corrected several statements of [3], gave sufficient conditions under which inserting an edge increases or decreases $\mathrm{HSO}$ and $\mathrm{CDSO}$, and derived bounds in terms of order and size. In their concluding remarks they turned to the class $\mathcal{G}(n,\ell)$ of connected graphs of order $n$ and cyclomatic number $\ell$, posed the problem of characterising its extremal graphs for both indices, and recorded two statements about the answer. We paraphrase them as follows.

**Statement A** (supported in [1] by numerical tests on graphs of small order). *For $\ell\ge 1$, a graph minimising $\mathrm{CDSO}$ (respectively, maximising $\mathrm{HSO}$) over $\mathcal{G}(n,\ell)$ has a vertex adjacent to all other vertices.*

**Statement B** (stated in [1] as a belief). *For $\ell\ge 2$, the minimum and maximum degrees of a graph maximising $\mathrm{CDSO}$ (respectively, minimising $\mathrm{HSO}$) over $\mathcal{G}(n,\ell)$ belong to $\{2,3\}$.*

Statement A is presented as an empirical observation and Statement B as a belief, so both play the role of conjectures for the open problem posed in [1]. Each admits a weak reading (some extremal graph has the stated property) and a strong reading (every extremal graph has it). Our theorems refute both readings. Extremal problems of this kind have produced conjectures, supported by computation on small orders, that later turned out to be false; see [5] for a recent example within the Sombor family. Such conjectures are worth settling early, because subsequent work tends to build on them.

**Our results.** We show that the $\mathrm{CDSO}$ halves of both statements are false. Moreover, each fails for every sufficiently large order, not only at isolated small cases.

1. **Theorem 3.2.** For every $n\ge 7$, no graph minimising $\mathrm{CDSO}$ over the unicyclic class $\mathcal{G}(n,1)$ has a dominating vertex.
2. **Theorem 4.2.** For every $n\ge 5$, no graph maximising $\mathrm{CDSO}$ over the bicyclic class $\mathcal{G}(n,2)$ has all of its degrees in $\{2,3\}$; for $5\le n\le 10$ every maximiser in fact has a pendant vertex.

Both proofs are elementary. They rest on explicit families of graphs and on inequalities between square roots that can be checked by hand. In Section 5 we report an exhaustive census of all connected graphs with at most 8 vertices, carried out with two independent enumerations and extended to larger orders for $\ell\le 3$. It locates every failure of Statements A and B in that range. The $\mathrm{HSO}$ halves of both statements hold throughout, except where Statement B is vacuous because no graph of maximum degree 3 exists. For $\ell\le 2$ this agrees with theorems of Das and Ahmad [13]. Section 6 discusses what survives of the two statements and formulates corrected questions.

## 2. Preliminaries

All graphs are finite, simple and undirected. For a graph $G$ we write $V(G)$ and $E(G)$ for its vertex and edge sets, $n=|V(G)|$ for its order, $m=|E(G)|$ for its size, and $d(v)=d_G(v)$ for the degree of a vertex $v$. A vertex is *pendant* if its degree is 1, and *dominating* if its degree is $n-1$. The cyclomatic number of a connected graph is $\ell=m-n+1$, the least number of edges whose removal leaves a tree. We write $\mathcal{G}(n,\ell)$ for the class of connected graphs of order $n$ and cyclomatic number $\ell$. Graphs in $\mathcal{G}(n,1)$ are *unicyclic* and graphs in $\mathcal{G}(n,2)$ are *bicyclic*.

For positive integers $x$ and $y$ let

$$w(x,y)=\frac{\sqrt{x^2+y^2}}{\max\{x,y\}}=\sqrt{1+\left(\frac{\min\{x,y\}}{\max\{x,y\}}\right)^{2}},$$

so that $\mathrm{CDSO}(G)$ is the sum of $w(d(u),d(v))$ over all edges $uv$ of $G$. The weight $w(x,y)$ depends only on the ratio $\min\{x,y\}/\max\{x,y\}$ and increases with it, from values close to 1 up to $w(x,x)=\sqrt2$. The values that occur repeatedly below are

$$w(2,2)=w(3,3)=\sqrt2,\qquad w(2,3)=\frac{\sqrt{13}}{3},\qquad w(1,3)=\frac{\sqrt{10}}{3},\qquad w(1,b)=\sqrt{1+b^{-2}}.$$

Numerically, $\sqrt2\approx 1.414214$, $\sqrt{13}/3\approx 1.201850$ and $\sqrt{10}/3\approx 1.054093$.

**Lemma 2.1.** *For all real $c>0$ and $x>0$,*
$$1<\sqrt{1+c\,x^{-2}}\le 1+\frac{c}{2x^{2}}.$$

*Proof.* The left inequality is clear. The right one follows from $\bigl(1+c/(2x^2)\bigr)^2=1+c/x^2+c^2/(4x^4)\ge 1+c/x^2$. $\square$

**Lemma 2.2.** *For $n\ge 4$, the only graph in $\mathcal{G}(n,1)$ with a dominating vertex is $S_n^+$, the graph obtained from the star $K_{1,n-1}$ by joining two of its leaves.*

*Proof.* Let $G\in\mathcal{G}(n,1)$ have a vertex $v$ of degree $n-1$. The $n-1$ edges at $v$ form a spanning star. Since $G$ has exactly $n$ edges, it has exactly one further edge, and this edge joins two leaves of the star. $\square$

**Lemma 2.3.** *Let $G\in\mathcal{G}(n,\ell)$. If $\ell>n/2+1$, then $G$ has a vertex of degree at least 4.*

*Proof.* The degree sum of $G$ is $2m=2(n-1+\ell)$. This exceeds $3n$ precisely when $\ell>n/2+1$, and then some vertex has degree at least 4. $\square$

Lemma 2.3 shows that Statement B fails trivially whenever $\ell>n/2+1$, because no graph in $\mathcal{G}(n,\ell)$ then has maximum degree 3. For example, $K_5$ is the only member of $\mathcal{G}(5,6)$. We regard this as a defect of the wording rather than a substantive counterexample. Accordingly, our counterexamples to Statement B all lie in the range $\ell\le n/2+1$, where graphs with all degrees in $\{2,3\}$ exist.

## 3. Unicyclic graphs: the CDSO minimiser has no dominating vertex

By Lemma 2.2, Statement A for $\ell=1$ asserts that $S_n^+$ minimises $\mathrm{CDSO}$ over $\mathcal{G}(n,1)$. We refute this by moving one leaf of the star from the centre to a vertex of the triangle.

**Construction.** For $n\ge 5$, let $H_n$ be the graph with vertex set $\{h,t,s,p,q_1,\dots,q_{n-4}\}$ and edge set

$$E(H_n)=\{ht,\ hs,\ ts,\ tp\}\cup\{hq_i:1\le i\le n-4\}.$$

Thus $H_n$ consists of a triangle $hts$, $n-4$ pendant vertices attached to $h$, and one pendant vertex $p$ attached to $t$. It has $n$ vertices and $n$ edges and is connected, so $H_n\in\mathcal{G}(n,1)$. Its degrees are $d(h)=n-2$, $d(t)=3$, $d(s)=2$ and $d(p)=d(q_i)=1$. Since $n\ge 5$, no vertex has degree $n-1$, so $H_n$ has no dominating vertex. Equivalently, $H_n$ is obtained from $S_n^+$ by detaching one pendant vertex from the centre and re-attaching it to an end of the extra edge.

**Lemma 3.1.** *For $n\ge 5$,*
$$\mathrm{CDSO}(S_n^+)=(n-3)\sqrt{1+\tfrac{1}{(n-1)^2}}+2\sqrt{1+\tfrac{4}{(n-1)^2}}+\sqrt2,$$
$$\mathrm{CDSO}(H_n)=(n-4)\sqrt{1+\tfrac{1}{(n-2)^2}}+\sqrt{1+\tfrac{9}{(n-2)^2}}+\sqrt{1+\tfrac{4}{(n-2)^2}}+\frac{\sqrt{13}}{3}+\frac{\sqrt{10}}{3}.$$

*Proof.* In $S_n^+$ the centre has degree $n-1$, the two joined leaves have degree 2 and the other $n-3$ leaves have degree 1. Its edges therefore consist of $n-3$ edges of type $(n-1,1)$, two of type $(n-1,2)$ and one of type $(2,2)$. In $H_n$ the edges $hq_i$, $ht$, $hs$, $ts$ and $tp$ have types $(n-2,1)$, $(n-2,3)$, $(n-2,2)$, $(3,2)$ and $(3,1)$. For $n\ge 5$ we have $n-2\ge 3$, so the larger end-degree of $ht$ and of $hs$ is $n-2$. Summing $w$ over the edges gives both formulas. $\square$

**Theorem 3.2.** *For every $n\ge 7$,*
$$\mathrm{CDSO}(H_n)<\mathrm{CDSO}(S_n^+).$$
*Consequently, for every $n\ge 7$, no graph minimising $\mathrm{CDSO}$ over $\mathcal{G}(n,1)$ has a dominating vertex, and Statement A fails for $\ell=1$. Moreover,*
$$\lim_{n\to\infty}\bigl(\mathrm{CDSO}(S_n^+)-\mathrm{CDSO}(H_n)\bigr)=c_0:=1+\sqrt2-\frac{\sqrt{13}+\sqrt{10}}{3}\approx 0.158271.$$

*Proof.* Write $\Delta_n=\mathrm{CDSO}(S_n^+)-\mathrm{CDSO}(H_n)$. By the left inequality of Lemma 2.1, every square root in the formula for $\mathrm{CDSO}(S_n^+)$ exceeds 1, so $\mathrm{CDSO}(S_n^+)>(n-3)+2+\sqrt2=n-1+\sqrt2$. By the right inequality of Lemma 2.1, applied with $x=n-2$ and $c\in\{1,9,4\}$,

$$\mathrm{CDSO}(H_n)\le (n-2)+\frac{\sqrt{13}+\sqrt{10}}{3}+\frac{(n-4)+9+4}{2(n-2)^2}.$$

Subtracting gives

$$\Delta_n>c_0-\frac{n+9}{2(n-2)^2}.$$

The function $n\mapsto (n+9)/(2(n-2)^2)$ is decreasing for $n>2$, and at $n=10$ it equals $19/128=0.1484375$. Using $\sqrt2>1.41421$, $\sqrt{13}<3.60556$ and $\sqrt{10}<3.16228$ we get $c_0>0.15826$. Hence $\Delta_n>0.15826-0.14844>0$ for every $n\ge 10$.

For the three remaining orders we evaluate the formulas of Lemma 3.1 in rigorous interval arithmetic with 50 significant digits. The resulting enclosures place $\Delta_7$, $\Delta_8$ and $\Delta_9$ inside the intervals $(0.01899,0.01900)$, $(0.06176,0.06177)$ and $(0.08777,0.08778)$, so all three are positive. The values are summarised in Table 1.

| $n$ | $\mathrm{CDSO}(S_n^+)$ | $\mathrm{CDSO}(H_n)$ | $\Delta_n$ |
|---|---|---|---|
| 5 | 5.711834 | 5.926100 | −0.214265 |
| 6 | 6.627691 | 6.685530 | −0.057839 |
| 7 | 7.577574 | 7.558578 | +0.018996 |
| 8 | 8.545008 | 8.483245 | +0.061763 |
| 9 | 9.522460 | 9.434689 | +0.087771 |
| 10 | 10.506079 | 10.401413 | +0.104665 |
| 100 | 100.419570 | 100.261617 | +0.157953 |

*Table 1. $\mathrm{CDSO}$ of $S_n^+$ and $H_n$, rounded to six decimals.*

This proves $\Delta_n>0$ for all $n\ge 7$. Since $H_n\in\mathcal{G}(n,1)$, every minimiser $G^*$ satisfies $\mathrm{CDSO}(G^*)\le \mathrm{CDSO}(H_n)<\mathrm{CDSO}(S_n^+)$. By Lemma 2.2, $S_n^+$ is the only member of the class with a dominating vertex, so $G^*$ has none.

For the limit, Lemma 2.1 gives $0<\mathrm{CDSO}(S_n^+)-(n-1+\sqrt2)\le (n+5)/(2(n-1)^2)$ and $0<\mathrm{CDSO}(H_n)-\bigl(n-2+(\sqrt{13}+\sqrt{10})/3\bigr)\le (n+9)/(2(n-2)^2)$. Both error terms tend to 0, so $\Delta_n\to c_0$. $\square$

**Remark 3.3.** The order bound in Theorem 3.2 is sharp for this family: $\Delta_5<0$ and $\Delta_6<0$. The exhaustive census of Section 5 shows more. For $n\le 6$, $S_n^+$ is the unique $\mathrm{CDSO}$ minimiser in $\mathcal{G}(n,1)$, so Statement A holds there, which is consistent with the small-order tests reported in [1]. For $7\le n\le 10$, $H_n$ is the unique $\mathrm{CDSO}$ minimiser in $\mathcal{G}(n,1)$. For $11\le n\le 13$ the unique minimiser is a different graph, which also has no dominating vertex (Table 3). Since Statement A holds for $\ell=1$ and every $n\le 6$, the bound $n\ge 7$ in Theorem 3.2 is best possible.

**Remark 3.4.** The mechanism is transparent. Moving a pendant vertex from the centre to $t$ lowers the weight of the edge between $t$ and its triangle neighbour $s$ from $w(2,2)=\sqrt2$ to $w(3,2)=\sqrt{13}/3$. It also replaces the near-unit weight $w(n-1,1)$ by $w(3,1)=\sqrt{10}/3$. For large $n$ the net change in $\mathrm{CDSO}$ is $(\sqrt{13}+\sqrt{10})/3-1-\sqrt2=-c_0<0$. In words, $\mathrm{CDSO}$ prefers an unbalanced edge of type $(3,1)$ to a perfectly balanced edge of type $(2,2)$, and a dominating vertex forces the cycle to carry a balanced edge.

## 4. Bicyclic graphs: the CDSO maximiser is not {2, 3}-degree

For $\ell=2$ we have $2(n-1+\ell)=2n+2\le 3n$ whenever $n\ge 2$, so by Lemma 2.3 the class $\mathcal{G}(n,2)$ is not excluded from Statement B for trivial reasons. We first determine the largest $\mathrm{CDSO}$ value attainable by a bicyclic graph with all degrees in $\{2,3\}$, and then exhibit a bicyclic graph with a pendant vertex that exceeds it.

**Lemma 4.1.** *Let $n\ge 5$ and let $G\in\mathcal{G}(n,2)$ have all of its degrees in $\{2,3\}$. Then $G$ has exactly two vertices of degree 3, say $u$ and $v$, and*
$$\mathrm{CDSO}(G)=\begin{cases}(n-3)\sqrt2+\dfrac{4\sqrt{13}}{3}, & \text{if } uv\in E(G),\\[2mm] (n-5)\sqrt2+2\sqrt{13}, & \text{if } uv\notin E(G).\end{cases}$$
*In particular,*
$$\max\{\,\mathrm{CDSO}(G):G\in\mathcal{G}(n,2),\ d(x)\in\{2,3\}\ \forall x\in V(G)\,\}=(n-3)\sqrt2+\frac{4\sqrt{13}}{3},$$
*and the maximum is attained, for instance, by the theta graph formed by two adjacent vertices of degree 3 joined by two further internally disjoint paths of lengths 2 and $n-2$.*

*Proof.* Let $n_3$ be the number of vertices of degree 3. The degree sum gives $2(n+1)=2(n-n_3)+3n_3=2n+n_3$, so $n_3=2$. Every edge is of type $(2,2)$, $(2,3)$ or $(3,3)$, with weights $\sqrt2$, $\sqrt{13}/3$ and $\sqrt2$ respectively. If $uv\in E(G)$, then the edges at $u$ or $v$ are $uv$ itself and four edges of type $(2,3)$. The remaining $n+1-5=n-4$ edges are of type $(2,2)$, giving $\mathrm{CDSO}(G)=\sqrt2+4\sqrt{13}/3+(n-4)\sqrt2$. If $uv\notin E(G)$, there are six edges of type $(2,3)$ and $n-5$ of type $(2,2)$. The first value exceeds the second by $2\sqrt2-2\sqrt{13}/3>0$, since $9\cdot 2>13$. The theta graph described has $n$ vertices, $n+1$ edges, degrees in $\{2,3\}$ and adjacent vertices of degree 3. $\square$

**Construction.** For $n\ge 5$ let $k=n-4\ge 1$. Let $G_n$ be the graph with vertex set $\{a,b,c,p,x_1,\dots,x_k\}$ and edge set

$$E(G_n)=\{ab,\ ac,\ bc,\ ap,\ bx_1,\ x_kc\}\cup\{x_ix_{i+1}:1\le i\le k-1\}.$$

Thus $G_n$ is a triangle $abc$ with a pendant vertex $p$ attached to $a$, and a path $b\,x_1\cdots x_k\,c$ of length $k+1$ joining the other two triangle vertices. It is connected, with $n$ vertices and $6+(k-1)=n+1$ edges, so $G_n\in\mathcal{G}(n,2)$. Its degrees are $d(a)=d(b)=d(c)=3$, $d(p)=1$ and $d(x_i)=2$. In particular, its minimum degree is 1. For $n=5$ the graph $G_5$ is $K_4$ minus an edge, together with a pendant vertex attached to one of the two vertices of degree 2.

**Theorem 4.2.** *For every $n\ge 5$,*
$$\mathrm{CDSO}(G_n)-\max_{\substack{G\in\mathcal{G}(n,2)\\ d(V(G))\subseteq\{2,3\}}}\mathrm{CDSO}(G)\;=\;\sqrt2+\frac{\sqrt{10}}{3}-\frac{2\sqrt{13}}{3}\;\approx\;0.064605\;>\;0.$$
*Consequently, for every $n\ge 5$, no graph maximising $\mathrm{CDSO}$ over $\mathcal{G}(n,2)$ has all of its degrees in $\{2,3\}$, and Statement B fails for $\ell=2$ and every $n\ge 5$.*

*Proof.* The edges of $G_n$ are $ab$, $ac$ and $bc$ of type $(3,3)$, $ap$ of type $(3,1)$, $bx_1$ and $x_kc$ of type $(3,2)$, and the $k-1=n-5$ path edges of type $(2,2)$. Hence

$$\mathrm{CDSO}(G_n)=3\sqrt2+\frac{\sqrt{10}}{3}+\frac{2\sqrt{13}}{3}+(n-5)\sqrt2=(n-2)\sqrt2+\frac{\sqrt{10}}{3}+\frac{2\sqrt{13}}{3}.$$

Subtracting the maximum in Lemma 4.1 gives the displayed constant, which does not depend on $n$. To see that it is positive without numerics, note that $3\sqrt2+\sqrt{10}>2\sqrt{13}$ is equivalent, after squaring both positive sides, to $28+6\sqrt{20}>52$, that is, to $\sqrt{20}>4$, which holds because $20>16$. Finally, a maximiser $G^*$ satisfies $\mathrm{CDSO}(G^*)\ge \mathrm{CDSO}(G_n)$, which exceeds the $\mathrm{CDSO}$ of every bicyclic graph whose degrees lie in $\{2,3\}$. Hence some vertex of $G^*$ has degree outside $\{2,3\}$. $\square$

**Remark 4.3.** The census of Section 5 shows that $G_n$ is in fact the unique $\mathrm{CDSO}$ maximiser in $\mathcal{G}(n,2)$ for $n\in\{5,7,8,9,10\}$. For $n=6$ the unique maximiser has degree sequence $(3,3,3,3,1,1)$ and $\mathrm{CDSO}$ $9.179253$, which exceeds $\mathrm{CDSO}(G_6)\approx 9.114648$. In every case with $5\le n\le 10$ the maximiser has maximum degree 3 and minimum degree 1. Thus the upper half of Statement B (maximum degree in $\{2,3\}$) survives in this range, while the lower half (minimum degree in $\{2,3\}$) fails.

**Remark 4.4.** The mechanism mirrors Remark 3.4. Relative to the best $\{2,3\}$-degree graph, $G_n$ converts one edge of type $(2,3)$ into an edge of type $(3,3)$ and one edge of type $(2,3)$ into a pendant edge of type $(3,1)$. The net change is $(\sqrt2-\sqrt{13}/3)+(\sqrt{10}/3-\sqrt{13}/3)=\sqrt2+\sqrt{10}/3-2\sqrt{13}/3>0$: the gain from one more balanced edge outweighs the loss from one pendant edge.

## 5. Computational census

To locate the failures of Statements A and B at small orders, and to test their $\mathrm{HSO}$ halves, we computed both indices for every connected graph with at most 8 vertices, and for larger orders when $\ell\le 3$.

**Method.** Two independent enumerations were used, and they agree on every value reported below.

1. *Catalogue enumeration.* Graphs with at most 7 vertices were taken from the complete catalogue of Read and Wilson [4], in the implementation distributed with NetworkX [12]. Every graph on 8 vertices arises, up to isomorphism, by adding a vertex to some graph on 7 vertices and joining it to a subset of the existing vertices. We generated all $1{,}044\times 2^7=133{,}632$ such extensions and retained the connected ones. Repetitions up to isomorphism do not affect extremal values.
2. *Spanning-tree enumeration.* Every connected graph of cyclomatic number $\ell$ is a spanning tree together with $\ell$ further edges. For each pair $(n,\ell)$ we took every non-isomorphic tree on $n$ vertices and added every $\ell$-subset of its non-edges. For each extremal value, this enumeration also lists all extremal graphs up to isomorphism, which is the basis of the uniqueness statements below.

For each class $\mathcal{G}(n,\ell)$ we recorded three things: the minimum of $\mathrm{CDSO}$ over graphs with and without a dominating vertex, the maximum of $\mathrm{CDSO}$ over the class and over its members with all degrees in $\{2,3\}$, and the corresponding quantities for $\mathrm{HSO}$. The indices were evaluated in IEEE double precision, with values within $10^{-9}$ treated as ties. The smallest gap that decides any entry of Table 2 is $4.9\times 10^{-4}$, at $(n,\ell)=(8,3)$.

**Results for $n\le 8$.** Table 2 lists the $\mathrm{CDSO}$ data for $5\le n\le 8$ and $1\le\ell\le 4$, together with the class $(8,5)$. Column A records whether the $\mathrm{CDSO}$ half of Statement A holds, that is, whether some graph with a dominating vertex attains the minimum. Column B records whether some graph with all degrees in $\{2,3\}$ attains the maximum. B is not defined for $\ell=1$, and is marked vacuous where Lemma 2.3 excludes all such graphs.

| $n$ | $\ell$ | min, dominating | min, no dominating | A | max | max, degrees in $\{2,3\}$ | B |
|--|--|------|------|----|------|------|-----|
| 5 | 1 | 5.711834 | 5.926100 | holds | 7.071068 | 7.071068 | — |
| 5 | 2 | 6.920545 | 7.211103 | holds | 7.700434 | 7.635829 | **fails** |
| 5 | 3 | 8.122417 | 9.474769 | holds | 9.474769 | 9.474769 | holds |
| 5 | 4 | 10.064495 | none | holds | 10.656854 | none | vacuous |
| 6 | 1 | 6.627691 | 6.685530 | holds | 8.485281 | 8.485281 | — |
| 6 | 2 | 7.763565 | 7.947902 | holds | 9.179253 | 9.050042 | **fails** |
| 6 | 3 | 8.885630 | 8.944272 | holds | 10.953587 | 10.888982 | **fails** |
| 6 | 4 | 10.030477 | 10.886350 | holds | 12.727922 | 12.727922 | holds |
| 7 | 1 | 7.577574 | 7.558578 | **fails** | 9.899495 | 9.899495 | — |
| 7 | 2 | 8.671301 | 8.741143 | holds | 10.528861 | 10.464256 | **fails** |
| 7 | 3 | 9.745818 | 9.800072 | holds | 12.303196 | 12.303196 | holds |
| 7 | 4 | 10.840004 | 10.770330 | **fails** | 13.717409 | 13.717409 | holds |
| 8 | 1 | 8.545008 | 8.483245 | **fails** | 11.313708 | 11.313708 | — |
| 8 | 2 | 9.612310 | 9.618261 | holds | 11.943075 | 11.878470 | **fails** |
| 8 | 3 | 10.656358 | 10.655871 | **fails** | 13.717409 | 13.717409 | holds |
| 8 | 4 | 11.717403 | 11.669421 | **fails** | 15.196228 | 15.131623 | **fails** |
| 8 | 5 | 12.797772 | 12.649111 | **fails** | 16.970563 | 16.970563 | holds |

*Table 2. Extremal values of $\mathrm{CDSO}$ over $\mathcal{G}(n,\ell)$, rounded to six decimals. "Dominating" restricts to graphs with a dominating vertex.*

The census over all classes with $n\le 8$ and $\ell\ge 1$, not only those shown, gives three conclusions.

1. The $\mathrm{CDSO}$ half of Statement A holds for every class with $n\le 6$, which explains why small-order tests supported it. It fails in exactly six classes with $n\le 8$: $(7,1)$, $(7,4)$, $(8,1)$, $(8,3)$, $(8,4)$ and $(8,5)$. The unicyclic failures $(7,1)$ and $(8,1)$ are realised by $H_7$ and $H_8$.
2. Within the range $\ell\le n/2+1$, the $\mathrm{CDSO}$ half of Statement B fails in exactly six classes: $(5,2)$, $(6,2)$, $(6,3)$, $(7,2)$, $(8,2)$ and $(8,4)$. In each of them the maximiser has maximum degree 3 and minimum degree 1, so it is the minimum-degree requirement that breaks.
3. In every class with $n\le 8$ and $\ell\le n/2+1$, every $\mathrm{CDSO}$ maximiser has maximum degree at most 3.

**Results for larger orders.** The spanning-tree enumeration was extended to $\ell=1$ with $n\le 13$, to $\ell=2$ with $n\le 10$, and to $(n,\ell)=(9,3)$. Table 3 gives the unicyclic minimisers, each of which is unique up to isomorphism.

| $n$ | min $\mathrm{CDSO}$ over $\mathcal{G}(n,1)$ | degree sequence of the unique minimiser | minimiser is $H_n$ |
|---|---|---|---|
| 7 | 7.558578 | $(5,3,2,1^4)$ | yes |
| 8 | 8.483245 | $(6,3,2,1^5)$ | yes |
| 9 | 9.434689 | $(7,3,2,1^6)$ | yes |
| 10 | 10.401413 | $(8,3,2,1^7)$ | yes |
| 11 | 11.375091 | $(8,4,2,1^8)$ | no |
| 12 | 12.326720 | $(6,6,2,2,1^8)$ | no |
| 13 | 13.294154 | $(7,6,2,2,1^9)$ | no |

*Table 3. $\mathrm{CDSO}$ minimisers over $\mathcal{G}(n,1)$ for $7\le n\le 13$. The exponent denotes repetition.*

None of the minimisers in Table 3 has a dominating vertex, as Theorem 3.2 requires. For $\ell=2$, the graph $G_n$ of Section 4 is the unique $\mathrm{CDSO}$ maximiser in $\mathcal{G}(n,2)$ for $n\in\{5,7,8,9,10\}$, but not for $n=6$. Statement A also fails for $\ell=2$ at $n=9$ and $n=10$. There the minimum of $\mathrm{CDSO}$ over graphs with a dominating vertex is $10.572165$ and $11.543504$, against $10.539237$ and $11.474366$ over graphs without one. It fails as well at $(n,\ell)=(9,3)$, with $11.595594$ against $11.571893$.

**The HSO halves.** In contrast, the $\mathrm{HSO}$ halves of both statements are consistent with every computation above. In every class with $4\le n\le 8$ and $\ell\ge 1$, and in every larger class we examined, every $\mathrm{HSO}$ maximiser has a dominating vertex. In every class with $\ell\ge 2$ that contains a graph with all degrees in $\{2,3\}$, every $\mathrm{HSO}$ minimiser has all of its degrees in $\{2,3\}$. For $\ell\le 2$ these facts are theorems of Das and Ahmad [13]. For unicyclic graphs, they proved that $S_n^+$ is the unique $\mathrm{HSO}$ maximiser. For bicyclic graphs, they proved that the $\mathrm{HSO}$ minimisers are exactly the graphs consisting of two vertex-disjoint cycles joined by an edge or of two cycles sharing an edge, all of whose degrees lie in $\{2,3\}$. They also proved that the unique $\mathrm{HSO}$ maximiser is $K_4-e$ with $n-4$ pendant vertices attached to a vertex of degree 3, which is a dominating vertex.

## 6. Concluding remarks and open problems

We have shown that the two $\mathrm{CDSO}$ statements recorded in [1] are false, each for infinitely many orders. Both counterexamples come from the same feature of the index. Because $w(x,y)$ depends only on the ratio of the end-degrees, $\mathrm{CDSO}$ values a perfectly balanced edge at $\sqrt2$, while a pendant edge at a vertex of degree 3 falls only $\sqrt2-\sqrt{10}/3\approx 0.360$ below that. A dominating vertex makes almost every edge unbalanced, which is what Statement A anticipates. In the unicyclic case it also forces the cycle to carry a balanced edge, and for $n\ge 7$ this costs more than it saves. Conversely, Statement B overlooks that one pendant edge can pay for an additional balanced edge of type $(3,3)$.

The $\mathrm{HSO}$ halves of both statements, and the upper half of Statement B, may well be true in general. We record the following problems.

**Problem 6.1.** Determine the graphs minimising $\mathrm{CDSO}$ over $\mathcal{G}(n,1)$. By Table 3, the minimiser is $H_n$ for $7\le n\le 10$ but has two vertices of large degree for $11\le n\le 13$. What is its structure for large $n$?

**Problem 6.2.** Determine the graphs maximising $\mathrm{CDSO}$ over $\mathcal{G}(n,2)$. Is $G_n$ the unique maximiser for every $n\ge 7$? This holds for $7\le n\le 10$, and also for $n=5$, but not for $n=6$.

**Problem 6.3** (a corrected form of Statement B). Is it true that, for $2\le\ell\le n/2+1$, every graph maximising $\mathrm{CDSO}$ over $\mathcal{G}(n,\ell)$ has maximum degree 3? This holds for every such class with $n\le 8$, but Section 4 shows that the minimum degree may equal 1.

**Problem 6.4.** For $\ell\ge 3$, prove or disprove the $\mathrm{HSO}$ halves of Statements A and B:

1. every graph maximising $\mathrm{HSO}$ over $\mathcal{G}(n,\ell)$ has a dominating vertex;
2. if $\ell\le n/2+1$, every graph minimising $\mathrm{HSO}$ over $\mathcal{G}(n,\ell)$ has all of its degrees in $\{2,3\}$.

Both hold for $n\le 8$, and for $\ell\le 2$ they follow from [13].

**Problem 6.5.** Is it true that, for every fixed $\ell\ge 1$ and all sufficiently large $n$, no graph minimising $\mathrm{CDSO}$ over $\mathcal{G}(n,\ell)$ has a dominating vertex? Theorem 3.2 settles $\ell=1$. Our computations show such failures for $\ell=2$ at $n\in\{9,10\}$, for $\ell=3$ at $n\in\{8,9\}$, for $\ell=4$ at $n\in\{7,8\}$ and for $\ell=5$ at $n=8$.

## Data availability

All computations in this paper are reproduced by two Python scripts that accompany this preprint. Both require only Python 3.9 or later; the second also uses SymPy and mpmath.

1. `verify_cdso_counterexamples.py` runs in about four seconds. It performs the catalogue enumeration and regenerates Tables 1 and 2. It also checks the closed forms of Lemma 3.1 and of $\mathrm{CDSO}(G_n)$ against direct computation on the constructed graphs, and verifies Theorem 3.2 for all $7\le n\le 20{,}000$ in 60-digit decimal arithmetic.
2. `independent_check.py` was written separately and runs in a few minutes. It performs the spanning-tree enumeration and produces Table 3 and the data for larger orders. It also verifies the closed forms symbolically, encloses $\Delta_5,\dots,\Delta_9$ and $c_0$ by interval arithmetic, and checks the algebraic identities used in the proofs of Lemma 4.1 and Theorem 4.2.

## Declaration of generative AI and AI-assisted technologies in the writing process

During the preparation of this work the author used Claude (Anthropic) to carry out the graph enumerations reported in Section 5, to write the two verification scripts described under Data availability, and to prepare a first draft of the manuscript. The author reviewed and edited the content as needed and takes full responsibility for the content of the publication.

## References

1. A. M. Albalahi, S. Das, A. Ali, J. Barman, A. E. Hamza, On the hyperbolic Sombor index and its counterpart, preprint, arXiv:2510.24809 [math.CO] (2025).
2. K. C. Das, A. Ali, On the augmented Sombor index of graphs, preprint, arXiv:2512.00618 [math.CO] (2025).
3. J. Barman, S. Das, Geometric approach to degree-based topological index: hyperbolic Sombor index, *MATCH Commun. Math. Comput. Chem.* **95** (2026) 63–94.
4. R. C. Read, R. J. Wilson, *An Atlas of Graphs*, Oxford University Press, Oxford, 1998.
5. K. C. Das, R. Harshini, S. Elumalai, Resolving the conjecture of tricyclic graphs minimizing the diminished Sombor index, *MATCH Commun. Math. Comput. Chem.* **95** (2026) 891–900.
6. I. Gutman, Geometric approach to degree-based topological indices: Sombor indices, *MATCH Commun. Math. Comput. Chem.* **86** (2021) 11–16.
7. F. Movahedi, I. Gutman, I. Redžepović, B. Furtula, Diminished Sombor index, *MATCH Commun. Math. Comput. Chem.* **95** (2026) 141–162.
8. B. Khanra, S. Das, Euler Sombor index of trees, unicyclic and chemical graphs, *MATCH Commun. Math. Comput. Chem.* **94** (2025) 525–548.
9. R. Todeschini, V. Consonni, *Molecular Descriptors for Chemoinformatics*, Wiley-VCH, Weinheim, 2009.
10. B. Furtula, M. S. Oz, Complementary topological indices, *MATCH Commun. Math. Comput. Chem.* **93** (2025) 247–263.
11. N. Trinajstić, *Chemical Graph Theory*, 2nd ed., CRC Press, Boca Raton, 1992.
12. A. A. Hagberg, D. A. Schult, P. J. Swart, Exploring network structure, dynamics, and function using NetworkX, in: *Proceedings of the 7th Python in Science Conference (SciPy 2008)*, Pasadena, 2008, pp. 11–15.
13. K. C. Das, S. Ahmad, On hyperbolic Sombor index of graphs, *MATCH Commun. Math. Comput. Chem.* **96** (2026) 513–544.
