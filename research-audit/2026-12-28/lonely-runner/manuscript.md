---
title: "LemmaPilot: Evolving Interfaces for Composable Proof Pieces"
subtitle: "Proposed version 2 companion supplement: exact endpoint search and shifted-strip certificates for a Lonely Runner subfamily"
author: "Ilakkuvaselvi Manoharan (proposed byline), Independent Researcher"
date: "28 December 2026 | Author-review draft, not a new publication"
geometry: margin=0.86in
fontsize: 11pt
colorlinks: true
urlcolor: blue
---

**ORCID:** 0009-0008-8073-5416. **Research ID:** LP-LR-SUP-20261228. This is a self-contained proposed technical supplement to the existing v1 LemmaPilot paper [1], not a new theorem announcement or a replacement of its prior versions.

## Abstract

For the unit-circle Lonely Runner clearance problem, we explain two existing proof pieces and their composition: an exact fixed-tuple endpoint criterion at radius $1/19$, and a restricted existence argument for fourteen consecutive positive integer speeds $m,\ldots,m+13$, three additional speeds from a specified 104-element set, and one unrestricted positive integer speed, with $m\ge3069$. We reconstruct the case split from the archived source, distinguish a previously verified generated Lean declaration from the unverified general conjecture, and reproduce finite rational checks. The supplement records limitations, version discrepancies and potentially superseding literature. It is a reproducibility and proof-interface account, not a priority claim, a proof of the full reduction, or evidence of performance improvement.

## 1. Definitions and objectives

For real $x$, set $\|x\|=\inf_{z\in\mathbb Z}|x-z|$. For a nonempty finite list $V$ of positive integer speeds, a witness is $t\ge0$ with $\|tv\|\ge\delta=1/19$ for every $v\in V$. There are at most eighteen moving speeds in the block-plus-four model (plus the observer); repetitions do not affect clearance. The original conjecture asks for the appropriate $1/(n+1)$ radius for arbitrary $n$ positive speeds after normalization; here the radius is fixed. The proposed objectives are (i) establish fixed-input search completeness, (ii) audit the restricted shifted-strip existence argument and (iii) isolate the remaining proof obligation within this method.

The historical reduction [2], attributed to the contributors of its parent counting reduction, asks for the block $V(m,a,b,c,d)=(m,\ldots,m+13,a,b,c,d)$ with $m\ge1018$, positive integer extras, and $1/a+1/b+1/c+1/d\ge2/25$. That last premise places no common-strip constraint on three extras. It is not an assumption of our narrower shifted-strip result. The reduction's universal statement has not been established by the archived work.

## 2. Exact fixed-input endpoint criterion (LP-LR-E1)

**Proposition 1 (existing theorem).** For a nonempty list $V$ of positive integers, a witness exists if and only if there are $w\in V$ and $0\le k<w$ such that, with $q=19w$, $a=19k+1$,
$$q\le19((av)\bmod q)\le18q\quad\text{for every }v\in V.$$

**Proof.** The good intervals of speed $v$ have endpoints $(j+\delta)/v$ and $(j+1-\delta)/v$ for integers $j$. Periodicity for integer speeds allows any witness to be taken in $[0,1)$; since $\delta>0$ it is not the zero endpoint. Choose, for each speed, the closed good interval containing the witness. The maximum of their finitely many left endpoints is no larger than the witness and lies in every chosen interval, including the case of a singleton intersection. This maximum comes from an anchor $w$ and some integer $0\le k<w$. At a rational time $a/q$, the distance to the nearest integer is $\min(r,q-r)/q$ where $r=(av)\bmod q$. The two inequalities in the proposition are precisely the clearance condition; conversely a certificate implies a witness. End proof.

Thus the algorithm tries at most $\sum_{w\in\mathrm{distinct}(V)}w$ candidate endpoints, each requiring a finite number of integer comparisons. It is complete for a fixed list, not a proof that every list passes. Nor does there exist a uniform denominator cap for all inputs: for each positive integer $C$, choosing $m=1018\,C!$ forces $m$ to be divisible by every $1\le q\le C$. Every time $a/q$ then gives zero clearance for $m$, even with extras $1,2,3,19$ satisfying the reciprocal premise. This is an obstruction to a bounded-grid search, not an obstruction to loneliness.

## 3. Shifted-strip restricted existence (LP-LR-S1)

Define $B=20/361$, $U=9/152$ and
$$S=\{v\in\mathbb N:1\le v\le218,\ 9v\le8(19\lfloor(20v-19)/361\rfloor+18)\}.$$
Every $v\in S$ clears the whole closed strip $[B,U]$. Indeed set $j=\lfloor(20v-19)/361\rfloor$. The defining inequalities say $vB\ge j+\delta$ and $vU\le j+1-\delta$, so each intervening phase lies in that good band. The archived finite count is 104. In a new exact rational check, the length condition $v(U-B)\le1-2\delta$ first bounds any entire-strip speed by 234; testing the possible laps for $219\le v\le234$ finds none. The bound 218 used in the Lean membership definition is therefore consistent with the direct finite enumeration, not a consequence of length alone.

