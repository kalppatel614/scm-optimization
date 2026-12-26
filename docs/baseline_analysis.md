# Baseline Supply Chain Network Analysis

## 1. Project Overview

This report documents the baseline distribution network analysis for the fictional Company X.

The project uses synthetic and illustrative data to demonstrate a reusable supply chain network optimization framework. The data does not represent any real company's confidential or proprietary operations.

The baseline analysis assigns each demand zone to its geographically nearest depot without considering depot capacity constraints.

## 2. Network Configuration

| Network Component | Count |
|---|---:|
| Plants | 3 |
| Candidate Depots | 5 |
| Demand Zones | 12 |

- Total monthly plant capacity: 12,000 tonnes
- Total monthly depot capacity: 14,500 tonnes
- Total monthly demand: 10,000 tonnes

## 3. Baseline Methodology

The nearest-depot baseline follows these steps:

1. Calculate the distance between every depot and demand zone.
2. Identify the nearest depot for each demand zone.
3. Assign the entire demand of that zone to its nearest depot.
4. Calculate monthly secondary transportation cost.
5. Aggregate assigned demand and cost by depot.
6. Compare assigned demand against depot capacity.
7. Calculate overall network performance indicators.

### Transportation Cost Formula

Monthly secondary transportation cost is calculated as:

**Demand × Distance × Secondary Freight Rate**

The illustrative secondary freight rate is ₹5 per tonne-kilometre.

## 4. Baseline Performance Indicators

The analysis calculates the following KPIs:

- Total monthly demand
- Total monthly secondary transportation cost
- Demand-weighted average delivery distance
- Secondary transportation cost per tonne
- Depot-wise capacity utilization
- Depot-wise excess demand

Refer to `outputs/baseline_kpis.csv` for the calculated KPI values.

## 5. Depot Capacity Analysis

The nearest-depot method does not enforce depot capacity constraints.

Consequently, some depots may receive more demand than their available capacity.

This is an important limitation of the baseline approach.

Refer to `outputs/baseline_depot_summary.csv` for depot-level capacity utilization and overload information.

## 6. Zone-Level Assignment Results

Each of the 12 demand zones has been assigned to its nearest depot.

The zone-level results include:

- Demand zone
- Assigned nearest depot
- Nearest depot distance
- Monthly demand
- Monthly secondary transportation cost

Refer to `outputs/baseline_zone_assignments.csv`.

## 7. Visual Analysis

The baseline notebook contains three visualizations:

1. Secondary transportation cost by demand zone.
2. Assigned demand versus depot capacity.
3. Depot capacity utilization.

These visualizations help identify expensive delivery zones and potential depot capacity constraints.

## 8. Limitations

The baseline model has the following limitations:

- Depot assignments are based only on distance.
- Depot capacity constraints are not enforced.
- Plant-to-depot transportation costs are excluded.
- Depot fixed operating costs are excluded.
- Depot handling costs are excluded.
- The distance data is approximate and illustrative.
- No service-level or maximum delivery-distance constraints are applied.

Therefore, this baseline should be treated as a reference scenario rather than an operationally feasible optimized network.

## 9. Next Steps

The next phase will build on this baseline by developing more advanced network analysis and optimization models.

The eventual optimization framework will consider transportation costs, depot capacities, demand fulfillment, and depot operating costs.

The objective is to identify a lower-cost and operationally feasible distribution network.

## 10. Data Policy

All business data and assumptions used in this portfolio project are synthetic and illustrative.

Company X is fictional. The framework is designed to be reusable across different industries.