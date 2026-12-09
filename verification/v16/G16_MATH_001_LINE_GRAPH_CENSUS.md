# G16-MATH-001 — Exact line-graph signature census (2026-12-09)

Status: finite machine-checked research evidence; candidate new minimality results, NOVELTY_UNKNOWN; independent specialist review pending. Not canonical admission, not proof of Garden-specific advantage.

## Target and provenance

For a finite simple connected graph G, let c=|E|-|V|+1, L(G) be its line graph, H its 2-core, and s(X)=n_positive(A(X))-n_negative(A(X)). Test (i) s(L(G)) <= max(0,s(L(H))) and (ii) 2s(L(G)) <= c+1. The first is already refuted by Andrea and Marco Paone, *Line-Graph Signature Beyond the 2-Core*, v1.3, 30 July 2026, Theorems 4.1–4.2 and Remark 4.3, https://aletheia-technologies.it/research/line-graph-signature-beyond-the-2-core/reader/ ; DOI https://doi.org/10.5281/zenodo.21570994. Their stated gap is exact exclusion at order nine, not discovery of the existing counterexamples. The second is a separate inequality; do not infer universality from finite checks.

Triage: exact verifier and finite structured space supported; explicit dated gap and feasible computation supported; current search saturation/priority not exhaustively known. Treat as feasibility pilot, not a scored matched-arm evaluation. GSL-compatible mapping: THING graph/core, VALUE order/cyclomatic number/signature, RULE inequalities and incidence identity, CLAIM finite exclusion, CONTEXT connected/simple/bounded domain, ACTION enumeration/check, EVENT executed census, TIME source and run date. REASON/REP: incidence reduction; GCSC/Search: finite coverage; PROOF: exact tests; Research/GSL-KR: source/receipt linkage. No executable full Garden runtime or full catalogue audit.

## Results

| n | Graphs | 2-core violations | Cyclomatic violations |
|---:|---:|---:|---:|
| 1–7 | 996 | 0 | 0 |
| 8 | 11,117 | 0 | 0 |
| 9 | 261,080 | 0 | 0 |
| 10, c<=2 only | 3,441 | 0 | 0 |

Total through n=9: 273,193; total across disjoint tested domains: 276,634. Order 1 uses empty line-graph signature zero. Counts through n=9 match OEIS A001349 (https://oeis.org/A001349). These counts and the generation argument support coverage, but are not independent validation of the implementation.

Candidate conclusions: minimum order of a violation of (i) is 10 globally and 11 when c=2. Lower exclusions follow from the census; upper bounds are the published witnesses, not newly invented constructions. The c<=2 order-ten test is stronger than required for the second minimum. No claim about all graphs at order ten, nor about universal validity of (ii).

## Reproduce

Run from this directory:

    g++ -O2 -std=c++17 -Wall -Wextra garden_exact_graph_census.cpp -o /tmp/garden_census
    /tmp/garden_census > /tmp/census.out
    diff -u <(head -10 garden_exact_graph_census_results.txt) /tmp/census.out

Keep assertions enabled. Original census rerun on 2026-12-09 with GCC 14.2.0, elapsed 9.18 s, exit 0 and exact agreement on all ten census lines. Runtime excludes development and literature work. Source SHA-256 bfa0b34a76f33c9c641201744cbc5669ccce2aea410164e9c39f1118872f95a2; results SHA-256 42c615095d39cf08e64f391194b483e9d154abd1494a7142cb35490e41917394. The final four lines of the original results are separate witness checks, not stdout of the C++ census.

Coverage argument: every connected graph of order n>=2 has a vertex whose removal leaves a connected graph (e.g. a leaf of a spanning tree). Extend each previous representative by every nonempty neighbor subset, then deduplicate by invariant color refinement and exact minimization over permutations inside color classes, skipping true twins. Restriction at n=10 uses the exact edge count; all order-nine parents were retained. The two arithmetic paths share the generator and incidence reduction: they are cross-checks, not independent end-to-end enumeration. If B is the unsigned vertex-edge incidence matrix, B B^T=Q and B^T B=A(L(G))+2I. Their nonzero eigenvalues agree with multiplicity. Thus s(L(G))=2p+z-m, where p,z are positive and zero multiplicities of Q-2I, m is the edge count. The code checks fraction-free symmetric elimination against Newton identities/Descartes sign variations for real-rooted characteristic polynomials. Fixed-size integer arithmetic and canonicalization remain review obligations; do not generalize beyond tested bounds. No unproved formal axioms or proof-assistant admissions used; no proof assistant run.

Separate direct line-graph witness recheck (Python/SymPy, executed 2026-12-09):

    import sympy as s
    K=[(u,v) for u in range(3) for v in range(3,6) if (u,v)!=(0,3)]+[(0,6),(6,7),(7,8),(8,3)]
    B=[(i,(i+1)%4) for i in range(4)]+[(i,4+(i-4+1)%5) for i in range(4,9)]+[(0,9),(9,4)]
    def changes(a):
        a=[s.sign(x) for x in a if x]
        return sum(a[i]!=a[i-1] for i in range(1,len(a)))
    for E in [K,K+[(6,9)],B,B+[(9,10)]]:
        A=s.Matrix([[int(i!=j and bool(set(e)&set(f))) for j,f in enumerate(E)] for i,e in enumerate(E)])
        c=A.charpoly().all_coeffs(); z=0
        while c[-1]==0:
            c.pop(); z+=1
        p=changes(c); q=changes([v*(-1)**i for i,v in enumerate(c)])
        assert p+q+z==len(E)
        print(p,z,q)

Expected and observed: (6,0,6), (7,0,6), (5,1,5), (6,1,5). The attached leaf is removed by 2-core peeling, leaving K or B respectively. Both witnesses increase signature from 0 to 1. This separate calculation directly builds line-graph matrices.

## Reporting and limitations

Mathematical result EXACT_ANSWER within scoped census; proof check MACHINE_CHECKED (two exact paths, actual execution; independent specialist verification pending). Novelty NOVELTY_UNKNOWN for both minimum-order conclusions. Literature coverage PARTIAL; source remark establishes the gap as of July, not current priority. Prior conversation reported a September preprint covering the separate cyclomatic inequality through order nine; exact reference not recovered on this recheck, so do not claim that result as novel. Searches on 2026-12-09 included Paone line graph signature 2-core minimality and cyclomatic signature September 2026. No exhaustive literature screen. Garden contribution UNMEASURED; physical evidence NOT_APPLICABLE. Earlier covering-design feasibility search returned no verified bound improvement; do not count near misses as discoveries. No benchmark, publication-priority claim or independent review completed. Next checks: independently generate graphs (e.g. nauty geng), verify arithmetic bounds and graph canonicalization, search equivalent/stronger results, obtain specialist review.
