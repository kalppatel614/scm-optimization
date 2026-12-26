
# Phase 5 – Direct Plant-to-Zone Transportation Optimization

## 1. Project Overview

This phase develops a direct transportation optimization model for the fictional Company X.

The model determines the optimal quantity of goods to transport directly from manufacturing plants to demand zones while minimizing total transportation cost.

All business data, capacities, demand values, transportation rates, and distances used in this project are synthetic and illustrative assumptions.

## 2. Network Structure

The direct transportation network contains:

- 3 manufacturing plants
- 12 demand zones
- 36 possible plant-to-zone shipping routes

The model does not use intermediate depots.

## 3. Optimization Objective

The objective is to minimize total direct transportation cost.

Total Transportation Cost =
Sum of (Shipment Quantity × Transportation Cost per Tonne)

Transportation cost per tonne is calculated using:

Transportation Cost per Tonne =
Distance × Direct Freight Rate

Illustrative direct freight rate: INR 4.00 per tonne-kilometre.

## 4. Decision Variables

The model uses continuous non-negative decision variables:

X[p,z] = Quantity shipped from plant p to demand zone z.

There are 36 decision variables.

## 5. Constraints

### Plant Capacity Constraints

Total shipments from each plant cannot exceed its monthly production capacity.

### Demand Fulfillment Constraints

Every demand zone must receive its complete monthly demand.

### Non-negativity Constraints

All shipment quantities must be greater than or equal to zero.

## 6. Optimization Results

The model was solved using PuLP with the CBC optimization solver.

Solver status: Optimal

### Key Performance Indicators

| KPI | Result |
|---|---:|
| Total Monthly Demand | 10,000 tonnes |
| Total Quantity Shipped | 10,000 tonnes |
| Total Monthly Transportation Cost | INR 19,195,800 |
| Transportation Cost per Tonne | INR 1,919.58 |
| Demand Fulfillment | 100% |
| Active Shipping Routes | 13 |
| Active Plants | 3 |
| Overall Plant Capacity Utilization | 83.33% |

## 7. Scenario Comparison with Phase 4

| Metric | Phase 4 Baseline | Phase 5 Direct Optimization |
|---|---:|---:|
| Monthly Transportation Cost | INR 16,937,250 | INR 19,195,800 |
| Transportation Cost per Tonne | INR 1,693.73 | INR 1,919.58 |

Important interpretation:

These two scenarios represent different network structures and transportation assumptions.

Phase 4 represents nearest-depot secondary transportation using an illustrative rate of INR 5 per tonne-kilometre.

Phase 5 represents direct plant-to-zone transportation using an illustrative rate of INR 4 per tonne-kilometre.

Therefore, the cost difference must not be interpreted as savings or a like-for-like performance improvement.

## 8. Visualizations

The notebook includes:

1. Optimized shipments by plant.
2. Plant capacity utilization.
3. Plant-to-zone shipment allocation heatmap.
4. Transportation cost by demand zone.

## 9. Output Files

The following files are generated in the outputs directory:

- optimized_direct_flows.csv
- optimized_direct_positive_flows.csv
- optimized_direct_plant_summary.csv
- optimized_direct_zone_costs.csv
- optimized_direct_kpis.csv
- direct_scenario_comparison.csv

## 10. Limitations

- All data is synthetic and illustrative.
- Distances are approximate estimates and are not verified live road distances.
- Transportation rates are assumed constant.
- The model does not include intermediate depots.
- Depot fixed costs and handling costs are excluded.
- Vehicle availability and delivery time constraints are excluded.
- Demand is assumed to be known and fixed.

## 11. Business Interpretation

The direct transportation model demonstrates how mathematical optimization can allocate shipments across plants while respecting production capacity and satisfying demand.

It provides an introductory optimization framework before developing a more comprehensive multi-echelon supply chain network model.

## 12. Next Phase

Phase 6 will develop a multi-echelon supply chain network optimization model incorporating:

- Plant-to-depot transportation
- Depot-to-demand-zone transportation
- Depot opening and closing decisions
- Depot capacity constraints
- Depot fixed operating costs
- Depot handling costs
- Full demand fulfillment
