# G16-VEHICLE-001 — Configurable Vehicle Platform

**Revision:** 5.2 — programmable cold-forming architecture  
**Status:** NONCANONICAL v16 candidate. No prototype, certification, regulatory approval, supplier commitment or commercial validation is claimed.  
**Purpose:** Define a configurable vehicle architecture and a staged, evidence-led route from a small Indian customization studio to validated platform families.  
**Boundary:** Existing Garden canonical structures remain unchanged. This document is a proposal, not engineering approval or permission to modify a road vehicle.

## 1. Vision and operating rule

Treat the vehicle as a configurable product, but do not imply that every physical attribute is freely changeable. The system offers bounded choices on validated platform families. Customer-facing presets are separated from engineering controls; changes outside a documented and tested envelope are rejected or remain UNKNOWN.

The near-term business is a small, asset-light studio proving demand, quality and net contribution using customer-owned vehicles. A configurable vehicle platform is the long-term technical direction, not a claim of novelty or a near-term manufacturing commitment.

**Core rule: only configure within a documented platform envelope; UNKNOWN is not approval.**

## 2. Configuration envelope and control classes

### 2.1 Platform families

Each platform family has a frozen base specification: vehicle class, dimensions, body structure, occupant cell, crash load paths, restraints, powertrain, braking, steering, suspension, axle ratings, electrical architecture, thermal limits, approved wheel/tyre combinations and certified safety systems.

A platform family publishes minimum/maximum validated values for:
- overall dimensions and body styles;
- kerb mass, gross vehicle mass, payload and axle loads;
- occupant count and seat/restraint layouts;
- approved powertrain and energy-system variants;
- wheelbase, track, suspension and tyre combinations;
- electrical, thermal and cooling capacity;
- approved module interfaces and operating conditions.

No universal numeric ranges are asserted here. Values must come from OEM data, engineering substantiation and the applicable type-approval evidence. A dimension, mass shift, material, attachment or operating condition outside the approved envelope is UNKNOWN until assessed and validated. Extrapolation from a nearby configuration is not automatic.

### 2.2 Consumer controls

Customers select only pre-validated presets, themes and options:
- cabin appearance, trim colours and textures;
- approved seat-cover and floor-mat options;
- approved storage and organizer modules;
- approved lighting themes that do not change regulated lamps or telltales;
- approved infotainment and comfort options;
- approved NVH packages and finish levels.

The configurator shows the exact compatible package, installed mass, price, lead time, warranty terms and evidence state. It does not expose unrestricted dimensions, engine output, tank/battery placement, suspension geometry or safety-system changes as consumer sliders.

### 2.3 Engineering controls

Only a qualified and authorized upfitter/engineering organization may propose changes involving:
- load-bearing mounts, body structure, doors, roof, pillars, crash paths or restraints;
- powertrain, fuel system, battery, high-voltage or charging architecture;
- brakes, steering, suspension, axles, wheels/tyres or rated payload;
- structural dimensions, glazing, visibility or regulated lighting;
- changes requiring OEM, test-agency, registering-authority or insurer review.

Every such change requires a defined engineering change request, compatibility analysis, compliance pathway and evidence plan. If the pathway is not established, reject the work or retain UNKNOWN.

## 3. Vehicle architecture and door boundary

1. **Frozen platform/safety core:** frame or unibody, crash load paths, occupant cell, pillars, roof structure, floor, structural cross-members, suspension, steering, axles, brakes, wheels, powertrain mounts, energy systems, safety controls and restraint anchorages.
2. **Frozen door safety assembly:** door inner structure, intrusion beam, hinges, latch/striker reinforcement, structural attachments, side-impact sensor/airbag interfaces, wiring routes and any restraint/airbag mounting. These are not customer-configurable or casually replaceable.
3. **Conditional door modules:** outer door skin, handle finish, sill plate and interior door card may be replaceable only where the exact part and attachment method are approved for that vehicle. They must not interfere with side airbags, intrusion performance, seals, wiring, visibility, egress or crash behaviour. A cosmetic skin is not presumed safety-neutral.
4. **Body skin:** approved non-structural panels, finish, colour and trim. Any geometry/material effect on impact, aerodynamics, pedestrian protection, thermal behaviour or visibility triggers engineering review.
5. **Cabin modules:** approved seat covers, trim, storage, controls, displays and comfort modules. Seat frames, belts, anchorages, airbags and safety-critical wiring remain protected.
6. **Configuration and evidence software:** customer options, CAD/CAE, compatibility graph, costing, manufacturing instructions, inspection evidence, approvals and revision history.

Multiple platform families may eventually exist (compact, mid-size and commercial are planning categories only). Each family must have a published mass, payload, seating, powertrain and use envelope before sale. No numeric class envelope is asserted without OEM and engineering evidence.

## 4. AI design-to-production and shop-floor controls

AI is a design and workflow assistant, never the safety authority.

