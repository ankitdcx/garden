# G16-VEHICLE-001 — Modular Vehicle Platform and Dignity-First Refurbishment Strategy

**Revision:** 2.0  
**Status:** NONCANONICAL / USER-DIRECTED v16 BUSINESS CANDIDATE. Engineering, regulatory, novelty and commercial validation are UNKNOWN.  
**Provenance:** User-directed concept, 2026-12-22.  
**Relationship:** Applied vehicle profile under [GARDEN-BIZ-001](GARDEN_BIZ_001_FRAMEWORK.md). No change to the general BIZ-001 framework or canonical v15.5.

## 1. Core business idea

Vehicle manufacturers primarily offer a **certified rolling chassis/platform** as the common foundation. Customers then choose or co-design the vehicle body and the rest of the configuration, instead of being restricted to a small set of complete factory-defined models.

The platform is a product family, not one universal chassis. Manufacturers may offer validated platform classes for different vehicle sizes, payloads, price bands, use cases and powertrain envelopes.

> Choose the platform and functional requirements; configure the vehicle around them.

AI-assisted configuration is an optional design service. It translates customer requirements into feasible proposals, detects conflicts, estimates cost and packaging, and generates body-design alternatives. It must not certify, approve or release a vehicle.

This is a proposed business model, not a claim that no similar company or technology exists. Prior art, market novelty, feasibility and commercial advantage are UNKNOWN.

## 2. Customer configuration surface

Where the selected platform supports it, customers may configure:

- **Body:** body style, dimensions, proportions, doors, windows, roof, cargo area, ground clearance, exterior panels and interior layout.
- **People and space:** number and arrangement of seats, access, luggage/cargo capacity, cabin dimensions and accessibility.
- **Powertrain:** engine/motor type, output class, drivetrain, transmission, hybrid/EV/combustion configuration and cooling package.
- **Energy:** fuel or energy type, tank/battery capacity, storage geometry, range target and charging/refuelling interfaces.
- **Vehicle behaviour:** payload, towing, performance, efficiency, ride, handling and intended terrain/use.
- **Appearance:** full colour palette, finishes, textures, trim, lighting signatures and interior/exterior details.
- **Equipment:** safety, comfort, connectivity, serviceability and optional accessories.

These are option families, not promises that every combination is compatible. Seat count, engine, fuel capacity, dimensions and other choices affect mass, crash structure, axle loads, cooling, braking, suspension, range, emissions, stability and legal classification. Only validated combinations may be offered. Unsupported combinations return UNKNOWN or are rejected.

Customers can select a preset, adjust bounded parameters, or request a new body design. Functional requirements must remain satisfied when the visual body changes.

## 3. Platform/body separation

Separate the architecture into controlled layers:

1. **Certified platform:** chassis/frame, crash load paths, suspension and steering interfaces, axles, brakes, wheels, powertrain mounting, thermal systems, electrical architecture, energy interfaces and safety-critical controls.
2. **Body structure:** occupant cell, crush zones, roof/side structures, doors, glazing, closures and mounting points whose geometry can affect crashworthiness or rollover protection.
3. **Body skin and styling:** exterior panels, surfaces, trim, colour and replaceable cosmetic elements, only where engineering confirms they do not compromise safety or performance.
4. **Interior and equipment:** seats, restraints, controls, displays, storage, accessibility and comfort systems within validated mounting, mass, electrical and occupant-protection limits.
5. **Configuration software:** customer choices, AI-assisted design, compatibility checks, bill of materials, cost and delivery estimates, versioning and approval records.

The body is not necessarily cosmetic. Geometry and materials can change aerodynamics, visibility, thermal behaviour, pedestrian protection, crash response, structural loads, water ingress and occupant safety. The platform/body boundary must be established by evidence for each platform.

## 4. AI design and manufacturing loop

1. Capture intended use, occupants, payload, budget, dimensions, energy preference, range and appearance.
2. Select a platform whose approved operating envelope can meet the requirements.
3. Generate a configuration schema from approved modules, interfaces and parameter bounds.
4. Use AI/CAD/CAE to propose body shapes, layouts, colours and component arrangements.
5. Check packaging, mass, centre of gravity, axle loads, thermal behaviour, aerodynamics, visibility, crashworthiness, structure, braking, handling, electrical safety and serviceability as applicable.
6. Reject invalid combinations; show trade-offs, unresolved checks, cost and lead-time effects.
7. Produce a versioned design, bill of materials, manufacturing instructions and traceability record.
8. Require qualified engineering review, physical tests, regulatory approvals and human release before manufacture, registration or road use.
9. Manufacture through qualified facilities; inspect and record the exact delivered configuration.
10. Support repairs, replacement panels, upgrades and later reconfiguration only within the approved envelope.

