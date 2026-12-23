# G16-VEHICLE-001 — Five Foundations, Many Validated Configurations

**Revision:** 6.0 — platform thesis reset and document separation  
**Status:** NONCANONICAL v16 candidate. No prototype, certification, supplier commitment, regulatory approval or commercial validation is claimed.  
**Purpose:** Test whether a small number of vehicle foundations can support a much larger range of useful, affordable configurations without repeating full development and tooling costs for every variant.  
**Scope:** Platform architecture and economic thesis only. Manufacturing economics and the optional customization studio are separate documents.

## 1. The actual thesis

Build or work with a small number of validated vehicle foundations, then create many distinct customer-use configurations by changing bounded modules, body/cabin packages, finishes and equipment.

**Planning hypothesis:** 5 platform foundations may support 100 marketed configurations (for example, 20 configurations per foundation). This is not yet a claim of 100 separately homologated vehicle models. A configuration is a product option-set; a legally distinct vehicle type/variant is whatever the applicable approval framework determines.

The objective is a **cheap, good-enough, repairable and configurable vehicle**, not a luxury customization service. Mass customization should reduce cost and lead time through common interfaces, reusable digital designs, common components, flexible manufacturing and evidence reuse.

The thesis succeeds only if:
- the common foundation remains safe, durable and affordable;
- variants share enough parts, interfaces, processes and validation evidence;
- low-volume variants can be made without disproportionate tooling and engineering cost;
- customers value the variants enough to justify production complexity;
- servicing, spares, paint/finish, logistics and inventory remain manageable;
- required approvals and safety evidence scale with the actual changes rather than being assumed away.

## 2. Five-to-100 architecture

### 2.1 Five foundations

Treat five as a planning target, not a fixed product list. Select platform families only after market and engineering evidence. Candidate families may cover compact urban use, larger passenger use, utility/commercial use, electric urban use and a specialized low-cost use case. Do not assume one chassis can safely cover all classes.

Each foundation defines a frozen, validated baseline:
- occupant cell and crash load paths;
- chassis/unibody, floor, pillars, roof and structural cross-members;
- suspension, steering, brakes, axles and rated loads;
- powertrain/energy storage, fuel/high-voltage and thermal systems;
- restraint systems, airbags, seat and belt anchorages;
- electrical architecture, software and safety controls;
- approved dimensions, mass, payload, seating and operating envelope;
- service points, corrosion protection, repair methods and inspection access.

A foundation is not "validated" merely because its CAD model is complete. It needs the required engineering, physical testing, approval and production-quality evidence for its intended class and markets.

### 2.2 One hundred configurations

Create variants by combining controlled option families:
- exterior appearance and non-structural panels;
- cabin layouts and trim;
- storage, cargo and utility modules;
- seating/equipment packages within approved seat/restraint interfaces;
- approved powertrain or energy variants only where separately engineered;
- colour, finish, lighting themes and accessories within legal limits;
- use-case packages (urban, family, delivery, accessible, leisure, etc.).

A configuration is a valid combination of approved modules—not an unrestricted remix. The configurator rejects combinations that violate fit, load, thermal, electrical, visibility, safety, legal or service constraints.

### 2.3 Three control classes

| Class | Examples | Rule |
|---|---|---|
| Consumer-selectable | Approved colours, trim, storage, accessory and cabin themes | Select from released presets only |
| Engineering-controlled | Panel geometry/material, mounts, seats, electrical loads, powertrain and dimensions | Change request, analysis, impact assessment and required physical evidence/approval |
| Frozen safety core | Crash structure, restraints, brakes, steering, suspension, axle ratings and energy safety systems | No casual variation; any change triggers full engineering authority and applicable validation |

A cosmetic label does not make a part safety-neutral. Door cards, seats, dashboards, roof liners, exterior panels and wiring can interact with airbags, visibility, egress, crash behaviour, fire performance or other regulated systems.

## 3. The module and interface system

