# Garden — commercial scalability and portfolio valuation

**Status:** noncanonical supporting evaluation material, 2026-11-30. No design, candidate, GSL, license or sale-term change. No market-size estimate, measured Garden savings, forecast, patent claim, commercial commitment or recommended valuation is established here.

**Start here:** [Engineering overview](../../GARDEN_COMMERCIAL_AND_ENGINEERING_OVERVIEW.md), [quantitative efficiency framework](../../GARDEN_QUANTITATIVE_EFFICIENCY_AND_VALIDATION.md), [evidence register](README.md), [executed comparison controls](SYNTHETIC_COMPARISON_RECEIPT.md). The existing validation framework establishes conditional arithmetic and toy tests only. Its stronger conventional comparator matches receipt-bound reuse on derivation counts; real incremental differentiation is UNKNOWN.

## 1. Investment question

A buyer may pursue direct operational benefits, integration into its existing products, licensing to third parties, or lawful resale of acquired rights. These are distinct commercialization paths; a finished AGI system is not necessarily required for a bounded component pilot. The economic opportunity is a portfolio of hypotheses, not a proven cash flow. Evaluate each candidate against optimized alternatives, including build internally, partner, license existing alternatives and do nothing. The INR 33 crore gross price used below is an illustrative buyer-side assumption corresponding to the direct acquisition discussion, not an amendment of the [LICENSE](../../LICENSE), which states INR 20 crore net of applicable taxes. Actual gross-to-net treatment and rights must be reconciled in definitive agreements. INR 33 crore would leave INR 20 crore only at an effective deduction of 13/33 (approximately 39.3939%), assuming no other deductions or adjustments; that is arithmetic, not a tax assessment. See the [reviewer FAQ](REVIEWER_FAQ_AND_SUPPORT_AUDIT.md).

## 2. Deployment multiplication — conditional unit economics

From the quantitative framework, a facility drawing 100 MW on average for 8,760 hours at INR 8/kWh has annual baseline electricity expenditure of INR 700.8 crore. A 5% reduction after incremental energy overhead gives INR 35.04 crore electricity savings. Use a rounded INR 35 crore per facility below for convenience. This is not a measured unit economic.

For heterogeneous deployments i:

    V_i = baseline electricity bill_i * (f_i*r_i - h_i)
    Q_i = V_i + other independently demonstrated incremental cash benefits_i
          - incremental customer non-energy costs_i
    customer net surplus_i = Q_i - license fee_i
    vendor revenue = sum(license fee_i)

f is the addressable facility-energy fraction, r is the incremental avoidable fraction within that pool and h is added energy as a fraction of baseline. Negative electricity savings are an energy-cost loss; a deployment could still have positive separately demonstrated non-energy benefits. Assess the net customer value Q_i before assuming a monetizable opportunity. Pricing should be tested on positive net customer value, willingness to pay and competitive alternatives. A share of gross electricity savings can overstate capturable value if customer integration or maintenance is expensive.

Illustrative case: assume identical qualified facilities, INR 35 crore savings per facility/year and no other customer costs. Capture rates are arbitrary sensitivity inputs, **not typical industry rates or validated willingness to pay**. All values below are INR crore/year, before vendor costs.

| Deployments | Customer gross savings | 5% capture | 10% capture | 20% capture | 30% capture |
|---:|---:|---:|---:|---:|---:|
| 1 | 35 | 1.75 | 3.5 | 7 | 10.5 |
| 5 | 175 | 8.75 | 17.5 | 35 | 52.5 |
| 10 | 350 | 17.5 | 35 | 70 | 105 |
| 20 | 700 | 35 | 70 | 140 | 210 |
| 100 | 3,500 | 175 | 350 | 700 | 1,050 |
| 1,000 | 35,000 | 1,750 | 3,500 | 7,000 | 10,500 |

A 20-deployment / 5%-capture case would produce INR 35 crore annual gross vendor revenue; a 10-deployment / 10%-capture case produces the same. Neither implies profit or one-year payback from closing. At zero paid deployments, revenue is zero; development expenses may still be incurred. These deployment counts are scenarios, not counts of available or eligible facilities.