AI simplifies customer choice; it does not replace professional engineering, certification, statutory approval or accountable human decisions.

## 5. Shape-changing and adaptive hard surfaces — research track

The user also raised the possibility of a hard surface that can change shape. This is a **separate research option**, not a prerequisite and not an established production capability.

Investigate mechanically actuated panels and linkages; electromechanical, hydraulic or pneumatic morphing structures; shape-memory alloys and stimuli-responsive materials; compliant, auxetic or architected structures; origami-inspired folding; variable-stiffness laminates; and replaceable rigid panels that provide customization without changing shape in service.

Evaluate repeatability, fatigue, impact and crash behaviour, environmental durability, corrosion, temperature range, energy use, mass, noise, repairability, fail-safe state, cost and certification. A changing exterior must not create unsafe protrusions, pinch points, sharp edges, visibility obstruction or unpredictable crash behaviour. Prefer simple fixed or replaceable panels when they perform better. The business can begin with conventional bodies; dynamic morphing is optional future research.

## 6. Modular interface contract

Each platform and module should publish a versioned contract covering identity and revision; mounting geometry, fasteners, load limits and keep-out zones; electrical, data, thermal, cooling, fuel/energy and fluid interfaces; mass, centre-of-gravity, axle-load and dimensional envelopes; compatibility and incompatibility rules; safety evidence and regulatory scope; supplier, material, repair, recycling, cost, availability and lead time; manufacturing instructions and traceability.

A configuration is valid only if the **complete combination** passes all applicable constraints. Pairwise compatibility is insufficient when three or more modules interact.

A configuration record should include platform and body IDs/revisions, dimensions, seat count/layout, payload and cargo capacity, powertrain, drivetrain, energy type/capacity, axle loads, total mass, centre of gravity, selected modules, interface checks, safety and regulatory evidence, cost, lead time, engineering approval and release status.

A generated design is a proposal. PASS requires specified evidence; missing or stale evidence yields UNKNOWN; a failed hard constraint yields REJECTED.

## 7. Commercial model and user-directed free-use offer

The original platform business remains the long-term industrial vision: platform sales, qualified body manufacturing, engineering/design services, customization, optional equipment, repairs, replacement panels and licensed production partners. Compare with conventional complete-vehicle sales using matched lifecycle costs, quality, delivery time, safety, warranty and customer value. Chassis-only sales are not automatically cheaper or more profitable.

### Revision 2 — commercial priority and strategic thesis

The user's broader vehicle thesis is **anti-speed, pro-dignity**: prioritize safety, comfort, quietness, usability and a sense of quality over headline top speed, oversized engines or performance theatre. In ordinary urban use, the value proposition should be evaluated against real operating speeds, crash-energy consequences, time saved, energy use and total ownership cost. This is a design hypothesis, not a universal empirical finding; validate it against local traffic, crash and customer data.

A second thesis is **luxury-feel cost arbitrage**: perceived quality may be improved through carefully engineered cabin materials, upholstery, lighting, acoustic treatment, door/closure feel and surface finishing without reproducing the cost structure of a luxury vehicle. Do not imply that cosmetic cues equal luxury-vehicle safety, durability, refinement or engineering.

AI is a **workflow compressor, not a physics eraser**. It may assist vehicle sourcing, intake inspection, customer specification, CAD/CAM preparation, cut files, parts matching, production routing, quality records and after-sales support. It cannot bypass crash engineering, manufacturing cycle times, homologation, statutory alteration limits, warranty obligations or physical validation.

### Commercial tracks, ranked by execution proximity