1. Capture use, occupants, budget, platform identity, exact vehicle variant, dimensions, condition and desired approved options.
2. Select an approved platform and package family.
3. Generate proposals only from parametric templates and approved component libraries.
4. Before a customer render is shown, generate manufacturable geometry and verify: complete BOM, closed geometry, units/dimensions, fit, draft angles where moulding applies, clip datums, fastener access, edge radii, tolerances, material specification, thermal/UV ratings, local CNC/laser-cut files and installation sequence.
5. Check mass, centre of gravity, axle loads, interfaces, visibility, cooling, thermal exposure, wiring, serviceability, water ingress and NVH.
6. Reject hard failures. An unresolved check is UNKNOWN, not a soft pass.
7. Produce versioned drawings, BOM, cut sheets, work instructions, inspection plan and vehicle build record.
8. Require named-role human review, physical fit checks and all required statutory/OEM approvals before release.

### 4.1 Donor-vehicle intake rejection

Before parts are ordered or labour begins, record:
- VIN/registration and exact make/model/year/variant;
- body-panel gaps, corrosion, prior repairs and visible structural damage;
- computer-vision inspection photographs;
- paint-depth readings at defined points;
- frame/chassis straightness evidence where relevant and available;
- OBD scan, warning lamps, SRS/airbag status and electrical faults;
- water ingress, seals, glass and existing NVH baseline;
- customer-declared accident, flood and repair history.

Reject or refer for specialist assessment any donor with structural damage, flood history, unexplained warning lamps, airbag/SRS faults, unsafe electrical condition, inconsistent identity, material corrosion or unverified repair. Computer vision is a screening aid; it cannot certify structural integrity. No parts are kitted and no paid installation starts until the intake record is signed.

### 4.2 AI traceability

Store model/provider identifier, model version, generation timestamp, prompt/brief, input files, component-library revision, generated output revision, validation results, reviewer role and sign-off timestamp. Customer data is not used for model training without explicit, separately recorded consent. Maintain a failure log of rejected outputs and reasons; use it to improve templates and checks. Validate BOM completeness, geometry closure, interface fit, unit sanity and manufacturing feasibility before human review.

## 5. Safety case, delta envelope and physical evidence

### 5.1 Safety case

Each platform and package family carries a versioned safety case: **claims → arguments → evidence → accountable reviewer**. A configuration is admissible only when it maps to applicable safety-case nodes and every required node has current evidence.

Assess, as applicable: crash/occupant protection; structure, joints, fatigue and durability; mass, centre of gravity, axle loads, braking, steering and stability; battery/fuel, electrical, thermal and fire safety; visibility and human factors; pedestrian protection; noise/emissions; software and cybersecurity.

### 5.2 Pilot delta envelope

The first studio pilot is restricted to non-structural cabin/NVH/legal-trim packages. Use these internal screening limits as conservative project controls, **not as statutory tolerances, OEM approval or an exemption from homologation**:

- added installed mass: maximum +10 kg per vehicle;
- added mass on either axle: maximum +5 kg, calculated from measured component locations and verified against vehicle ratings;
- no change to external dimensions, body shape, ride height, wheel/tyre size, powertrain, fuel/energy system, braking, steering, suspension, glazing, regulated lamps, restraints, airbags or structural attachments;
- no unmeasured mass, unknown material, unapproved adhesive or undocumented attachment;
- no exterior aerodynamic change in the pilot; therefore no aerodynamic delta is presumed acceptable.

Any exceedance, missing measurement, uncertain axle distribution, changed geometry, changed load path or interaction with a safety system sets the state to UNKNOWN and stops release pending qualified engineering and regulatory determination. The limits must be reviewed against the exact donor and OEM information before the first installation.

### 5.3 Hard re-test/review triggers

A full engineering change assessment and applicable physical retesting/approval are triggered by any change to crash structure/load path, door intrusion or restraint interfaces, airbag/SRS, seat/belt anchorages, dimensions, glazing/visibility, regulated lighting, brakes, steering, suspension, wheel/tyre specification, rated payload, powertrain, fuel/battery/high-voltage system, thermal/fire protection, or a mass/aero change outside the validated delta envelope.

### 5.4 PASS evidence bundle

A PASS must be tied to all of the following, not just CAD/CAE:
- exact VIN and registration, donor intake record and configuration revision;
- part numbers, supplier identity and supplier batch/lot IDs;
- material certificates where relevant and adhesive/sealant batch/expiry;
- fastener type, torque value and calibrated-tool record;
- clip type, datum and installation/retention check;
- photographs before, during and after installation;
- water-ingress/leak test record where panels, seals or openings were touched;
- baseline and post-work NVH record where NVH is sold;
- electrical/OBD/SRS fault scan before and after;
- inspection checklist, road-test scope where lawful, customer sign-off and named reviewer.