Every reusable module must publish a controlled interface contract:
- supported foundation and exact vehicle variants;
- geometry, datums, mounting points and tolerance stack;
- loads, vibration, fatigue and retention requirements;
- mass, centre-of-gravity and axle-load effects;
- electrical, data, thermal, fluid and clearance interfaces;
- materials, flammability/heat/UV/corrosion requirements as applicable;
- safety interactions and prohibited installation zones;
- manufacturing process, inspection and acceptance criteria;
- part revision, supplier/batch, repair, replacement and recycling data;
- cost, lead time, service life and spare-part availability.

Use common interfaces where engineering permits. Do not force artificial commonality where it adds mass, cost, complexity or safety risk.

The digital compatibility graph contains foundation, vehicle variant, module, material, fastener, harness, software and process nodes. Hard constraints determine feasibility; preferences rank feasible options. Missing evidence returns UNKNOWN, not a guessed pass.

## 4. How variant cost is supposed to collapse

The economic mechanism is reuse, not merely AI-generated styling.

1. **Common hard points:** reuse the validated foundation and attachment interfaces.
2. **Common modules:** reduce unique part count and supplier complexity.
3. **Parametric design:** derive variants from controlled master geometry and approved component libraries.
4. **Flexible manufacturing:** choose hard tooling, reconfigurable tooling, die-less forming, additive or hybrid production by quantity and part geometry.
5. **Digital recipes:** preserve CAD, BOM, toolpaths, process settings, inspection and correction history.
6. **Evidence inheritance:** reuse validation only where change-impact analysis proves relevant interfaces and loads are unchanged.
7. **Shared operations:** common assembly fixtures, service procedures, spares, paint/finish processes and training.
8. **Demand-led production:** delay variant-specific work until orders justify it, while keeping common modules stocked.
9. **Design-for-repair:** make high-wear and damage-prone modules replaceable without replacing the foundation.
10. **Variant retirement:** discontinue low-demand variants and reuse common parts rather than carrying indefinite unique inventory.

AI can automate geometry generation, compatibility checks, BOM creation, process planning, inspection analysis and change-impact documentation. It cannot waive physical tests, approval requirements or accountable engineering decisions.

## 5. The real 100-configuration cost model

The full vehicle cost per configuration must include more than body tooling:

`C_{variant}=C_{design}+C_{tooling}+C_{validation}+C_{industrialisation}+C_{parts}+C_{assembly}+C_{paint}+C_{logistics}+C_{spares}+C_{warranty}+C_{inventory}`

For each configuration, record:
- unique parts and shared-part percentage;
- unique tooling, fixtures, jigs and software/process recipes;
- engineering hours and change-control cost;
- test/approval scope, samples, lab cost and schedule;
- supplier minimum order quantity and lead time;
- paint/finish setup, colour change and rework;
- assembly time, takt impact and operator training;
- service inventory, repair procedures and field-failure risk;
- forecast volume, demand uncertainty and end-of-life stock exposure.

A 100-configuration range is viable only if the incremental cost of each added configuration falls materially as shared parts, interfaces, validation and flexible production increase. This must be measured, not assumed.

**Required comparison:** baseline conventional vehicle program versus the proposed five-foundation/100-configuration architecture. Show total program cost, per-configuration engineering and tooling, per-unit cost at actual volumes, time to launch, service/spares burden and cost of regulatory evidence. The separate Variant Cost Model defines the first controlled manufacturing comparison.

## 6. Validation and change-impact rules

For every proposed variant:
1. Identify the foundation and exact released baseline.
2. List every changed component, material, interface, dimension, mass and software item.
3. Map changes to safety, regulatory, durability, service and manufacturing claims.
4. Identify evidence that can be inherited and justify why.
5. Identify new analysis, physical tests, approval and production validation required.
6. Block unresolved safety/legal issues; isolate the affected variant rather than blocking unrelated variants.
7. Release a specific configuration revision with a complete build record.

No "one test validates 100 models" assumption. No "every variant needs a complete new crash program" assumption either. The correct test scope depends on the change and applicable approval rules, established by competent engineering and authorities.

