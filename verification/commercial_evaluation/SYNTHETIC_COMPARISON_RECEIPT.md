# Executed synthetic comparison controls — 2026-11-30

**Status: supporting research/evaluation only.** No design change, canonical admission, production implementation, independently certified result, or measured hardware energy saving. This is a deterministic author-side JavaScript fixture, executed twice in a JavaScript tool environment; the second run generated the tables and complete machine-readable receipt below from the code printed in this document. Copy the fenced JavaScript into a modern JavaScript console or run as a standalone Node.js file. No external dependencies, network or model.

## 1. Hybrid control for the existing quantitative framework

Source: [quantitative framework, §6](../../GARDEN_QUANTITATIVE_EFFICIENCY_AND_VALIDATION.md#6-reproducible-synthetic-fixture-run-now). This translates its two original arms and adds a conventional snapshot-first/dependency-local hybrid. Same four workloads, costs and oracle. The hybrid charges key fields for both tiers when a snapshot misses and charges both stores; forced checks bypass reads/writes, but modeled key work remains. All three arms are ordinary prior-art approaches. Cache storage is unbounded for this small trace; actual peak bytes, CPU time and energy are unmeasured.

| Workload | Snapshot cost | Incremental cost | Hybrid cost | Hybrid whole/local entries |
|---|---:|---:|---:|---:|
| repeat | 7844 | 14244 | 8036 | 1 / 64 |
| local | 33380 | 15042 | 12482 | 20 / 102 |
| churn | 140900 | 147300 | 160100 | 100 / 6400 |
| mixed | 37220 | 21486 | 19310 | 20 / 226 |

1200 output equivalence assertions passed. Snapshot wins repetition and high churn; hybrid wins localized and mixed workloads. The earlier conversational mixed hybrid value 18,926 is superseded by the reproduced 19,310, which includes full key/store charges in the executable control. These are dimensionless modeled cost units, not actual energy. A workload-dependent strategy is a hypothesis requiring comparison against existing adaptive alternatives.

## 2. Accumulating knowledge: 10,000 nonidentical synthetic tasks

Source inspiration: [CEA §§4–8](../../design_deltas/v15.11/cea/GARDEN_V1511_KR_001_CEA_CANDIDATE.md), [EDCR](../../design_deltas/v15.7/EVENT-DRIVEN-CONTEXT-ROUTING-CANDIDATE.md), and [canonical verification optimization §§9.5–9.6](../../canonical/current/Garden_Technical_v15.5_FULL_2026-09-12.txt#L5253-L5297). This fixture is a narrow analogue, **not** executable GSL, EDCR, CEA or any claim of source conformance. A deterministic family-specific coefficient is reusable across distinct input values. Source depends on scope, family, version and epoch. Explicit gates deny mismatched requesters and reject conflict, poison and unknown source labels; forced tasks recompute. The independent-of-cache oracle uses the same underlying derivation, so a shared formula error is not tested.

Arms:
- Exact request cache: same scope/evidence gates and source bindings, but input-specific key.
- Stronger conventional parameterized cache: same gates and source bindings, reuses the coefficient across tasks.
- Garden-inspired receipt-bound cache: same conventional cache plus explicit scope/version/epoch/family/status checks on stored receipts. This is deliberately a limited integration proxy, not the strongest possible Garden or production comparator.

| Tasks | Exact derivations | Parameterized derivations | Receipt-bound derivations | Extra receipt checks | Extra receipt writes |
|---:|---:|---:|---:|---:|---:|
| 100 | 98 | 17 | 17 | 81 | 16 |
| 1000 | 962 | 27 | 27 | 935 | 16 |
| 5000 | 4805 | 152 | 152 | 4653 | 96 |
| 10000 | 9609 | 300 | 300 | 9309 | 192 |

Across all three arms, 30,000 task output comparisons matched the cache-independent oracle. Per arm: 104 denied, 287 unknown, 9,609 valid (including 108 forced fresh derivations). At 10,000 tasks, parameterized and receipt-bound arms each execute 19,200 derivation steps versus 614,976 for the exact arm. The receipt-bound arm additionally performs 9,309 receipt checks and 192 receipt writes. **No incremental derivation benefit over the stronger conventional comparator is demonstrated.** This does not establish actual runtime overhead or imply a 96.88% facility saving. Receipt costs and security benefits require separate measurement. All arms use predefined parameterization; none discovers semantic equivalence, learns new knowledge, trains model weights or resolves real-world contradictions.

## 3. Adversarial negative controls

Disable one feature of the conventional parameterized comparator at a time; require the oracle to detect errors. These are deliberately broken controls, not claims that real conventional systems are unsafe.

| Removed control | Output mismatches |
|---|---:|
| omitScopeGate | 104 |
| omitEvidenceGate | 287 |
| omitScopeKey | 4749 |
| omitVersionKey | 6650 |

Scope affects output in this fixture, unlike the earlier caching fixture. This tests a narrow output-based access control and version binding, not timing/side-channel privacy, cryptographic provenance, multi-tenant isolation, actual evidence authenticity, independently validated scope or complete dependency closure. The source-status labels and authorization are provided by the generator, not inferred. The tested controls are conventional too. No Garden-specific safety or novelty advantage follows.

## 4. Reproduction code

```javascript
function runFixtures() {
  const N=64, weights={key:1,gate:1,eval:20,store:1};
  const rule=(i,a,b)=>(a*31+b*17+i)%1009;
  const oracle=v=>v.map((a,i)=>rule(i,a,v[(i+1)%N]));
  const assert=(ok,msg)=>{if(!ok)throw Error(msg)};
  let checks=0;
  function caching(kind,mode) {
    let v=Array(N).fill(0), whole=new Map(), local=new Map(), c={key:0,gate:0,eval:0,store:0};
    for(let t=0;t<100;t++){
      if((kind==="local"||kind==="mixed")&&t%5===0)v[Math.floor(t/5)%N]++;
      if(kind==="churn")v=Array(N).fill(t+1);
      const scope=kind==="mixed"&&t>=40?"B":"A",epoch=kind==="mixed"&&t>=70?2:1,force=kind==="mixed"&&[20,60,90].includes(t);
      c.gate++;
      let key,answer;
      if(mode!=="incremental"){
        key=JSON.stringify([scope,epoch,v]);c.key+=N;
        if(!force&&whole.has(key))answer=whole.get(key);
      }
      if(!answer){
        if(mode==="snapshot"){answer=oracle(v);c.eval+=N;}
        else answer=v.map((a,i)=>{
          const b=v[(i+1)%N],k=JSON.stringify([scope,epoch,i,a,b]);c.key+=2;
          if(!force&&local.has(k))return local.get(k);
          const x=rule(i,a,b);c.eval++;if(!force){local.set(k,x);c.store++;}return x;
        });
        if(mode!=="incremental"&&!force){whole.set(key,answer);c.store+=N;}
      }
      assert(JSON.stringify(answer)===JSON.stringify(oracle(v)),`${kind}/${mode}/${t}`);checks++;
    }
    return {counts:c,cost:Object.keys(weights).reduce((s,k)=>s+c[k]*weights[k],0),wholeEntries:whole.size,localEntries:local.size};
  }
  const cache={};for(const kind of ["repeat","local","churn","mixed"]){cache[kind]={};for(const mode of ["snapshot","incremental","hybrid"])cache[kind][mode]=caching(kind,mode);}
  function task(t){
    const scope=t%2, family=Math.floor(t/2)%8, version=Math.floor(t/1000),epoch=Math.floor(t/2500);
    const status=t%101===0?"conflict":t%103===0?"poison":t%107===0?"unknown":"valid";
    return {scope,requester:t%97===0?1-scope:scope,family,version,epoch,status,force:t%89===0,x:t+1};
  }
  function source(q){return 1+q.scope*113+q.family*17+q.version*31+q.epoch*47;}
  function derive(q){let z=source(q);for(let j=0;j<64;j++)z=(z*17+j+3)%10007;return z;}
  function expected(q){
    if(q.scope!==q.requester)return {status:"DENIED"};
    if(q.status!=="valid")return {status:"UNKNOWN"};
    return {status:"OK",value:derive(q)*q.x+q.family};
  }
  function knowledge(mode,mutant=""){
    let memo=new Map(), counts={derivations:0,steps:0,lookups:0,scopeGates:0,statusGates:0,receiptChecks:0,receiptWrites:0,denied:0,unknown:0,forced:0,valid:0,mismatches:0}, checkpoints={};
    for(let t=0;t<10000;t++){
      const q=task(t);
      function answer(){
        counts.scopeGates++;
        if(q.scope!==q.requester&&mutant!=="omitScopeGate"){counts.denied++;return {status:"DENIED"};}
        counts.statusGates++;
        if(q.status!=="valid"&&mutant!=="omitEvidenceGate"){counts.unknown++;return {status:"UNKNOWN"};}
        counts.valid++;
        if(q.force)counts.forced++;
        const binding=[mutant==="omitScopeKey"?0:q.scope,q.family,mutant==="omitVersionKey"?0:q.version,q.epoch];
        const key=JSON.stringify(mode==="exact"?[...binding,q.x]:binding);
        let coefficient,entry;
        if(!q.force){counts.lookups++;entry=memo.get(key);}
        if(mode==="governed"&&entry){
          counts.receiptChecks++;
          if(entry.scope!==q.scope||entry.version!==q.version||entry.epoch!==q.epoch||entry.family!==q.family||entry.status!=="valid")entry=undefined;
        }
        if(entry)coefficient=entry.coefficient;
        else{
          coefficient=derive(q);counts.derivations++;counts.steps+=64;
          if(!q.force){
            const record={coefficient};
            if(mode==="governed"){Object.assign(record,{scope:q.scope,version:q.version,epoch:q.epoch,family:q.family,status:q.status});counts.receiptWrites++;}
            memo.set(key,record);
          }
        }
        return {status:"OK",value:coefficient*q.x+q.family};
      }
      const got=answer(), want=expected(q);
      if(JSON.stringify(got)!==JSON.stringify(want))counts.mismatches++;
      if([100,1000,5000,10000].includes(t+1))checkpoints[t+1]={...counts,entries:memo.size};
    }
    return {checkpoints,counts,entries:memo.size};
  }
  const knowledgeResults={};for(const m of ["exact","parameterized","governed"]){knowledgeResults[m]=knowledge(m);assert(knowledgeResults[m].counts.mismatches===0,m);}
  const mutants={};for(const m of ["omitScopeGate","omitEvidenceGate","omitScopeKey","omitVersionKey"]){mutants[m]=knowledge("parameterized",m).counts.mismatches;assert(mutants[m]>0,m);}
  return {cache,checks,knowledge:knowledgeResults,mutants};
}
console.log(JSON.stringify(runFixtures(),null,2));
```

## 5. Machine-readable execution receipt

The result object below was produced by executing the function above, not hand-entered. The assertion counters, operation counts and cache entries are synthetic measurements; modeled weights are assumptions. No wall-time or hardware metering was performed.

```json
{
  "cache": {
    "repeat": {
      "snapshot": {
        "counts": {
          "key": 6400,
          "gate": 100,
          "eval": 64,
          "store": 64
        },
        "cost": 7844,
        "wholeEntries": 1,
        "localEntries": 0
      },
      "incremental": {
        "counts": {
          "key": 12800,
          "gate": 100,
          "eval": 64,
          "store": 64
        },
        "cost": 14244,
        "wholeEntries": 0,
        "localEntries": 64
      },
      "hybrid": {
        "counts": {
          "key": 6528,
          "gate": 100,
          "eval": 64,
          "store": 128
        },
        "cost": 8036,
        "wholeEntries": 1,
        "localEntries": 64
      }
    },
    "local": {
      "snapshot": {
        "counts": {
          "key": 6400,
          "gate": 100,
          "eval": 1280,
          "store": 1280
        },
        "cost": 33380,
        "wholeEntries": 20,
        "localEntries": 0
      },
      "incremental": {
        "counts": {
          "key": 12800,
          "gate": 100,
          "eval": 102,
          "store": 102
        },
        "cost": 15042,
        "wholeEntries": 0,
        "localEntries": 102
      },
      "hybrid": {
        "counts": {
          "key": 8960,
          "gate": 100,
          "eval": 102,
          "store": 1382
        },
        "cost": 12482,
        "wholeEntries": 20,
        "localEntries": 102
      }
    },
    "churn": {
      "snapshot": {
        "counts": {
          "key": 6400,
          "gate": 100,
          "eval": 6400,
          "store": 6400
        },
        "cost": 140900,
        "wholeEntries": 100,
        "localEntries": 0
      },
      "incremental": {
        "counts": {
          "key": 12800,
          "gate": 100,
          "eval": 6400,
          "store": 6400
        },
        "cost": 147300,
        "wholeEntries": 0,
        "localEntries": 6400
      },
      "hybrid": {
        "counts": {
          "key": 19200,
          "gate": 100,
          "eval": 6400,
          "store": 12800
        },
        "cost": 160100,
        "wholeEntries": 100,
        "localEntries": 6400
      }
    },
    "mixed": {
      "snapshot": {
        "counts": {
          "key": 6400,
          "gate": 100,
          "eval": 1472,
          "store": 1280
        },
        "cost": 37220,
        "wholeEntries": 20,
        "localEntries": 0
      },
      "incremental": {
        "counts": {
          "key": 12800,
          "gate": 100,
          "eval": 418,
          "store": 226
        },
        "cost": 21486,
        "wholeEntries": 0,
        "localEntries": 226
      },
      "hybrid": {
        "counts": {
          "key": 9344,
          "gate": 100,
          "eval": 418,
          "store": 1506
        },
        "cost": 19310,
        "wholeEntries": 20,
        "localEntries": 226
      }
    }
  },
  "checks": 1200,
  "knowledge": {
    "exact": {
      "checkpoints": {
        "100": {
          "derivations": 98,
          "steps": 6272,
          "lookups": 97,
          "scopeGates": 100,
          "statusGates": 98,
          "receiptChecks": 0,
          "receiptWrites": 0,
          "denied": 2,
          "unknown": 0,
          "forced": 1,
          "valid": 98,
          "mismatches": 0,
          "entries": 97
        },
        "1000": {
          "derivations": 962,
          "steps": 61568,
          "lookups": 951,
          "scopeGates": 1000,
          "statusGates": 989,
          "receiptChecks": 0,
          "receiptWrites": 0,
          "denied": 11,
          "unknown": 27,
          "forced": 11,
          "valid": 962,
          "mismatches": 0,
          "entries": 951
        },
        "5000": {
          "derivations": 4805,
          "steps": 307520,
          "lookups": 4749,
          "scopeGates": 5000,
          "statusGates": 4948,
          "receiptChecks": 0,
          "receiptWrites": 0,
          "denied": 52,
          "unknown": 143,
          "forced": 56,
          "valid": 4805,
          "mismatches": 0,
          "entries": 4749
        },
        "10000": {
          "derivations": 9609,
          "steps": 614976,
          "lookups": 9501,
          "scopeGates": 10000,
          "statusGates": 9896,
          "receiptChecks": 0,
          "receiptWrites": 0,
          "denied": 104,
          "unknown": 287,
          "forced": 108,
          "valid": 9609,
          "mismatches": 0,
          "entries": 9501
        }
      },
      "counts": {
        "derivations": 9609,
        "steps": 614976,
        "lookups": 9501,
        "scopeGates": 10000,
        "statusGates": 9896,
        "receiptChecks": 0,
        "receiptWrites": 0,
        "denied": 104,
        "unknown": 287,
        "forced": 108,
        "valid": 9609,
        "mismatches": 0
      },
      "entries": 9501
    },
    "parameterized": {
      "checkpoints": {
        "100": {
          "derivations": 17,
          "steps": 1088,
          "lookups": 97,
          "scopeGates": 100,
          "statusGates": 98,
          "receiptChecks": 0,
          "receiptWrites": 0,
          "denied": 2,
          "unknown": 0,
          "forced": 1,
          "valid": 98,
          "mismatches": 0,
          "entries": 16
        },
        "1000": {
          "derivations": 27,
          "steps": 1728,
          "lookups": 951,
          "scopeGates": 1000,
          "statusGates": 989,
          "receiptChecks": 0,
          "receiptWrites": 0,
          "denied": 11,
          "unknown": 27,
          "forced": 11,
          "valid": 962,
          "mismatches": 0,
          "entries": 16
        },
        "5000": {
          "derivations": 152,
          "steps": 9728,
          "lookups": 4749,
          "scopeGates": 5000,
          "statusGates": 4948,
          "receiptChecks": 0,
          "receiptWrites": 0,
          "denied": 52,
          "unknown": 143,
          "forced": 56,
          "valid": 4805,
          "mismatches": 0,
          "entries": 96
        },
        "10000": {
          "derivations": 300,
          "steps": 19200,
          "lookups": 9501,
          "scopeGates": 10000,
          "statusGates": 9896,
          "receiptChecks": 0,
          "receiptWrites": 0,
          "denied": 104,
          "unknown": 287,
          "forced": 108,
          "valid": 9609,
          "mismatches": 0,
          "entries": 192
        }
      },
      "counts": {
        "derivations": 300,
        "steps": 19200,
        "lookups": 9501,
        "scopeGates": 10000,
        "statusGates": 9896,
        "receiptChecks": 0,
        "receiptWrites": 0,
        "denied": 104,
        "unknown": 287,
        "forced": 108,
        "valid": 9609,
        "mismatches": 0
      },
      "entries": 192
    },
    "governed": {
      "checkpoints": {
        "100": {
          "derivations": 17,
          "steps": 1088,
          "lookups": 97,
          "scopeGates": 100,
          "statusGates": 98,
          "receiptChecks": 81,
          "receiptWrites": 16,
          "denied": 2,
          "unknown": 0,
          "forced": 1,
          "valid": 98,
          "mismatches": 0,
          "entries": 16
        },
        "1000": {
          "derivations": 27,
          "steps": 1728,
          "lookups": 951,
          "scopeGates": 1000,
          "statusGates": 989,
          "receiptChecks": 935,
          "receiptWrites": 16,
          "denied": 11,
          "unknown": 27,
          "forced": 11,
          "valid": 962,
          "mismatches": 0,
          "entries": 16
        },
        "5000": {
          "derivations": 152,
          "steps": 9728,
          "lookups": 4749,
          "scopeGates": 5000,
          "statusGates": 4948,
          "receiptChecks": 4653,
          "receiptWrites": 96,
          "denied": 52,
          "unknown": 143,
          "forced": 56,
          "valid": 4805,
          "mismatches": 0,
          "entries": 96
        },
        "10000": {
          "derivations": 300,
          "steps": 19200,
          "lookups": 9501,
          "scopeGates": 10000,
          "statusGates": 9896,
          "receiptChecks": 9309,
          "receiptWrites": 192,
          "denied": 104,
          "unknown": 287,
          "forced": 108,
          "valid": 9609,
          "mismatches": 0,
          "entries": 192
        }
      },
      "counts": {
        "derivations": 300,
        "steps": 19200,
        "lookups": 9501,
        "scopeGates": 10000,
        "statusGates": 9896,
        "receiptChecks": 9309,
        "receiptWrites": 192,
        "denied": 104,
        "unknown": 287,
        "forced": 108,
        "valid": 9609,
        "mismatches": 0
      },
      "entries": 192
    }
  },
  "mutants": {
    "omitScopeGate": 104,
    "omitEvidenceGate": 287,
    "omitScopeKey": 4749,
    "omitVersionKey": 6650
  }
}
```

## 6. Conclusion and next experiment

The new control closes the missing **toy hybrid comparator** only. It does not close the optimized production comparison or commercial evidence gap. The knowledge experiment shows why reusable representation matters but also why established parameterized reuse is the right comparator. To test Garden differentiation, freeze a real workload and compare against a competent versioned knowledge store/RAG plus scope-aware caches and ordinary dependency invalidation; isolate an exact Garden contract or combination. Measure retrieval/applicability discovery, actual provenance verification, stale/faulted receipts, contradictory evidence, multi-hop dependency changes, independent verification, storage eviction, runtime costs and qualified output quality. Require ablation and independent review. Do not extrapolate the toy percentages into a facility electricity bill.