1. **Near-term business — industrialized used-vehicle refurbishment.** Evaluate buying suitable depreciated vehicles, performing standardized model-specific cosmetic, cabin, acoustic/NVH and condition improvements, then reselling with transparent inspection and warranty terms. Start with a small number of high-volume donor models and repeatable packages. The proposed purchase discount of roughly 28–50%, refit spend around 10% of donor value and target net margin around 20% are hypotheses only—not validated economics. Measure acquisition price, hidden defects, reconditioning hours, parts availability, working-capital days, legal transfer/registration status, warranty reserve, resale time and realized net margin. Reject the model if verified margin depends on undisclosed defects, unsafe repairs or optimistic resale assumptions.

2. **Near-term product — model-specific dignity-refresh packages.** Offer bounded, itemized packages that may include seat/trim renewal, cabin touchpoints, lawful lighting upgrades, acoustic treatment, door seals/closure tuning and surface restoration. A ₹1 lakh reference package is a test price, not a universal price or cost claim. Fitment, electrical load, airbag compatibility, visibility, fire performance, occupant safety, vehicle warranty and registration/alteration rules must be checked for each donor model and component. A universal one-kit-fits-all claim is explicitly rejected.

3. **Long-term industrial vision — bounded modular platforms and AI-assisted customization.** Continue the original certified-platform/body configuration concept, but prioritize validated option families and limited combinatorial envelopes over arbitrary customer-created vehicles. Potentially test 3–4 options across a small number of well-defined configuration buckets only after engineering proves the complete combinations. OEM partnership or independent platform development remains an open route, not an assumed partnership.

4. **Research only — adaptive/morphing surfaces and reconfigurable tooling.** Shape-changing hard surfaces, configurable dies and broad mass-market body variation remain speculative. Conventional stamping, tooling loads, cycle time, fatigue, crash behaviour, repairability, spare-parts complexity and certification can defeat the economics. Prefer fixed, replaceable or mechanically simple panels unless a tested morphing solution demonstrates a clear lifecycle advantage.

### Concept disposition

- **Arbitrary cloth-like custom cars / universal shape-shifting dies:** DEFERRED / RESEARCH. Not a credible mass-market assumption without evidence on tooling, throughput, crash validation, durability and cost.
- **Bounded modular platform with a frozen safety core:** RETAIN as the long-term industrial candidate, conditional on platform-specific certification and full-combination validation.
- **Low-cost vehicle transformed into a radically different premium body style:** CONDITIONAL / HIGH RISK. Proportions, roofline, occupant cell, crash structure, visibility, weight distribution, structural attachments and Indian alteration/registration rules may make the transformation infeasible or uneconomic.
- **Capped city-coupe instrument cluster:** RETAIN as a UX concept for a calm, legible speed display, range/energy information and speed-risk feedback. It must not replace mandatory telltales, warnings, speedometer requirements or homologated displays; test comprehension and distraction.
- **Industrialized used-car refit:** PRIORITY VALIDATION TRACK. It is the most executable business hypothesis in this set, not yet a proven profitable business.
- **₹1 lakh universal “make my car look expensive” pack:** REJECT as a universal fitment proposition; retain only as model-specific, safety- and law-compliant packages.

### Best-fit operating models

- **Independent refurbishment hub:** strongest initial fit for repeatable, model-specific donor refurbishment; avoid new-car manufacturing complexity and focus on inspection, fitment quality, transparent condition grading and after-sales accountability.
- **Legacy OEM:** potentially suitable for certified used-vehicle programs, accessories or approved refresh packages. Heavy re-skinning at scale may conflict with existing tooling utilization, warranty exposure, product-line economics and cannibalization; this is a hypothesis to test, not a blanket claim about any manufacturer.
- **Individual owner:** strongest fit for a bounded, model-specific comfort, cabin and appearance refresh—not an unrestricted body conversion.

The operating principle is to **match the numbers**: no project advances on attractive styling or a headline resale margin alone. Use matched donor/after-refit comparisons, itemized cost, independent condition checks and realized transactions.

**User-directed goodwill offer:** the user wants this vehicle concept made freely available to all Indian automotive companies, and expressly names **Honda and Chrysler** as additional intended recipients. Record this as the user's intended no-fee, non-exclusive offer to use the vehicle concept. It does not grant the Garden framework, Garden branding, other proprietary candidates, third-party IP, manufacturers' existing platform designs, or rights the user does not control. Implementing companies retain their engineering, regulatory, IP and commercial responsibilities. A formal legal instrument, if needed, must state the scope precisely.

## 8. Validation and falsifiers