**Proposition 2 (existing restricted theorem).** If $m\ge3069$, $a,b,c\in S$ and $d\in\mathbb N_{>0}$, then $V(m,a,b,c,d)$ admits a witness at clearance $1/19$.

**Anchor lemma.** If $[L,R]\subset[B,U]$ has $R-L\ge1/m$, select an integer $j=\lceil mL-\delta\rceil$ and set $t=(j+\delta)/m$. Then $L\le t\le R$ and the phase of $m+i$ is $j+\delta+it$ for $0\le i<14$. Since $13U\le 1-2\delta$, every such phase stays in one good band. For an entire window of length $\ell$, choose the anchor instead in $[B,U-\ell]$; the upper phase increase is bounded by $13U+(m+13)\ell$.

**Case A: fast fourth speed**, $19d\ge16(m+13)$. Set $\ell=1/[8(m+13)]$. The interval $[B,U-\ell]$ has width at least $1/m$ (already true using $m\ge1018$ and $\ell\le1/8144$). Since $13U+1/8\le1-2\delta$, the entire anchored interval clears the fourteen block speeds and the three compatible extras. The $d$-phase traverses at least $d\ell\ge2/19$. Every closed phase arc of length $2\delta$ meets the good set: each connected bad interval is open and has length $2\delta$. Consequently the window contains a time also clearing $d$.

**Case B: moderate fourth speed**, $d\ge400$ and $19d<16(m+13)$. The interval-width inequality $1/d+1/m\le U-B$ follows from the stronger numerical comparison $1/400+1/1018\le U-B$. Choose $j=\lceil dB-\delta\rceil$, so $L=(j+\delta)/d$ belongs to $[B,B+1/d]$. The interval $[L,L+1/m]$ lies within the strip. Moreover $d/m\le 17/19$ because $16(m+13)\le17m$ for $m\ge1018$. Thus the whole interval is $d$-good. The anchor lemma gives a time clearing the consecutive block as well.

**Case C: small fourth speed**, $1\le d<400$ not covered by A. For every such $d$ the existing finite certificate checks a $0\le j<25$ for which
$$\min(U,(j+1-\delta)/d)-\max(B,(j+\delta)/d)\ge1/3069.$$
The resulting interval is $d$-good and at least $1/m$ wide, so the anchor lemma applies. This finite comparison is reproduced using exact fractions in the accompanying script. These three cases exhaust positive integer $d$. End proof.

The threshold $3069$ is sufficient for this particular uniform-width route. The smallest maximum lap overlap among $d=1,\ldots,399$ is $2/6137$ at $d=17$. This is not a proof that smaller block starts generally fail.

## 4. Evidence, dependencies and reproducibility

The proof-interface dependency graph is: good-band clearance and ceiling sampling $\to$ fourteen-speed anchor $\to$ three fourth-speed cases $\to$ shifted-strip witness. The fixed-input endpoint criterion is a separate exact certification path. The source commit is the public LemmaPilot-evidence snapshot `05f48c3cb47125fac13cec341cde7a80f1959b06` [3]. The original generated assembly observation [4] records `verified`, Lean 4.33.1 and three foundational axioms (propext, Classical.choice, Quot.sound). Its generated source SHA-256, recomputed during this audit, is `8c0e77089af56f3c14379ce47b54429865c18c2cf52333b4e7b71e5f60e2eb4c`. The diagnostic names the exact final declaration `LemmaPilotFit.export_right_witness : ShiftedAnyFourth`, whose hypotheses are precisely $m\ge3069$, three compatible extras and $d>0$. All six named exported declarations have axiom reports. The individual `LonelyRunner.EndpointGrid.certificate_iff` also has an original axiom report. The count theorem and intermediate providers are visible in source; the count is independently replayed here, but no fresh kernel run is claimed. No separate Mathlib revision was verified from that observation's metadata; preserve the original environment before a new compiler check.

The new independent Python replay uses fractions and exact modular arithmetic. It checks 104 strip members, all 399 small-band cases (up to 25 candidate laps each), four regime inequalities and 350 original-strip exceptional fourth-speed certificates for starts 1018 through 1367, plus four listed endpoint witnesses. Examples: $m=1018$, extras $(19,38,57,17)$, witness $1/323$; $m=3069$, extras $(19,38,57,100000)$, witness $143/361$. The replay is not a general search over all starts or all triples, and is not a Lean kernel check. Run `python3 replay.py` in this supplement directory.