**States:** PASS = scoped evidence, inspections and approvals complete; FAIL = hard constraint violated; UNKNOWN = missing, stale, uncorrelated or insufficient evidence; CONDITIONAL = allowed only within explicit, enforceable limits. UNKNOWN is not approval. Simulation and AI cannot self-certify. One tested variant does not validate all variants; evidence reuse requires documented change-impact analysis.

## 6. Module contract and permanent vehicle record

Each module publishes revision, supplier, supported platform/variant, mounting and load limits, clearances, electrical/data/thermal/fluid interfaces, mass and dimensional effects, compatibility constraints, materials, safety evidence, cost, availability, lead time, installation steps, repair and recycling data.

The permanent build record includes platform and vehicle identity, VIN, module and supplier revisions/batches, dimensions, seats, payload, mass, axle loads, centre of gravity where measured, powertrain/energy, software, inspections, test evidence, approvals, installed cost, warranty start/end and release state. Add a 12-month/10,000-km (whichever occurs first) failure budget for fasteners, clips, seals, adhesives, trim retention, infotainment and LED harnesses. These are pilot warranty-monitoring horizons, not a claim about statutory warranty duration.

### 6A. Compatibility graph and test coverage

Represent compatibility as a typed constraint graph, not a flat checklist. Nodes include platform, vehicle variant, module, material, fastener, harness, software and process revision. Edges encode hard constraints (mounting, load, thermal, electrical, clearance, restraint/airbag, water ingress and regulatory scope) and soft preferences (cost, appearance, lead time and repairability). The solver may return FEASIBLE only when all hard constraints are evidenced; missing edges or out-of-domain combinations return UNKNOWN.

For each platform/package family, define reference configurations that cover minimum/maximum installed mass, worst axle-load shift, maximum electrical load, thermal worst case, water-ingress exposure and the most safety-sensitive interface. Select physical tests by failure mode and change impact, not by arbitrary pairwise combinations. Any untested combination inherits evidence only where a documented engineering argument demonstrates unchanged safety-relevant interfaces and bounded deltas.

Evidence-reuse examples:
- same trim material and attachment family, same location and load path, within validated mass/flammability/thermal limits: possible reuse after documented review;
- changed door card near side airbag, adhesive near a restraint interface, new harness route, altered seal geometry or changed structural attachment: no automatic reuse;
- any changed crash path, restraint, brake, steering, suspension, energy system or regulated dimension: fresh engineering assessment and required testing/approval.

No credible physical test count, laboratory cost or schedule is available yet. For a new body/platform family, record the test matrix, ARAI/ICAT/lab quotation, sample count, lead time and retest assumptions before approving the business case. Until obtained, test count, cost and duration are UNKNOWN.

### 6B. Interface governance

Assign a named engineering owner for each platform interface specification. Version interfaces using major/minor/patch semantics: major for breaking changes, minor for backward-compatible additions, patch for clarifications/defect corrections. Every module declares supported interface versions and deprecation dates. No silent interface change is accepted.

A designated technical authority arbitrates non-conforming parts, records concessions, blocks affected builds and decides whether supplier corrective action or de-qualification is required. No platform owner or technical authority is appointed by this document; roles must be named before Stage 2.

## 7. Manufacturing, partner qualification and lifetime upgrades

Use qualified body builders and specialists. Qualification minimums:
- verifiable business identity, relevant skill/training and named accountable technician;
- appropriate workshop safety, tools, calibration and documented work instructions;
- suitable liability and custody insurance confirmed for the actual work;
- traceable parts/material suppliers and batch records;
- photo/measurement evidence, inspection and rework process;
- written warranty scope, complaint handling and recall cooperation;
- periodic audit and current qualification status.

Maintain a partner register with scope, location, insurance validity, training, audit date, non-conformances and status. Suspend a partner after a safety-critical defect, falsified record, repeated quality failure or expired required cover; reinstate only after documented corrective action and re-audit.

Approved later upgrades may include panels, cabin modules, equipment or powertrain components only where the exact combination has passed compatibility and safety impact checks. Preserve vehicle identity, build/modification/inspection/repair/recall/software/warranty history.

### 7.1 Programmable cold sheet-forming and reusable tooling system

**Primary principle:** form suitable steel and aluminium sheet parts cold from digital geometry, using reusable CNC/robotic processes and configurable tooling. Avoid a dedicated hard die where a programmable process meets geometry, strength, surface, accuracy, rate and cost requirements. Use adaptive dies where they improve support, repeatability or cycle time. Use conventional dies where production volume or geometry justifies them.

This is a reusable manufacturing architecture, not one machine or die for every panel. Heating is not the default. Cold forming is preferred when the selected alloy, temper, thickness, geometry and deformation permit it. Warm/hot forming is a separately qualified exception.

#### 7.1.1 Process selection

Choose the least tooling-intensive process that passes engineering and economic requirements:

1. **Cutting and simple bending:** laser/waterjet/punch plus press brake or roll forming for blanks, brackets, flanges and simple profiles.
2. **CNC incremental sheet forming (ISF):** a rounded tool follows a path over a clamped sheet, progressively forming a 3D surface. Single-point forming may use backing support; two-point forming uses a supporting tool/die. First candidate for prototypes, one-offs, repair panels and low-volume variants where cycle time and local thinning are acceptable.
3. **Robotic incremental forming:** robot or multi-axis machine moves the tool. Flexible reach, but robot stiffness, deflection, calibration and accuracy under load must be proven. A stiff CNC gantry or press may be better for tighter tolerances.
4. **Multi-point configurable tooling:** adjustable pins form a reconfigurable surface and lock before forming. Use a continuous compensation sheet, flexible face or counter-tool to reduce pin imprint and distribute load.
5. **Segmented adaptive die:** repositionable segments create a supported contour for larger panels or higher loads. Validate segment gaps, contact pressure, surface continuity and locking strength.
6. **Hybrid cell:** reusable frame, configurable supports, CNC/robotic forming, standard clamps, replaceable wear faces, trimming, drilling and inspection.
7. **Conventional matched dies:** retain for very high-volume, fast-cycle, deep-draw, high-cosmetic or out-of-envelope parts.

No process is suitable merely because a CAD model exists. Geometry, material, formability, surface class, tolerance, cycle time and cost decide.

#### 7.1.2 Reusable cell architecture

A standard cell comprises replaceable subsystems:

- **Machine base:** rigid frame, CNC gantry or qualified robot/press, guarded work envelope and defined load capacity.
- **Sheet handling:** standard blank datums, clamps, locating pins, edge restraint and safe loading/unloading.
- **Forming head:** interchangeable rounded tools/holders, force or torque sensing where useful, tool identification and wear tracking.
- **Adaptive support:** configurable pin bed, segmented support or reusable counter-tool.
- **Motion/control:** multi-axis controller, collision limits, force/velocity limits, interlocks, emergency stop and safe recovery state.
- **Metrology:** calibrated probe and/or 3D scanner, reference artefacts, datum fixtures and traceable measurement.
- **Finishing:** trim, drill, deburr and edge-finish operations. Finishing must not hide unacceptable thinning, cracks or forming defects.
- **Data layer:** CAD/mesh, material/process database, toolpath, calibration, sensor stream, inspection, recipe revision and part genealogy.
- **Utilities:** electrical supply, extraction where required, lubrication/coolant management and safe material storage.

Standardize mechanical, electrical, data, safety and calibration interfaces across cells. A copied cell is not qualified until capability and calibration are verified.

#### 7.1.3 Material and blank definition

Every job has a traceable material definition, not a generic “steel” or “aluminium” label. Record:
- alloy/grade, temper and product standard;
- thickness and permitted tolerance;
- rolling direction and blank orientation;
- supplier, sheet/coil batch and certificate;
- tensile/yield data and elongation where available;
- forming-limit data or validated equivalent;
- anisotropy, bend-radius guidance and springback behaviour;
- coating, finish, protective film and lubrication compatibility;
- temperature limits and any approved warm-forming condition;
- substitutions and requalification rules.

Grades and tempers behave differently. A recipe is tied to an approved material specification and thickness range. Unknown properties block release.

#### 7.1.4 Digital part recipe

Each part has one version-controlled manufacturing package:
1. Native parametric CAD and neutral exchange geometry.
2. Part class: cosmetic/non-structural, functional, or safety/structural. Initial demonstrators are non-structural only.
3. Surface class, tolerances, datums, edge and hole requirements.
4. Blank outline, thickness, grade, temper, rolling direction and batch.
5. Forming strategy and machine selection, with reason.
6. Tool geometry/path, support/pin/segment positions and clamp plan.
7. Sequence, incremental depth/step, feed/speed, force limits and lubrication.
8. Predicted thinning, strain margin, springback and collision checks.
9. Trim/drill/finish operations and allowances.
10. Inspection points, scan alignment, acceptance limits and sampling plan.
11. Approved machine IDs, calibration state, process window and revision.
12. Operator instructions, hazards and stop conditions.

A released recipe is immutable. Geometry, material, thickness, machine, tool, path or process-window changes create a new revision and impact assessment. Store measured corrections separately; never silently overwrite an approved recipe.

#### 7.1.5 AI and simulation workflow

AI assists engineering; it does not replace mechanics, material tests or accountable review.