### 6.1 Evidence states

- **PASS:** required evidence and approvals are complete for this exact configuration and scope.
- **CONDITIONAL:** released only within explicit, enforceable conditions.
- **FAIL:** a defined hard requirement is violated.
- **UNKNOWN:** evidence is missing, stale, uncorrelated or outside its validated domain.

UNKNOWN blocks only the affected configuration or operation. It must not automatically deadlock independent work whose requirements are already established.

## 7. Manufacturing strategy

No single manufacturing method makes all variants cheaply. Select per part family and volume.

- **Hard dies:** high initial tooling cost; potentially low unit cost and fast cycle at sustained volume.
- **Reconfigurable dies:** potentially lower repeated tooling investment across related shapes; surface quality, setup, force capacity, repeatability and cycle time must be measured.
- **Die-less incremental forming:** attractive candidate for prototypes and low-volume sheet parts; thinning, accuracy, finish and slower cycles may limit use.
- **Additive manufacturing:** useful for selected polymer/composite parts, prototypes, fixtures and tooling; material, surface, speed, durability and qualification may limit direct vehicle use.
- **Hybrid processes:** combine standard blanks, flexible forming, additive fixtures, CNC finishing and common assembly interfaces.
- **Conventional processes:** retain wherever lifecycle cost, quality, rate or safety performance is better.

The detailed part-level comparison is in `G16-VEHICLE-001-VARIANT-COST-MODEL.md`. Its result must influence the 100-configuration thesis; manufacturing R&D is not an isolated side project.

## 8. Manufacturer-value evidence

Do not assume that modular platforms or configurators are new. Shared platforms and modular vehicle architectures already exist. The potential difference must be demonstrated in measurable outcomes:
- lower tooling and engineering cost for low-volume variants;
- shorter time from approved design to saleable build;
- more configurations from fewer foundations without unsafe compromises;
- lower unique-part count and inventory;
- lower service and repair cost;
- viable production economics across 10, 100 and 1,000-unit variant runs;
- traceable configuration and validation evidence.

Comparator review is pending. Evaluate existing shared-platform, modular-vehicle, coachbuilder, aftermarket and configurable-manufacturing approaches. Identify what they already solve and what measurable gap remains. No novelty or industry advantage is claimed until this review is complete.

## 9. Program gates

Use one numbering system: **G0–G5**. "Phase" and "Stage" are not parallel program labels.

| Gate | Required output | Go condition |
|---|---|---|
| G0 — Thesis | Customer/use cases, target price, five-foundation hypothesis, 100-configuration taxonomy | A clear demand and affordability hypothesis |
| G1 — Foundation | One candidate foundation, baseline data, interfaces and safety ownership | OEM/engineering data and feasible approval route available |
| G2 — Variant economics | Part-level process comparison and full-vehicle variant-cost model | Flexible route or commonality produces a measurable advantage |
| G3 — Demonstrator | Several configurations built on one foundation; repeatability and quality records | Fit, durability, cost and lead time meet predefined targets |
| G4 — Validation | Change-impact analysis, test matrix, authority/lab path and production controls | Required evidence and approvals complete for intended market |
| G5 — Scale | Multi-variant production, service, spares, warranty and demand data | Positive lifecycle economics and controlled field performance |

A gate can stop one workstream without blocking unrelated research. A platform cannot advance by treating UNKNOWN as PASS.

## 10. Governance, records and Garden status

Each foundation and configuration has a revision-controlled record: CAD, BOM, materials, supplier lots, interface versions, process recipes, inspection, test evidence, approvals, build identity, service/repair history and field failures.

Reuse existing Garden reasoning, proof, comparison, risk, evidence and action-gate capabilities where applicable. Add no canonical object, relation, form, engine or authority through this candidate. Keep the design noncanonical until separately reviewed.

**Current status:** strategic and engineering hypothesis only. Five foundations, 100 configurations, manufacturing cost reductions, customer demand, regulatory pathways, supplier capacity, service economics and production readiness remain unproven.
