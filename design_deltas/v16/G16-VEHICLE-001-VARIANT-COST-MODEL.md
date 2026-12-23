# G16-VEHICLE-001 — Variant Cost and Lead-Time Model

**Revision:** 1.0 — controlled comparison  
**Status:** NONCANONICAL v16 candidate. No supplier quotes, CAD release, physical samples or measured production data are available.  
**Purpose:** Determine whether flexible manufacturing can make a low-volume vehicle variant economical—and whether the result supports the five-foundation/100-configuration thesis.

## 1. Decision question

For one fixed, non-structural vehicle part, compare four manufacturing routes at **10, 100 and 1,000 accepted parts**:

1. Conventional hard die/tool.
2. Reconfigurable/adaptive die.
3. Forming without a dedicated die (CNC incremental sheet forming, where the part/material makes it viable).
4. Additive manufacturing.

The comparison is not allowed to declare a winner from machine price, tooling price or a CAD render. Compare **cost per accepted part, first-part lead time, batch lead time, quality, durability and repeatability** on the same frozen part specification.

A result for one part does not prove all body/cabin variants. It establishes a process-selection method and a first measured data point.

## 2. Reference part

**Selected study part:** one non-structural cabin trim cover/panel, approximately 500 × 300 × 80 mm as an initial bounding-box assumption. Final geometry must be frozen from a real CAD model before quotations.

Design boundary:
- not a seat, belt, restraint, airbag cover or deployment path;
- not a dashboard component containing controls, displays or safety equipment;
- not a door component near side-impact hardware;
- no sharp edges, loose fragments or occupant injury hazards;
- no structural load-bearing function;
- material and finish must meet applicable cabin fire, heat, UV, odour, durability and chemical requirements;
- attachment must be removable, retained under vibration and serviceable;
- no interference with wiring, ventilation, egress, visibility or controls.

The reference part is a **comparison envelope**, not a certified part or released design. If a different part is selected, update the geometry, materials, acceptance requirements and all quotes before comparing.

### 2.1 Fair-comparison rule

The four routes may use different material/process combinations. Therefore report two results:
- **Functional-equivalence comparison:** each route must meet the same part-level fit, appearance, strength, durability, safety and service requirements.
- **Process-only comparison:** where possible, hold material and geometry constant to isolate manufacturing cost.

A route that is cheaper because it delivers a weaker, rougher, heavier, non-compliant or shorter-life part is not the winner.

## 3. Route definitions

### A. Hard die / conventional tooling
- Design and manufacture a dedicated matched tool or mould for the frozen part.
- Include tool design, machining, try-out, correction, transport, storage, maintenance and end-of-life.
- Quote the production process appropriate to the chosen material (e.g. injection moulding, compression forming or matched-die sheet forming); do not mix unlike processes without noting the material difference.
- Expected economic shape: higher fixed cost, lower variable cost and faster cycle once stable.
- Main risks: tool lead time, expensive design changes, minimum order quantities and stranded tooling if the variant fails.

### B. Reconfigurable die
- Use adjustable pins, segmented supports or a reusable frame with replaceable contact faces.
- Include machine/cell allocation, configuration and locking time, compensation face, calibration, wear and inspection.
- State whether the supplier is quoting a shared existing cell or charging dedicated capital to this part.
- Expected economic shape: medium fixed cost and medium variable cost; benefit depends on reuse across geometries and sufficient quality/cycle performance.
- Main risks: surface marks, waviness, springback, setup time, force/stiffness limits, segment gaps and repeatability.

### C. Die-less forming
- Use CNC incremental sheet forming or another qualified flexible process without a dedicated matched die.
- Include blank cutting, clamps/support, forming path, tool wear, finishing, trimming, inspection and any required backing support.
- Quote material and thickness explicitly. If a polymer cabin panel cannot be made by the selected metal ISF route, quote a genuinely comparable metal-sheet variant or mark the route NOT APPLICABLE; do not force an invalid comparison.
- Expected economic shape: low dedicated tooling, higher per-part machine time and possible finishing.
- Main risks: thinning, geometry limits, springback, surface quality, accuracy, slow cycle and material mismatch.