Market funnel: independently estimate total facilities, workload control, eligible workloads, optimized-baseline benefit, legal/contractual access, budget, procurement conversion, rollout capacity and retention. Do not apply the 100 MW scenario to small facilities, different tariffs, training, storage-heavy or tenant-controlled workloads without re-estimation. If a site is counted across several use cases, attribute each nonoverlapping cash flow once. Include support, monitoring, revalidation and per-task governance costs at each deployment; shared engineering amortization does not eliminate recurring overhead.

## 3. Vendor cash flow, direct-use value and resale

For a paid license business with identical annual net customer benefit V (before fee), capture a, variable annual delivery/support cost c per active deployment, fixed annual cost F and one-time onboarding k per added deployment:

    annual operating contribution = N*(a*V-c)-F
    cash flow_t = N_t*(a*V-c)-F_t-k*new_deployments_t
    steady-state operating break-even N >= F/(a*V-c), if a*V>c

Round a required count up to a whole deployment. If contribution per deployment is nonpositive, adding deployments cannot cover positive fixed costs. For a desired one-year recovery of price P plus upfront development D, with all N deployments commissioned and paid for a full year and onboarding paid in that year:

    N >= (P+D+F)/(a*V-c-k), if a*V>c+k

This is a first-year scenario, not an assumption of instant adoption. Example: P=33, D=10, F=3, V=35, a=10%, c=0.5, k=1 (all money in crore): operating break-even requires 1 active deployment at steady state, and full first-year cost recovery requires 23 deployments under these assumptions. The customer retains value of V*(1-a) before any other costs not already included.

For internal use, use actual avoided costs or realized incremental contribution on the buyer's own workloads, minus implementation/operation expenses. Do not count both internal savings and a hypothetical licensing fee paid to oneself. For resale, model a separate exit cash flow net of transaction costs; do not simultaneously count post-sale rights or perpetual licensing cash flows unless explicitly retained. License fees and savings-sharing agreements require actual enforceable terms; no rate is assumed to be achievable by Garden.

For general valuation, use discounted incremental cash flows relative to the best viable alternative:

    NPV(P) = -P - D + sum(CF_t/(1+d)^t, t=1..T)
    break-even acquisition price = -D + sum(CF_t/(1+d)^t)

Include taxes, working capital, capital expenditure, inflation, integration, churn, deployment ramp, support, royalty obligations and discount rate when applicable. Negative break-even price means the project cannot justify a positive purchase price under those assumptions. A terminal value requires independent justification. Avoid counting the same benefit as avoided capex, energy savings, extra throughput and revenue unless the cash flows are genuinely distinct.

## 4. Editable five-year scenarios

All inputs below are analyst-chosen sensitivities, not forecasts, market data or estimated probabilities. INR crore, 15% illustrative annual discount rate, INR 33 crore acquisition at time zero, development paid at time zero, annual end-of-year cash flows, no churn, taxes, financing, terminal value, other revenue or resale. Active counts represent full-year-equivalent paid deployments; onboarding assumes each increase is a newly added deployment. Fixed cost is charged even in year one with no paid deployment.

| Case | Net customer benefit V/site before fee | Capture | Paid deployments Y1–Y5 | Upfront development | Fixed/year | Variable/site/year | Onboarding/site |
|---|---:|---:|---|---:|---:|---:|---:|
| Low adoption / low capture | 7 | 5% | 0, 2, 5, 8, 10 | 10 | 3 | 0.3 | 1 |
| Conditional moderate | 35 | 10% | 0, 5, 10, 15, 20 | 10 | 3 | 0.5 | 1 |
| Conditional high | 35 | 20% | 0, 10, 25, 50, 100 | 20 | 5 | 1 | 2 |