1. **Input:** brief, part envelope, interfaces, load case, appearance, cost target and platform variant.
2. **Geometry:** generate/modify parametric CAD within interface and clearance constraints.
3. **Manufacturability:** identify undercuts, inaccessible regions, minimum radii, blank feasibility, clamp zones and process limits.
4. **Process selection:** compare bending, ISF, robotic ISF, adaptive support and conventional tooling against volume, geometry, quality and cycle time.
5. **Physics simulation:** calibrated material models estimate strain, thinning, wrinkling, tearing, springback, tool force and collision. Simulation is planning evidence, not physical proof.
6. **Toolpath:** generate candidate paths, step sizes, support positions and sequence.
7. **Preflight:** check machine envelope, axes, tool reach, clamp collision, force/torque, safety zones, material/recipe match and calibration validity.
8. **Human release:** qualified engineer approves geometry, process and limits before first physical run.
9. **Closed-loop forming:** sensors record position, force/torque and machine state; stop on defined limits or abnormal behaviour.
10. **Metrology:** scan/probe against datums; compare nominal and actual geometry, thickness and surface.
11. **Correction:** calculate springback/systematic error; create a candidate compensated path. Review and re-run before accepting the new revision.
12. **Learning:** retain successful and failed runs with material batch, machine, tool, recipe and measured outcome. Improve predictions only inside a validated domain.

AI must expose uncertainty and out-of-domain conditions. It must not invent material properties, extrapolate a recipe to another alloy/machine, or mark a part PASS from a render or simulation.

#### 7.1.6 Forming failure modes and controls

Sheet forming is plastic deformation: material stretches, compresses, bends and springs back.

| Failure mode | Cause | Controls/evidence |
|---|---|---|
| Tearing/cracking | Local strain exceeds formability | Material data, forming-limit assessment, path/step adjustment, thickness/strain inspection |
| Excessive thinning | Strain concentration | Path/support redesign, sequence, thickness mapping and minimum-thickness limit |
| Wrinkling | Compressive instability or poor blank restraint | Clamp/blank-holder design, support, path and sequence |
| Springback | Elastic recovery after unloading | Material-specific compensation, scan, measured correction and repeatability |
| Surface waviness/pin marks | Discrete support/tool imprint | Compensation face, finer support pitch, contact-pressure control, surface scan |
| Dimensional drift | Machine compliance, calibration, thermal change or tool wear | Reference artefacts, stiffness checks, calibration, tool-life tracking |
| Robot deflection | Robot compliance under load | Load-dependent calibration, force limits, stiff gantry/press alternative |
| Edge/hole distortion | Sequence and local strain | Form/trim sequence, datum control and inspection |
| Fatigue/tool failure | Repeated loads, poor locking or wear | Fatigue qualification, locking verification, inspection and safe fail-state |

Cold does not mean force-free or risk-free. Never exceed a validated process window to rescue a failed part.

#### 7.1.7 Common digital manufacturing interface

Define a common recipe/cell interface:
- coordinate system, units, datums and geometry version;
- material specification and traceability;
- machine capability: axes, envelope, force, stiffness, speed and accuracy;
- tool/support identity;
- recipe format and controller version;
- calibration artefact and result;
- safety interlock and machine-state protocol;
- sensor/metrology data format;
- acceptance criteria, inspection report and part genealogy.

A receiving plant checks recipe compatibility, runs reference coupons, compares output with the originating cell and records correlation. If correlation fails, the recipe is not released there. Sharing a file does not prove identical parts.

#### 7.1.8 Demonstrator plan

**Stage A — material coupons**
- Select one documented mild-steel specification and one documented aluminium specification.
- Record thickness, grade/temper, rolling direction and certificates.
- Form bends, shallow domes, channels and controlled-curvature coupons.
- Measure force, geometry, thinning, surface, cracks, repeatability and cycle time.
- Establish separate safe process windows for each material.

**Stage B — one machine, multiple geometries**
- Use one programmable CNC/ISF setup and standard blank interface.
- Form at least five distinct non-structural demonstration parts from digital recipes without five dedicated matched dies.
- Include shallow curvature, compound curvature, channel/flange, local feature and a representative trim/body-skin-like panel.
- Repeat each recipe after setup removal/reload. Record any support fixtures; do not describe them as “no tooling”.

**Stage C — adaptive support comparison**
- Form selected parts using ISF alone and with multi-point/segmented support.
- Compare geometry, thinning, surface, force, cycle time, setup and rework.
- Keep adaptive support only where it measurably improves results.

**Stage D — second-cell transfer**
- Load a frozen recipe onto a second calibrated cell.
- Run reference coupons, correlate measurements and record offsets.
- Release only after the second cell meets the same acceptance criteria.

**Stage E — representative vehicle panel**
- Select one removable, non-load-bearing cosmetic panel.
- Confirm no effect on crash structure, pedestrian protection, visibility, lighting, sealing, thermal behaviour or safety interfaces.
- Inspect fit, edges, corrosion protection, water ingress where relevant and durability.
- No structural, door-safety, roof, pillar or crash-load-path parts in this demonstrator.

#### 7.1.9 Acceptance and records

For each trial record material/batch/certificate; blank dimensions/orientation; machine/controller/tool/support/calibration revisions; recipe/operator/reviewer; force/torque/motion/alarms; geometry against datums; thickness/strain at critical regions; surface defects; cycle/setup time; energy/labour/scrap/rework; repeatability; second-cell correlation; and final PASS/FAIL/UNKNOWN with reasons.