## 5. Literature, novelty and residual obligations

The 2025 survey by Perarnau and Serra [5] reviews progression families and bounded-speed reductions. Tao [6] gives quantitative and finite-size reductions, and Kravitz [7] studies the loneliness spectrum and the pair-based optimization approach. Our fixed-radius endpoint certificate is an elementary closed-interval observation in this context; it is not presented as a novel general algorithm theorem. The latest literature screen also found computer-assisted reports for increasingly large runner counts, including the thirteen-runner arXiv preprint [8] and a report of a nineteen-runner result attributed to Silver [9]. The latter primary DOI could not be resolved during this audit, so its verification, assumptions and independent review are not established here. If valid for eighteen distinct moving speeds plus an observer, it subsumes the existence conclusion for this subfamily. Accordingly the value of this supplement is the inspectable proof-interface and exact-witness method, not establishing a new global runner-count record.

The residual obligation LP-LR-H1 is to find a witness for each arbitrary positive extra tuple satisfying the exact historical reciprocal premise, or establish a faithful covering reduction to existing reviewed results; the three-extra strip condition has not been derived from that premise. LP-LR-H2 is a reproducible exact dependency-pinned clean build of the historical assembly, including declared mathematical interfaces, plus independent human review and a current literature comparison. Do not claim that closing a software wiring graph discharges external mathematical assumptions. The unrestricted Lonely Runner conjecture is not solved by this work. No upstream proof-checker acceptance, peer review, new DOI or performance gain is claimed.

## Disclosure and versioning

The historical project and author are identified in the public source. This explanatory supplement, literature screen and exact replay were prepared with substantial generative AI assistance (ChatGPT/Codex); literature and mathematics were analyzed by the agent, not independently reviewed by the human author in this run. No AI is listed as an author. The existing SciLayer and alphaXiv v1 editions differ in the case-study scope described (104 versus 65 eligible extras), so they cannot be presumed byte-identical. The previously cited Zenodo DOI is 10.5281/zenodo.25015176; its live metadata and version files could not be retrieved. Use this supplement only for a possible revision of the existing work, after the original edition, rights and human research basis are verified. Preserve prior licenses; no external submission or new license grant is made here.

## References

[1] I. Manoharan, *LemmaPilot: Evolving Interfaces for Composable Proof Pieces* (2026), SciLayer v1, [article](https://sci-layer.vercel.app/articles/lemmapilot-proof-pieces); alphaXiv AI Track v1, [article](https://www.alphaxiv.org/abs/2612.lemmapilot-composable-proof-pieces). Earlier deposit DOI reported there: [10.5281/zenodo.25015176](https://doi.org/10.5281/zenodo.25015176).

[2] Public [supporting research PR 251064](https://github.com/lefttosolve2/open-math-agents/pull/251064), not a solution submission; see the target and [parent reduction 224320](https://github.com/lefttosolve2/open-math-agents/pull/224320).

[3] Public [pinned Lonely Runner code](https://github.com/ilakkmanoharan/LemmaPilot-evidence/tree/05f48c3cb47125fac13cec341cde7a80f1959b06/activity/lonely-runner) and [proof-piece catalog](https://github.com/ilakkmanoharan/LemmaPilot-evidence/tree/05f48c3cb47125fac13cec341cde7a80f1959b06/pieces/lonely-runner).

[4] Original [verified assembly receipt, 9 December 2026](https://github.com/ilakkmanoharan/LemmaPilot-evidence/blob/05f48c3cb47125fac13cec341cde7a80f1959b06/pieces/lonely-runner/observations/runs/20261209T141214Z-f5555e47262b497586e616d3b9204f2b.json).

[5] G. Perarnau and O. Serra, *The Lonely Runner Conjecture turns 60*, Computer Science Review 58 (2025), 100798. [DOI](https://doi.org/10.1016/j.cosrev.2025.100798).

[6] T. Tao, *Some remarks on the lonely runner conjecture*, [arXiv:1701.02048](https://arxiv.org/abs/1701.02048).

[7] N. Kravitz, *Barely lonely runners and very lonely runners*, [arXiv:1912.06034](https://arxiv.org/abs/1912.06034).

[8] *Eleven, twelve, and thirteen lonely runners*, [arXiv:2604.23906](https://arxiv.org/abs/2604.23906), computer-assisted preprint.

[9] D. H. Silver, *The Lonely Runner Conjecture for 19 Runners and Unconditional Lean 4 Companion Theorems*, reported Zenodo DOI 10.5281/zenodo.24822931, as bibliographically recorded in [MathWorld, updated 22 December 2026](https://mathworld.wolfram.com/LonelyRunnerConjecture.html). Primary record not accessible in this audit; reported result only.