Compare with conventional complete vehicles, existing skateboard/chassis platforms, coachbuilding, body-on-frame and unibody variants, modular vehicle architectures, aftermarket customization and digital configurators.

Required work: prior-art and market scan; platform-specific interface/configuration coverage; crash, structural, braking, handling, thermal, electrical, emissions and durability tests; homologation route for each market and vehicle class; manufacturing yield, tooling, body-change cost and lead time; warranty and service responsibility; total cost of ownership, demand, affordability and residual value; connected/AI security and privacy; independent matched-baseline comparison.

Falsifiers include customization costing more than its customer value; safety or warranty gaps at the platform/body boundary; too few validated combinations; tooling and testing erasing manufacturing savings; increased delivery failures; or existing alternatives delivering the same benefit more effectively.

**Current status:** concept captured. Engineering, prototypes, supplier model, regulatory route, market validation, patentability and freedom to operate are UNKNOWN. No vehicle is certified, approved, manufactured or authorized for road use by this document.

## 9. Garden integration and boundaries

- Reuse BIZ-001's platform, module registry, compatibility constraints, configuration, cost optimization, traceability and falsification method.
- Reuse existing GSL/KR, Reason, Compare, Proof, REP, MCC, Human-Effect, RCC, VEI, ActionGate and assurance owners where applicable; create no new canonical object, relation, form, engine or authority.
- Keep customer preference separate from technical feasibility and legal permission.
- Preserve human accountability for safety-critical engineering and release.
- Keep this a noncanonical v16 business candidate. Do not change canonical v15.5, LICENSE, existing BIZ-001 rights or other candidates.

**Admission:** not requested or implied. Specification, proof, prototype, empirical validation, certification, commercial deployment and canonical admission remain distinct.


## 10. Revision 2 decision record

Revision 2 preserves the original configurable certified-platform concept but changes the order of commercial investigation: used-vehicle refurbishment first; model-specific dignity-refresh packages second; bounded modular new-vehicle platforms third; morphing surfaces and configurable dies as research only. This is a prioritization decision for validation, not proof of feasibility, market novelty, profitability or superiority.

The first pilot should use a narrow donor-model set, written intake and rejection criteria, a fully itemized bill of materials and labour record, pre/post inspection, lawful parts and alteration checks, a warranty reserve, and independently reconciled sale proceeds. Publish the actual sample size and losses as well as successful cases. Do not scale until repeatability and realized unit economics are demonstrated.

**Revision 2 status:** strategy consolidated; no prototype, pilot, customer demand, supplier agreement, OEM interest, legal clearance or profit rate is established. All such claims remain UNKNOWN pending evidence.


## 11. Revision 3 — computational safety engineering and AI-assisted validation

The vehicle platform is intended to be **calculation-led and evidence-validated**. Safety-critical behaviour should be represented in explicit engineering models wherever practical. AI can help create and compare candidate designs, automate model setup, explore parameter spaces, detect anomalies, prioritize tests and explain trade-offs. It is not itself a source of safety authority, and a plausible simulation result is not proof that a manufactured vehicle is safe.

### 11.1 Safety domains to model

For each platform and affected configuration, identify applicable models and acceptance criteria for:

- **Crashworthiness and occupant protection:** structural load paths, deformation, intrusion, energy absorption, restraint geometry and performance, occupant injury measures, rollover protection and relevant impact modes.
- **Structure and durability:** static and dynamic loads, bending, torsion, fatigue, welds and joints, fasteners, material variability, corrosion, vibration and service life.
- **Vehicle dynamics:** mass properties, centre of gravity, axle loads, braking, steering, suspension, traction, handling, stability and rollover propensity across payload and operating conditions.
- **Thermal and energy systems:** engine/motor, battery, charging, fuel storage, cooling, thermal propagation, fire exposure, electrical isolation and fault conditions as applicable.
- **Visibility and human factors:** direct and indirect vision, lighting, glare, controls, displays, reach, ingress/egress, occupant accommodation and foreseeable misuse.
- **Pedestrian/road-user and environmental interaction:** external geometry, projections, pedestrian protection, noise, emissions and aerodynamic effects where applicable.
- **Electrical, software and functional safety:** power distribution, wiring protection, fault detection, fail-safe behaviour, control-system interactions, cybersecurity and software update integrity where applicable.

