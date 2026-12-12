# MST Blitz Solver (Pinter)

Fast exact minimum-spanning-tree solver in pure Python 3.13 (standard library
only), entered in the make.fun bounty
[Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

`main.py` reads the graph file from the input directory (`MAKEFUN_INPUT_DIR`,
else `/input`) and writes the MST total weight — or `-1` when the graph is
disconnected — to the matching `.out` file in the output directory
(`MAKEFUN_OUTPUT_DIR`, else `/output`).

Approach: packed-integer Kruskal (each edge packed as `w << 32 | u << 16 | v`
so sorting compares plain ints, weights exact at any magnitude) with iterative
union-find (path halving, union by size) and early exit; a dense Prim O(n^2)
branch for small dense graphs, chosen by measurement.

![competition](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)
![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/thanhnguyenlvs/mst-blitz-solver-pinter/rank.svg)
![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/thanhnguyenlvs/mst-blitz-solver-pinter/reward.svg)