Set acceptance limits before the trial from part function, drawing tolerances, material/process capability and applicable standards. Do not invent universal accuracy, thinning, roughness or cycle-time thresholds. If no defensible limit exists, record the measurement and leave acceptance UNKNOWN.

#### 7.1.10 Economics and process choice

Compare total cost per accepted part:
- cell capital and useful life;
- tooling, support and wear-face cost;
- CAD/CAE and process-engineering time;
- setup and recipe preparation;
- cycle time, labour and energy;
- blank utilization, scrap and rework;
- trimming, finishing, corrosion protection and inspection;
- maintenance, calibration, tool replacement and downtime;
- quality failures, warranty exposure and throughput;
- recipe reuse across parts, models, batches and plants.

Calculate break-even volume/product mix against conventional dies, outsourced stamping, CNC machining and other feasible processes. ISF may suit low-volume/high-variation work but lose on cycle time at high volume. Dedicated stamping may be the rational choice for stable high-volume parts. No cost advantage is claimed before measured trials and quotations.

#### 7.1.11 Safety boundary

Initial work is limited to coupons and non-structural demonstrators. No crash-load, occupant-protection, restraint, door-intrusion, steering/braking/suspension or fuel/battery/high-voltage enclosure parts without a separate engineering program and applicable testing/approval.

Design machine guarding, safe loading, pinch/crush protection, tool retention, force limits, emergency stop, interlocks, stored-energy management and safe recovery before operation. Failed sensor, unlocked support, abnormal force, lost calibration or controller fault stops the cell in a defined safe state.

#### 7.1.12 Evidence status and decision

Incremental sheet forming, robotic forming, multi-point dies and adaptive tooling are established technology areas. This proposal combines them into a reusable recipe-driven cell architecture; it does not claim the underlying processes are new. Suitability for full-size automotive panels, cosmetic-grade surfaces, multi-material operation, high-volume cycle times and multi-plant transfer remains UNKNOWN until measured.

**Primary R&D hypothesis:** one programmable cold-forming system can make multiple qualified low-volume sheet geometries from stored digital recipes, reducing dependence on dedicated hard dies. **Supporting hypothesis:** adaptive supports improve the process window for selected shapes. Both require coupon, repeatability, representative-panel and second-cell trials.

## 8. Commercial sequence and pilot wedge

### Phase 1 — one-vehicle studio pilot

Begin with one donor model and one narrow package family: cabin refresh, non-structural NVH and lawful interior trim. Customer supplies the vehicle. The studio performs intake, design selection, pre-kitting, coordinates qualified specialists, checks quality and delivers the complete evidence record.

The initial pilot matrix is a separate candidate artifact: `G16-VEHICLE-001-PILOT-MATRIX.md`. It starts with one Maruti Suzuki Swift donor configuration as a planning hypothesis, not a confirmed market winner. Expand only after measured demand, supplier reliability and legal review.

### Phase 2 — 2–3 high-churn donor platforms

After the first pilot passes its gates, add no more than two additional Indian donor platforms. Select using local registration/population evidence, parts availability, owner demand, trim compatibility, installation repeatability, warranty risk and actual supplier quotes. Do not choose platforms solely from online popularity.

Standardize cabin, NVH and legal-trim SKUs. Target a 48–72 hour bay SLA from accepted intake to QC/water test and handover, excluding customer approval delays, parts shortages and external authority/insurer processing. Publish the clock start/stop rules and actual on-time percentage.

### Phase 3 — refurbishment/resale

Do not buy inventory vehicles until donor inspection, sourcing, warranty reserves, resale time and net unit economics have been demonstrated. Track capital days = calendar days from vehicle purchase to cleared resale proceeds. Hidden defect = defect discovered after the documented intake inspection. Net margin = sale proceeds less purchase price, parts, labour, transport, taxes, financing/capital cost, selling costs and warranty/recall reserve.

### Phase 4 — validated platform families

Only after engineering ownership, test coverage, regulatory pathway, qualified partners and paid demand are demonstrated. Potential product: configurable platform families, validated body/module catalogues, manufacturing workflow and lifecycle services. This remains a long-term option, not a current capability.

## 8A. Stage 1 economics, contract, liability and data

The following are explicit pilot hypotheses for measurement, not market facts:
- design/inspection fee: ₹1,500–₹2,500, credited against a purchased package;
- initial package price band: ₹12,000–₹20,000, finalized only after supplier quotations;
- target gross margin: at least 35% after parts and direct specialist labour;
- target contribution margin: at least 20% after payment, transport, rework and warranty reserve;
- 90-day target: 10 paid trials; enquiry-to-paid conversion at least 20%;
- rework below 5% of completed jobs; complaints below 5%; zero safety-critical incidents;
- target bay cycle: 48–72 hours for an accepted, fully-kitted job.

