# Methodology

## Simulation assumptions

One-hour intervals. Load and solar are average kW during each interval; energy in kWh equals power times one hour. The battery has 40 kWh capacity, 10 kW charge/discharge limits and 95% efficiency in each direction (90.25% round-trip). All scenarios start with zero stored energy. Synthetic tariffs are 0.10 before 06:00, 0.34 from 17:00 to 21:59, and 0.19 otherwise, in arbitrary monetary units per kWh.

## Policies

No battery: no dispatch. Self-consumption: charge from current surplus, discharge to cover current deficit. Coordinated: charge current surplus, discharge during peak tariff, and charge at cheap tariff up to capacity minus forecast daytime surplus adjusted for efficiency. Forecasts average previously observed values at the same hour; the initial fallback is a fixed load profile and zero solar. Current-hour observations are available at decision time. These policies do not anticipate realized future noise.

## Accounting

Positive battery AC flow means charge. For charge, SOC increases by AC energy times efficiency; for discharge it decreases by delivered AC energy divided by efficiency. Grid net power = load - solar + battery AC flow. Import and export are nonnegative positive and negative parts of net power respectively. Cost sums import energy times tariff. No export revenue, demand charges or terminal stored-energy value. Peak import is maximum hourly import power.

## Evaluation

Solar scale factors 0.5, 1.0 and 1.5, 30 seeds each, seven days, three policies on paired traces. The CSV summaries report arithmetic means, not confidence intervals. Example dispatch is the coordinated strategy with scale 1 and seed 0. Tests verify energy balance, charge limits, SOC bounds, deterministic generation, historical forecasts and baseline cost. Cost reductions alone are not evidence of lower consumption, emissions or real-world savings.