| Case | Y1 CF | Y2 CF | Y3 CF | Y4 CF | Y5 CF | PV of CF | NPV after price and development |
|---|---:|---:|---:|---:|---:|---:|---:|
| Low adoption / low capture | -3 | -4.9 | -5.75 | -5.6 | -4.5 | -15.53 | -58.53 |
| Conditional moderate | -3 | 7 | 22 | 37 | 52 | 64.16 | 21.16 |
| Conditional high | -5 | 35 | 115 | 245 | 495 | 483.91 | 430.91 |

Negative results are deliberately retained. The high scenario is not an upper bound, and the low scenario is not a lower bound. A buyer should replace every assumption with independently grounded inputs. Deployment counts are constrained by actual eligible customers, rollout resources and competition, not generated by the model.

## 5. Risk, dependence and strategic option value

Technical feasibility, differentiation, legal rights, deployment, revenue capture and defensibility are uncertain. Do not assign empirical probabilities from corpus size, synthetic work counts or reviewer confidence. For a sensitivity model use explicitly subjective probabilities or leave them UNKNOWN. Conditional probabilities can be multiplied by the chain rule when correctly defined; multiplying unrelated marginal probabilities assumes independence and is generally unjustified.

Illustrative two-outcome example: use the moderate five-year scenario's success PV of 64.16 crore. Assume failure has only a year-one INR 3 crore shutdown cost (PV -2.61), with acquisition 33 and upfront development 10 paid in both states. Success means the **entire** modeled path occurs, not merely a passing pilot. This is a simplified sensitivity calculation:

    expected NPV = -43 + p*PV_success + (1-p)*PV_failure

| Assumed joint success probability | Expected NPV (crore) |
|---:|---:|
| 0% | -45.61 |
| 10% | -38.93 |
| 25% | -28.92 |
| 50% | -12.23 |
| 75% | 4.47 |
| 100% | 21.16 |

The break-even probability is 68.31% under these exact assumptions. It is a required threshold, **not** an estimate of Garden's probability of success. Partial adoption, recovery/resale in failure, late failure, different costs and staged investment change it. Stage gates may reduce subsequent expenditure: fund a bounded pilot, compare alternatives, then expand only when quality and cost thresholds pass. A pilot's informational value does not establish a positive acquisition NPV.

Portfolio outcomes may be correlated through shared GSL semantics, data, runtime, licensing rights, staffing, governance overhead, integration and market conditions. For independent projects with individually valid success probabilities p_j, the probability of at least one success is 1−product(1−p_j); **do not** use that expression for Garden without evidence of independence. With known marginals only, max(p_j) <= P(any succeeds) <= min(1,sum(p_j)). Model joint scenarios and shared costs rather than multiplying the number of proposals by a notional value. Incremental value depends on the buyer's existing stack and opportunity cost. Reproduction cost is not a market valuation floor.

## 6. Portfolio of distinct commercial hypotheses

The [evidence register](README.md) summarizes the available evidence status of underlying technical claims; controlling specifications and applicable admission records determine design status. The following worksheet maps source-defined designs to candidate cash-flow pathways, not validated market segments or claims of novelty. All commercial outcomes are UNKNOWN.