For the pilot, the studio is the customer-facing contracting party and is accountable for intake, scope definition, coordination, records, final QC and handover. Each specialist remains accountable for its own workmanship and must provide written scope, invoice, warranty and evidence. The customer retains responsibility for truthful vehicle history and vehicle documents. The contract must clearly state custody, keys, test-drive authorization, exclusions, pre-existing defects, storage, damage reporting, payment milestones, cancellation and dispute handling. These allocations do not remove any liability imposed by law.

Before accepting a vehicle, confirm insurance covers the vehicle while in workshop custody and any authorized movement/test. Confirm the studio and specialist insurance actually covers the work being performed. Obtain customer approval for the exact work order. If an airbag, SRS, electrical or other safety fault appears during or after work, stop delivery/use as appropriate, preserve diagnostic evidence, notify the customer and relevant insurer/OEM/authority as required, and investigate before release.

For each job, define who warrants each part and labour operation, remedy/repair process, claim window and escalation. Keep a reserve of at least 5% of package revenue as an initial warranty/rework reserve hypothesis; replace it with measured failure-cost data after 20 completed jobs. Separately budget 12-month/10,000-km monitoring for fasteners, clips, seals, adhesives, trim retention and infotainment/LED harnesses.

Store customer and vehicle data only for defined operational, warranty, safety and legal purposes. Proposed retention: build/safety/financial records for the period required by applicable law and contract, with a provisional 8-year internal target pending legal review; marketing/contact data separately and deletable on request where legally permitted. Restrict access by role, log access/export, and provide a customer handover copy. Do not promise deletion where retention is legally required.

Use a written pre/post inspection checklist, photo/measurement evidence and customer sign-off. Track enquiry-to-paid conversion, realised gross and contribution margin per vehicle, cycle time, on-time handover, rework, complaint rate, warranty cost and safety incidents. If 10 paid trials are not achieved in 90 days, or margins/quality miss the gate, pause expansion and redesign the offer.

## 9. India compliance and homologation pathway

Every job begins with a pre-flight compliance check against the exact vehicle, registration certificate (RC), applicable Central Motor Vehicles Rules (CMVR), Motor Vehicles Act, applicable AIS requirements, OEM instructions and insurer conditions. Section 52 restricts alterations that make RC particulars vary from manufacturer-specified particulars, subject to statutory provisions and prescribed approval routes. Do not assume a cosmetic label makes a structural or regulated change lawful.

### 9.1 Hard pilot exclusions and release gates

The pilot does not perform roof chopping, structural cutting/welding, changes to pillars/doors/occupant cell, wheelbase/track/ride-height changes, unapproved engine/fuel/battery conversions, restraint/airbag changes, prohibited lighting/sirens/flashers, or camouflage/military-style presentation that could breach applicable restrictions. If legality is uncertain, do not install.

- **RC gate:** compare proposed work with RC particulars. Where an RC-relevant change is proposed, obtain the required prior permission/inspection/endorsement from the registering authority and record the updated RC before release. A colour change is not part of the pilot; if ever proposed, confirm the RTO process and complete any required RC update before release.
- **Insurance gate:** disclose the exact modification to the insurer and obtain written confirmation/endorsement or written confirmation that no endorsement is required. No release while coverage is unresolved.
- **OEM gate:** record OEM guidance and warranty impact for the exact vehicle and work. Do not represent OEM warranty as preserved unless confirmed.
- **Lighting/telltale gate:** no change to regulated external lamps, telltales or warning logic in the pilot. Any future cluster or telltale work must retain applicable CMVR/AIS requirements, OEM fault indications and thermal escalation. A speed-risk bar may be an additional display only; it must not replace or misrepresent the legally compliant speedometer. Any secondary capped visual scale (for example, 100–120 km/h) must remain clearly secondary and must not suppress actual speed or required warnings.
- **Release gate:** signed intake, work order, inspection, evidence bundle, applicable approvals, insurer status and customer handover all complete.

### 9.2 Homologation pathway — status is UNKNOWN until confirmed

| Stage | Candidate route | Relevant body/authority | Key constraints | Current status |
|---|---|---|---|---|
| Stage 1: non-structural modification to an existing vehicle | Confirm whether work is outside regulated alteration; where applicable follow CMVR alteration/retrofitment process, prior permission and RC endorsement | Registering Authority; competent test agency such as ARAI/ICAT where required; OEM and insurer | Section 52, safety systems, electrical load, visibility, RC particulars, insurer and OEM conditions | UNKNOWN per exact package/vehicle |
| Stage 2: model-specific refresh package | Determine accessory approval or model-specific type-approval amendment/other prescribed route | ARAI/ICAT and MoRTH/CMVR framework as applicable; OEM | No interference with certified safety systems; repeatable installation and evidence | UNKNOWN |
| Stage 4: new platform/body family | Full applicable type-approval and homologation pathway for each vehicle category/configuration | ARAI/ICAT and MoRTH/competent authorities | Structural/crash, braking, stability, electrical/thermal, emissions/noise and category requirements | UNKNOWN |

