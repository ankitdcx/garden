# G16-MOBILITY-001 — Demand-Responsive Modular Passenger Transport

**Revision:** 1.0 — initial concept  
**Status:** NONCANONICAL v16 candidate; concept only. No prototype, operational trial or measured efficiency gain is claimed.  
**Scope:** A technical architecture combining reconfigurable aircraft passenger interiors, modular rail consists and demand-responsive fleet scheduling. This is separate from G16-VEHICLE-001, which concerns configurable road-vehicle platforms.

## 1. Core idea

Treat passenger capacity as something that can be configured and scheduled close to the time it is needed, rather than as a permanently fixed arrangement.

The system has three connected layers:

1. **Configurable passenger space:** change the interior layout of an aircraft between journeys using interchangeable modules.
2. **Composable vehicles:** form trains from multiple small or large passenger units, joining or separating units as route demand changes.
3. **Fluid service planning:** continuously match departure frequency, vehicle size, interior layout and route capacity to actual and forecast demand, subject to physical infrastructure and operating constraints.

The objective is to reduce unused capacity, unnecessary carried mass, idle vehicles and empty running while retaining reliable service and adequate operating reserves. The system does not assume that all waste can be eliminated.

## 2. Aircraft: configurable passenger environment

### 2.1 Permanent shell and removable interior

Keep the aircraft's primary structure and essential safety infrastructure fixed. Make as much of the passenger environment as practicable interchangeable.

Potential removable modules include:

- conventional passenger seats and seat rows;
- lie-flat seats and individual beds;
- bunk modules, including vertically stacked sleeping arrangements where safe access and clearance permit;
- small private rooms or semi-private spaces formed from partitions;
- family or group seating arrangements;
- luggage, cargo and personal-storage modules;
- service, work and accessibility modules.

The layout can vary by route length, journey duration, passenger mix, booking demand, fare demand and the amount of space required for baggage or service equipment.

### 2.2 Standardized interfaces

Each module uses a controlled interface family for:

- structural attachment and retention;
- floor rails, mounting datums and load transfer;
- electrical power and data;
- ventilation and thermal management where needed;
- service connections where applicable;
- module identification, configuration status and maintenance records.

A module is installable only in a compatible position and configuration. The compatibility system checks dimensions, mass, centre of gravity, floor loading, restraint needs, clearances, electrical loads, ventilation, access and maintenance requirements.

### 2.3 Fast turnaround reconfiguration

The target concept is to change a cabin layout between flights using a small ground team or automated handling equipment. The initial planning target is approximately 10–30 minutes with 2–3 people or an equivalent robotic workflow. This is a design target to test, not a demonstrated turnaround time.

A configuration plan is generated before the aircraft reaches the stand. Modules are staged in the required order, removed modules are routed to storage or another aircraft, and the next layout is installed and checked through a defined sequence.

The design should minimize the mass of unused furniture and fittings carried on each flight. Modules not needed for a particular journey remain on the ground or are moved to another aircraft when operationally useful.

### 2.4 Space and revenue allocation

The planner chooses among seats, beds, bunks, rooms, storage and service space based on expected demand and journey duration. It compares the revenue and utility of each feasible layout rather than assuming one cabin arrangement is optimal for every flight.

When capacity is expected to remain unused, the system can offer an upgrade or additional space to passengers at low or zero incremental fare, subject to safe occupancy and service constraints. This turns otherwise unused capacity into a passenger benefit instead of treating every empty space as lost inventory.

## 3. Rail: modular train consists

### 3.1 Replace the fixed-length assumption

Instead of treating every train as one long, fixed formation, build a fleet from multiple connectable passenger units. Units can be small or large and can be combined into a longer consist when demand requires it, or separated when demand is lower or routes diverge.

A unit may contain passenger seating, accessible space, luggage, bicycles, cargo, sleeping accommodation or other defined uses. Unit size, door count and internal layout can vary by function.

### 3.2 More useful door distribution

The conventional pattern of a long train with only a few widely spaced passenger doors can create concentrated boarding and alighting points. A modular design can distribute doors across more of the passenger length, with door number and placement selected for the unit's intended use.

Door placement must be coordinated with platform height and length, passenger circulation, accessibility, emergency egress, structural strength and safe coupling interfaces. The objective is faster and more evenly distributed boarding, not simply the maximum possible number of doors.

### 3.3 Join, split and route

Units use standardized mechanical, electrical, control and passenger-interface connections. Compatible units can be joined into a consist before a high-demand segment and separated at a suitable interchange or terminal when their onward destinations or demand profiles differ.

The operating plan determines:
- which units travel together;
- where joining and splitting can occur;
- how passengers remain on the correct unit or transfer safely;
- how power, braking, control, communications and door systems behave across the consist;
- where spare units are stored, inspected, cleaned and repositioned.

Joining and splitting is performed only at locations and under procedures designed for that operation. A train is never treated as safely separable merely because its mechanical connection can be released.

## 4. Fluid frequency and demand-matched service

### 4.1 Service is a capacity plan, not only a fixed timetable

Offer frequent planned service—an hourly departure can be a baseline in a suitable market—while allowing the actual departure plan and vehicle formation to adapt to demand.

The system can add, remove, combine or retime capacity as bookings and forecasts change. A departure is planned around the combination of passenger demand, available vehicles, route capacity and infrastructure access, rather than assuming that the same train length must run at every time.

Passengers and freight can be allocated to the available departures and units according to their origin, destination, desired travel window and service requirements.

### 4.2 Demand inputs

The planner can use:
- reservations, ticket sales and cancellations;
- historical demand by route, day and time;
- current passenger and freight loads;
- connecting services and transfer demand;
- events, holidays, weather and disruption forecasts;
- vehicle location, availability, maintenance and turnaround state;
- crew availability and duty constraints;
- station, platform, track and terminal capacity.