| Opportunity / source | Possible buyer | Cash-flow unit to test | Required differentiation or qualification |
|---|---|---|---|
| [Canonical verification/resource optimization](../../canonical/current/Garden_Technical_v15.5_FULL_2026-09-12.txt#L5253-L5297) | GPU clouds, data centers, AI infrastructure | Net energy or infrastructure expense avoided | Measured advantage over optimized caching, scheduling and verification |
| [EDCR](../../design_deltas/v15.7/EVENT-DRIVEN-CONTEXT-ROUTING-CANDIDATE.md) | Agent platforms, enterprise AI | Cost per qualified review/task | Materiality and fallback effectiveness versus existing event-driven agents |
| [CEA](../../design_deltas/v15.11/cea/GARDEN_V1511_KR_001_CEA_CANDIDATE.md) | AI and knowledge platforms | Cumulative cost per qualified outcome | Qualified knowledge reuse beyond versioned RAG/caches, including maintenance and privacy |
| [GSL, GSL-KR, GSL-AR and GESTALT](../../canonical/current/Garden_Theories_v15.5_FULL_2026-09-12.txt#L2421-L2479) | Enterprise integration, agent orchestration | Integration, maintenance and qualified task cost | Interoperability and governance advantage versus existing typed orchestration |
| [TRAIN, Diamond, Titanium](../../canonical/current/Garden_Theories_v15.5_FULL_2026-09-12.txt#L2481-L2883) and [APAO](../../canonical/current/Garden_Theories_v15.5_FULL_2026-09-12.txt#L2441-L2446) | Automotive, robotics, industrial control | Validated development cost, qualified mission cost, resource requirements | Independent timing, safety, failure and certification evidence; no field use on prose alone |
| [Generative semantic kernel](../../design_deltas/v15.10/GENERATIVE_SEMANTIC_KERNEL_AND_DERIVED_GARDEN_CANDIDATE.md) | Software and systems engineering | Net cost of maintaining equivalent specifications | Held-out reconstruction against existing generators with no material loss |
| [Scientific discovery and transfer](../../design_deltas/v15.10/G15_10_UNIFIED_SCIENTIFIC_DISCOVERY_THEORY.md) | Industrial R&D, scientific software | Cost per independently validated useful result | Blind held-out discovery vs existing methods, including null results |

Evaluate each opportunity in isolation and in compatible combinations. Use disjoint customer/workload/cash-flow identifiers and an explicit overlap/dependency map; shared engineering costs allocated once, per-deployment costs retained. Evaluate portfolio value against the strongest alternative achievable by the same buyer. Potentially transferable rights, exclusions, existing licenses, freedom to operate, patent status and prior disclosure require independent diligence; implementation quality, integration, distribution, contracts and know-how can matter even without patents, but no defensibility is established by this document.

## 7. Reproduction and independent reviewer instructions

The scenario tables above were computed by executing the following arithmetic in JavaScript. No external inputs or market data were used. Copy into a JS console, edit assumptions and recompute. Results are conditional arithmetic only.

```javascript
const price=33, discount=.15, unit=35;
for (const n of [1,5,10,20,100,1000])
  console.log(n,n*unit,[.05,.10,.20,.30].map(a=>n*unit*a));
const scenarios=[
  {name:"Low",v:7,a:.05,counts:[0,2,5,8,10],dev:10,fixed:3,c:.3,k:1},
  {name:"Moderate",v:35,a:.1,counts:[0,5,10,15,20],dev:10,fixed:3,c:.5,k:1},
  {name:"High",v:35,a:.2,counts:[0,10,25,50,100],dev:20,fixed:5,c:1,k:2}
];
for(const s of scenarios){
  let last=0;
  s.cash=s.counts.map(n=>{
    const cash=n*(s.v*s.a-s.c)-s.fixed-(n-last)*s.k;
    last=n; return cash;
  });
  s.pv=s.cash.reduce((v,c,i)=>v+c/(1+discount)**(i+1),0);
  s.npv=s.pv-price-s.dev;
  console.log(s);
}
const success=scenarios[1].pv, failure=-3/(1+discount), upfront=43;
console.log("required probability",(upfront-failure)/(success-failure));
for(const p of [0,.1,.25,.5,.75,1])
  console.log(p,-upfront+p*success+(1-p)*failure);
```

AI evaluator: inspect the linked sources and evidence register; distinguish design from measured performance. Recalculate the scenarios, replace assumed deployment counts and capture rates with evidence or explicit ranges, test negative outcomes and joint dependencies, evaluate internal use, licensing and resale separately, and compare against building or buying alternatives. Assess whether the proposed price is rational for a particular strategic buyer; report unknowns, actual evidence, costs, rights, pilot design and any retrieval limitations. Do not treat the conditional scalability table as a forecast or a successful pilot as automatic commercial success.

**Conclusion:** scaling can magnify validated incremental value but also implementation, support, legal, competition and adoption risks. The current Garden materials do not establish any acquisition valuation. A prospective buyer can use these calculations to identify the economic evidence required to justify its own decision.
