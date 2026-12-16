
# Paint Supply Chain Network Optimization

## 1. Business Background

The paint manufacturing industry involves a complex
supply chain consisting of manufacturing plants,
distribution depots, and dealer markets.

Paint products need to be transported from plants
to depots and then distributed to dealer zones.

Transportation, depot operating expenses, and
inventory holding costs contribute significantly
to the overall supply chain cost.

## 2. Problem Statement

A paint manufacturer operates 5 manufacturing
plants and serves 15 dealer-zone markets through
8 distribution depots.

The objective of this project is to develop a
supply chain network optimization model that
minimizes total monthly logistics costs.

The model will determine:

- Optimal shipment quantities from plants to depots.
- Optimal shipment quantities from depots to dealer zones.
- Which depots should remain operational.
- How to allocate demand across the distribution network.

The model must satisfy customer demand while
respecting plant production capacities, depot
capacities, and maximum delivery distance constraints.

## 3. Project Objectives

1. Minimize total monthly logistics costs.
2. Optimize plant-to-depot transportation.
3. Optimize depot-to-dealer transportation.
4. Identify opportunities for depot consolidation.
5. Improve capacity utilization.
6. Evaluate different business scenarios.
7. Provide data-driven managerial recommendations.

## 4. Project Scope

### In Scope

- 5 manufacturing plants.
- 8 distribution depots.
- 15 dealer-zone markets.
- Single product family: Paint.
- Monthly demand in tonnes.
- Road transportation.
- Plant and depot capacity constraints.
- Transportation and inventory holding costs.
- Depot opening and closing decisions.
- Scenario and sensitivity analysis.

### Out of Scope

- Multiple paint SKUs.
- Vehicle routing optimization.
- Rail and sea transportation.
- Stochastic demand modelling.
- Real-time shipment tracking.

## 5. Key Performance Indicators (KPIs)

| KPI | Description |
|---|---|
| Total Logistics Cost | Total monthly network cost |
| Cost per Tonne | Total cost / total demand |
| Plant Utilization | Production capacity utilization |
| Depot Utilization | Depot capacity utilization |
| Demand Fulfilment | Percentage of demand satisfied |
| Average Delivery Distance | Average depot-to-zone distance |
| Maximum Delivery Distance | Longest depot-to-zone delivery |

## 6. Initial Assumptions

1. All demand is expressed in tonnes per month.
2. All transportation takes place by road.
3. Only one paint product family is considered.
4. Demand is deterministic.
5. Transportation costs are linear with distance.
6. All data is illustrative and based on
   publicly available information and assumptions.

## 7. Expected Outcome

Develop a Python-based optimization model using
Linear Programming and Mixed Integer Linear
Programming (MILP) to identify a cost-effective
paint supply chain network.

The final project will include data analysis,
optimization models, scenario analysis, a
Streamlit dashboard, and managerial recommendations.