Forecasts remain uncertain. The operating plan must retain reserves and provide a fallback when demand, travel time or infrastructure availability differs from prediction.

### 4.3 Dynamic formation

For each route segment, the planner selects a feasible combination of units. A busy central segment can receive a longer formation; a lightly used branch can receive a smaller unit; units can be recombined for the next shared high-demand segment.

The system should optimize the whole journey network rather than maximize the load of one departure in isolation. It must account for the downstream availability of units, repositioning, connection reliability, passenger transfer cost and the consequences of delaying or splitting a service.

## 5. Airport slots and ground capacity as planning variables

Aircraft scheduling adds infrastructure constraints that do not apply in the same way to rail. The planner must treat airport access as a limited, time-dependent resource.

Relevant inputs include:
- departure and arrival slot availability;
- runway and airspace capacity;
- gates, stands and remote parking positions;
- aircraft turnaround and cabin-conversion time;
- overnight aircraft parking and maintenance access;
- crew and ground-handler availability;
- passenger connection windows and terminal capacity.

Airports can expose available time windows and ground-resource capacity to the scheduling system. The planner then matches aircraft, route, cabin configuration and departure time to the available combination of slot and ground resources.

An aircraft slot by itself is not enough: a feasible plan also needs a usable stand, adequate turnaround time, ground handling, passenger processing and a viable onward aircraft rotation. If the required resources are unavailable, the planner changes the time, aircraft, route or capacity plan instead of assuming the slot can be used.

## 6. Shared optimization layer

A rolling-horizon optimizer coordinates aircraft layouts, rail formations and service frequency. It can use a combination of demand forecasting, constraint programming, mixed-integer optimization, network-flow methods and simulation.

A simplified objective is:

`Minimize C = w_1 U + w_2 I + w_3 E + w_4 D + w_5 R`

where:
- `U` = unused passenger capacity;
- `I` = idle vehicle and module time;
- `E` = empty repositioning and unnecessary carried mass;
- `D` = passenger delay, missed connections and transfer burden;
- `R` = operational risk and loss of reserve capacity;
- `w_i` = context-dependent weights.

The objective is subject to hard constraints, including:
- structural loads, mass, balance and module compatibility;
- passenger occupancy, access, egress and emergency systems;
- vehicle availability, maintenance and turnaround;
- train length, platform, track, braking and coupling limits;
- airport slots, stands, runway and ground-resource capacity;
- crew, connection and operating-time constraints;
- minimum reserve capacity and recovery options.

Safety and physical feasibility are hard constraints, not tradeable terms in the economic objective. The optimizer may rank feasible plans, but it cannot make an infeasible configuration acceptable by assigning it a lower cost.

## 7. Operating cycle

1. Collect bookings, forecasts, infrastructure availability and fleet state.
2. Forecast demand by route segment and time window.
3. Generate feasible aircraft cabin layouts and rail unit combinations.
4. Allocate departures, slots, stands, platforms, crews and ground resources.
5. Stage the required modules and vehicle units before the service window.
6. Configure, inspect and release each vehicle for its planned operation.
7. Monitor actual demand, delays, disruptions and resource changes.
8. Re-optimize future departures and formations within a controlled change window.
9. Return, clean, inspect, store, maintain or reposition unused modules and units.

Passenger commitments should not be changed arbitrarily. Replanning must preserve confirmed journeys or provide a defined alternative when disruption makes the original plan impossible.

## 8. Expected advantages and hypotheses to test

Potential advantages:
- cabin layouts better matched to flight duration and passenger demand;
- less unnecessary interior mass carried on each flight;
- more ways to use the same aircraft volume for seats, beds, bunks, rooms or storage;
- faster and more distributed train boarding through better door placement;
- train capacity that follows demand by joining and separating units;
- more frequent service without requiring every departure to carry the same fixed capacity;
- improved use of aircraft slots, stands, platforms and vehicle rotations;
- fewer empty seats, unused modules and idle vehicles;
- passenger upgrades or extra space when capacity would otherwise remain unused.

These are hypotheses, not measured results. The concept should be compared against fixed-layout aircraft, fixed-formation trains and conventional fixed-timetable planning using total operating cost, energy, mass, passenger waiting time, punctuality, fleet utilization, turnaround time, empty running, maintenance burden and disruption recovery.

## 9. Initial validation sequence

1. **Cabin-layout simulation:** compare seat-only, seat/bed, bunk, room and storage layouts for mass, capacity, access, balance and turnaround.
2. **Module handling trial:** measure installation, removal, inspection, staging, storage and conversion time for a small set of cabin modules.
3. **Rail formation simulation:** compare fixed-length trains with small/large modular units across routes with varying demand and branching.
4. **Door-flow study:** measure boarding and alighting time, platform dwell and passenger circulation for different door distributions.
5. **Fluid timetable simulation:** compare fixed departures with demand-responsive headways and dynamic unit allocation under uncertain demand.
6. **Airport resource simulation:** include slots, stands, turnaround, parking and aircraft rotations in the same scheduling model.
7. **Disruption tests:** test missed connections, late vehicles, unavailable modules, closed platforms, unavailable stands, weather and sudden demand changes.

A useful result must show whole-network performance, not only a favorable isolated route or flight.

## 10. Design principle

**Configure the passenger space, compose the vehicle capacity and adapt the departure plan to demand.**

Keep the permanent structure and essential safety systems stable; make the passenger environment and fleet formation modular; and let a continuously updated planner coordinate demand, time, capacity and infrastructure. The target is a transport system that carries the right configuration and amount of capacity at the right time, without assuming that one fixed vehicle layout, length or timetable fits every journey.