### D. Additive manufacturing
- Quote the appropriate polymer/composite process and production-grade material, not a low-cost hobby print.
- Include design-for-additive engineering, build preparation, machine time, material, support removal, post-processing, finishing, inserts/fasteners, inspection and failed builds.
- State build orientation, infill/structure, anisotropy, process qualification, fire/heat/UV durability and batch consistency.
- Expected economic shape: low geometry-specific tooling, variable material/machine cost; may be strong for low quantities and complex geometry.
- Main risks: finish, strength directionality, ageing, cycle time, material cost and automotive-grade qualification.

## 4. Cost model

For route (r) and quantity (Q):

`TotalCost_r(Q)=F_r+Q\times V_r+R_r(Q)`

`AcceptedUnitCost_r(Q)=TotalCost_r(Q)/AcceptedParts_r(Q)`

Where:
- (F_r): one-time design, tool/cell setup, programming, fixtures and first-article cost allocated to this part;
- (V_r): recurring material, machine, labour, energy, finishing, inspection, packaging and logistics per attempted part;
- (R_r(Q)): scrap, rework, maintenance, calibration, warranty and other quantity-dependent costs;
- (AcceptedParts_r(Q)): quantity accepted after inspection, not quantity started.

Do not hide shared-cell capital. Report both:
1. **Incremental decision view:** what this part/program actually pays when using an existing qualified cell.
2. **Full investment view:** machine/cell capital, utilization, depreciation, maintenance, staffing and payback if the cell must be acquired for the program.

Include tax-exclusive and tax-inclusive supplier quotations separately. Record quote validity and assumptions.

### 4.1 Cost capture sheet

| Cost item | Hard die | Reconfigurable die | Die-less forming | Additive |
|---|---:|---:|---:|---:|
| CAD/DFM engineering | Quote | Quote | Quote | Quote |
| Tool/cell/fixture setup | Quote | Quote | Quote | Quote |
| Dedicated tooling | Quote | Quote | Nil/fixtures only if true | Nil/build setup if true |
| Material per attempted part | Quote | Quote | Quote | Quote |
| Machine time per part | Quote | Quote | Quote | Quote |
| Direct labour per part | Quote | Quote | Quote | Quote |
| Finishing/post-processing | Quote | Quote | Quote | Quote |
| Inspection/metrology | Quote | Quote | Quote | Quote |
| Scrap/rework rate | Measured/quoted | Measured/quoted | Measured/quoted | Measured/quoted |
| Maintenance/tool wear | Quote | Quote | Quote | Quote |
| Packaging/transport | Quote | Quote | Quote | Quote |
| Durability/qualification test | Quote | Quote | Quote | Quote |
| Lead time to first accepted part | Quote | Quote | Quote | Quote |
| Batch lead time at Q | Quote | Quote | Quote | Quote |

No numeric values are inserted until supplier quotations or measured runs exist. This avoids presenting invented India-market costs as facts.

## 5. Quantity comparison

Complete one row per route and quantity. Use the same CAD revision and acceptance criteria.

| Route | Q=10: total / unit / lead time | Q=100: total / unit / lead time | Q=1,000: total / unit / lead time | Current evidence |
|---|---|---|---|---|
| Hard die | Pending quote | Pending quote | Pending quote | UNKNOWN |
| Reconfigurable die | Pending quote | Pending quote | Pending quote | UNKNOWN |
| Die-less forming | Pending quote | Pending quote | Pending quote | UNKNOWN |
| Additive | Pending quote | Pending quote | Pending quote | UNKNOWN |

For every cell report:
- first accepted part lead time (calendar days);
- batch completion lead time (calendar days);
- total landed cost and cost per accepted part;
- yield and rework assumptions;
- capacity and number of machines/shifts;
- tooling ownership/storage/maintenance assumption;
- quote date, validity, tax and exclusions.

Do not equate "machine cycle time" with "customer lead time". Include engineering, procurement, queue, setup, first-article correction, finishing and inspection.

## 6. Break-even analysis