Study precedent: Hero MotoCorp/Surge S32 received ARAI type approval in India's L2-5 category. It demonstrates that a distinct modular vehicle architecture can proceed through regulatory engagement and a defined category; it does not establish that this concept qualifies for the same route or that a passenger-car body conversion is approvable.

### 9.3 Used-vehicle GST and refurbishment accounts

For any later refurbishment/resale operation, model GST only after confirming the exact supplier status, transaction, vehicle class, purchase accounting and eligibility under the applicable second-hand goods margin scheme. From 16 January 2025, the notified rate for relevant old/used vehicle supplies was increased to 18%; for eligible registered-supplier transactions, GST is on the supplier's margin, not the full vehicle sale value. The margin computation can depend on whether depreciation was claimed; negative margin treatment and other conditions must be checked against the current notification/rules. Do not assume that every private resale or every vehicle transaction qualifies. Track vehicle purchase cost, refurbishment inputs, input-tax-credit treatment, sale value, margin, GST and compensation cess separately, with a Chartered Accountant confirming treatment before any transaction. Do not hard-code a no-cess assumption without checking the exact vehicle category and current notification.

## 10. Prior-art and comparator review starter set

This is a research queue, not a novelty conclusion.

| Comparator | Type | What to examine | Difference/questions for this proposal | Review state |
|---|---|---|---|---|
| Hero MotoCorp / Surge S32 | Modular vehicle platform | Class-shifting L2-5 architecture and ARAI approval | Different vehicle category and use; map modular interfaces and approval pathway | Initial public-source lead; full review pending |
| Volkswagen MQB | Shared OEM platform architecture | Common hard points and multiple vehicle models | Compare platform-family envelope and validated configuration control | Pending |
| Toyota TNGA | Shared OEM architecture | Platform strategy, body styles and vehicle dynamics | Compare fixed OEM platform choices with controlled customer/upfitter modules | Pending |
| Mahindra INGLO | EV skateboard/platform architecture | Battery, motor and body/platform separation | Compare energy-system integration and body interface constraints | Pending |
| OEM factory configurators | Consumer configurator | Bounded customer choices, pricing and option compatibility | Distinguish consumer options from engineering-authorized changes | Pending |
| Indian coachbuilders and specialist upfitters | Upfitter ecosystem | Custom bodies, interiors, accessibility and compliance workflow | Compare traceability, repeatability, evidence and QA process | Vendor/market survey pending |
| Aftermarket cabin/NVH/accessory installers | Aftermarket services | SKU design, installation time, warranty and rework | Compare documented build record and evidence-led quality workflow | Vendor/market survey pending |

## 11. Stop/go gates

All numeric values below are HYPOTHESES for the pilot and must be replaced by measured results. A safety-critical incident or unresolved legal issue overrides commercial metrics and stops the relevant work.

| Gate | Evidence required | Hypothesis to proceed | Decision |
|---|---|---|---|
| G0 → Phase 1 pilot | One donor, one package, written scope, insurance, legal pre-flight, supplier quotes, signed QC checklist | 1 vehicle passes intake; 100% required documents present; no UNKNOWN legal/safety gate | Start one controlled pilot |
| G1 → Phase 2 | 10 paid trials or 90-day review; invoices; job records; customer feedback | Gross margin ≥35%; contribution margin ≥20%; rework <5%; complaints <5%; zero safety-critical incidents | Add at most two donor platforms |
| G2 → Phase 3 | At least 20 completed package jobs and refurbishment sourcing model | Warranty/rework cost within reserve; realized positive contribution; 90% jobs within stated SLA; capital-days and resale data available | Consider one controlled refurbishment trial |
| G3 → Phase 4 | Validated platform family, named engineering owner, test matrix and lab quotations, regulatory pathway, partner and demand evidence | Test budget and schedule funded; at least one documented partner commitment; no unresolved safety/legal UNKNOWN | Begin platform-family feasibility program |

## 12. Definitions, Garden integration and status

**Capital days:** calendar days from purchase to cleared resale proceeds.  
**Hidden defect:** a defect found after the documented intake inspection.  
**Gross margin:** package revenue less direct parts and direct specialist labour, divided by package revenue.  
**Contribution margin:** revenue less direct costs, payment/transport, rework and warranty reserve, divided by revenue.  
**Safety case:** versioned claims, arguments, evidence and accountable reviewer for a platform/package family.  
**Delta envelope:** documented, bounded changes from the validated reference configuration; internal thresholds are not legal exemptions.

Reuse BIZ-001 and existing GSL/KR, Reason, Proof, Compare, REP, MCC, Human-Effect, RCC, VEI, ActionGate and assurance owners where applicable. Add no canonical object, relation, form, engine or authority. Keep this as a noncanonical candidate until separate review.

**Current status:** design specification and pilot hypotheses only. Engineering feasibility, exact legal pathway, homologation, model correlation, physical validation, supplier quotations, customer demand, unit economics and production readiness remain UNKNOWN until evidenced.