The applicable domain set depends on vehicle class, market, powertrain and configuration. The list is a coverage prompt, not a claim that every item applies identically to every vehicle.

### 11.2 Computational workflow

1. **Define the configuration envelope.** Freeze platform revision, body structure, material specifications, module interfaces, mass/payload bounds, occupants, operating conditions and intended regulatory markets.
2. **Create traceable models.** Link geometry, material data, loads, boundary conditions, solver versions, assumptions, acceptance criteria and source requirements to the exact configuration revision.
3. **Run deterministic engineering checks.** Use established structural, crash, multibody dynamics, CFD, thermal, electrical and control-system methods as applicable. Use hand calculations and simplified independent models as sanity checks where suitable.
4. **Explore the design space.** Use parameter sweeps, sensitivity analysis, design-of-experiments, optimization and carefully bounded AI surrogate models to identify weak points and high-risk combinations. Surrogates may prioritize or approximate; they must not silently replace required high-fidelity analyses or tests.
5. **Quantify uncertainty.** Evaluate material and manufacturing variation, tolerances, load uncertainty, model-form error, environmental conditions, ageing and numerical convergence. Report margins and uncertainty, not just a binary pass.
6. **Validate the models.** Correlate predictions with physical component, subsystem and vehicle tests. Record discrepancies, calibration limits and the conditions under which the model is valid. Calibration to one test is not independent validation across all conditions.
7. **Test representative and worst-case configurations.** Select tests using documented engineering rationale, sensitivity and equivalence classes. Include boundary cases and interaction effects; pairwise compatibility alone is not sufficient for multi-module systems.
8. **Review and release.** Qualified engineers review evidence, deviations, unresolved risks and regulatory obligations. Required physical tests, statutory approvals and accountable human sign-off remain release gates.
9. **Maintain configuration identity.** Tie every analysis, test, production batch, inspection and delivered vehicle to immutable platform, body, module, software and material revisions. A relevant change triggers documented impact analysis and revalidation.

### 11.3 Evidence states and fail-closed rules

- **PASS:** all required checks for the defined scope have acceptable, current evidence and required reviews are complete.
- **FAIL:** a hard engineering, safety or legal constraint is violated; the configuration is rejected or redesigned.
- **UNKNOWN:** evidence is missing, stale, out of scope, uncorrelated, or uncertainty exceeds the allowed bound. UNKNOWN is not approval.
- **CONDITIONAL:** a configuration is permitted only within explicit operating, payload, maintenance, component or market restrictions, all of which must be enforceable and recorded.

No AI-generated design, optimizer output, simulation-only result or customer-selected combination may move itself to PASS. A model result is valid only for its documented assumptions, scope, software version, material data and configuration identity.

### 11.4 Reuse without overclaiming

A validated platform core and module family can reduce repeated work when their interfaces and load paths are genuinely unchanged. Reuse requires a documented change-impact assessment. Changes to body geometry, roof/door structure, seats/restraints, glazing, mass, centre of gravity, powertrain, battery/fuel storage, suspension, brakes, software or manufacturing process may invalidate some or all prior evidence. The system should identify affected analyses and tests rather than presume either total invalidation or automatic carry-over.

The aim is not to crash-test every theoretical combination blindly, nor to infer universal safety from a single representative test. Use engineering equivalence classes, sensitivity and worst-case selection to reduce redundant testing, then substantiate the approach with model correlation, physical tests and regulatory acceptance for the applicable vehicle class and market.

### 11.5 Safety-engineering platform as a product capability

The differentiating software layer could become a reusable **vehicle configuration and engineering platform**: a versioned library of certified/qualified platform envelopes, component interfaces, material data, validated models, test evidence, constraints and approved configuration families. AI becomes the design-space exploration and workflow-compression layer; conventional engineering methods, physical evidence and statutory processes remain authoritative.

This capability may serve OEMs, body builders, refurbishment businesses and approved aftermarket suppliers. Its value must be demonstrated through reduced engineering time/cost without reduced safety, quality or regulatory compliance. No such efficiency or certification capability is currently demonstrated by this candidate.

**Revision 3 status:** computational safety engineering is added as a core architectural requirement and potential platform capability. No validated vehicle model, correlated simulation, physical test, certification, regulatory acceptance, safety performance or engineering-cost reduction is claimed. All remain UNKNOWN pending evidence.