For two routes A and B with fixed costs (F_A,F_B) and recurring accepted-part costs (v_A,v_B), approximate break-even quantity is:

`Q^*=(F_A-F_B)/(v_B-v_A)`

Use this only when (v_A\ne v_B), both routes meet the same acceptance requirements and yield effects are included in the recurring cost. If the calculated value is negative or the denominator changes sign, interpret the cost curves directly rather than forcing a break-even result.

The model must show:
- hard-die vs reconfigurable-die crossover;
- hard-die vs die-less forming crossover;
- hard-die vs additive crossover;
- flexible-route crossover when a shared cell is already paid for;
- full-cell-investment crossover when new capital is required.

Run sensitivity for yield, cycle time, tool life, setup time, machine utilization, material price, finishing cost and engineering-change frequency. The result should identify not only the cheapest route but the range of quantities and geometry changes where each route wins.

## 7. Lead-time model

`LeadTime=DesignFreeze+Engineering+Procurement+ToolOrCellSetup+FirstArticle+Correction+BatchRun+Inspection`

Record overlapping tasks separately; do not simply sum parallel work. Report:
- time from frozen CAD to first accepted part;
- time from purchase order to first accepted part;
- time from purchase order to completed batch;
- time to make a geometry revision;
- time to switch the cell to another part;
- queue/wait time and supplier capacity.

The flexible route has a genuine advantage only if it reduces total lead time, not merely tool manufacturing time.

## 8. Physical quality and acceptance

Before quotes, freeze the part drawing and acceptance plan:
- dimensional datums and tolerances;
- fit against a master fixture/vehicle interface;
- surface class and visible-defect criteria;
- mass and allowable variation;
- retention, vibration and fatigue requirements;
- thermal, UV, chemical, odour and ageing tests as relevant;
- fire/smoke requirements applicable to the intended cabin location;
- edge safety and occupant contact;
- repairability and replacement time.

For forming routes measure thickness map, springback, wrinkles, cracks, surface waviness and repeatability. For additive measure orientation-dependent strength, porosity/defects, dimensional drift, finish and ageing. All routes require batch traceability and inspection.

The reference part is excluded from airbag, restraint and crash interfaces. If the final design enters any such zone, stop and select a different part or create a separate engineering/approval program.

## 9. Quote and experiment protocol

Obtain at least two independent quotations per route where a capable supplier exists. Every quote must include:
- CAD revision and material specification;
- quantity breaks at 10, 100 and 1,000;
- one-time engineering/tooling/setup;
- recurring part and finishing price;
- lead time to first accepted part and full batch;
- yield/scrap assumptions and quality guarantee;
- machine/cell capacity and scheduling;
- material certificates and traceability;
- testing, inspection and post-processing;
- quote validity, tax, transport and exclusions.

Then manufacture a small first article using each technically viable route. Measure it against the same drawing and acceptance plan. Replace quote assumptions with actual process data.

## 10. Decision gates

| Gate | Evidence | Decision |
|---|---|---|
| V0 — Part freeze | Approved CAD, material, function, interfaces and acceptance plan | No quote until frozen |
| V1 — Comparable quotes | Complete 10/100/1,000 quotations and lead-time assumptions | Reject incomplete/non-comparable quotes |
| V2 — First articles | Physical samples and common inspection report | Eliminate routes that fail requirements |
| V3 — Cost curves | Accepted-unit cost and lead-time curves with sensitivity | Identify winning quantity bands |
| V4 — Reuse test | Repeat a second geometry or revision on flexible cell | Prove whether reusable tooling actually saves setup/capital |
| V5 — Platform relevance | Map part-level savings to full variant economics | Continue only if savings are material at vehicle-program scale |

**Pass condition for the thesis:** at least one flexible route meets the same quality and functional requirements and demonstrates a material advantage at low quantity, with repeatability and a credible path to 100+ variants. A small saving on one isolated part is not enough; the result must be multiplied across the actual eligible part families and compared with added validation, paint, spares, inventory and service cost.

**Current result:** NO WINNER. All route costs, lead times, quality and break-even quantities remain UNKNOWN until quotes and physical trials exist.
