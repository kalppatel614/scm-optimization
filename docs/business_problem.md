
# Supply Chain Network Optimization

## 1. Company Profile

### Company X

Company X is a fictional manufacturing organization
that produces and distributes bulky, packaged products
across multiple cities in India.

The company procures raw materials from 3 suppliers
and operates 3 manufacturing plants located in
different industrial regions.

It has 5 potential distribution depots that can be
used to distribute finished goods to 12 customer
demand zones.

Currently, the company follows a simple nearest-depot
allocation strategy without considering the overall
network optimization.

Management wants to develop a data-driven supply
chain optimization framework to minimize logistics
costs, improve distribution efficiency, and maintain
customer demand fulfilment.

All project data will be synthetic and based on
documented illustrative assumptions.

---

## 2. Business Problem Statement

Company X is experiencing increasing logistics and
distribution costs due to a distribution network that
relies on basic allocation rules rather than systematic
optimization.

The company operates 3 manufacturing plants,
5 potential distribution depots and serves
12 customer demand zones.

Management wants to develop a data-driven supply chain
network optimization framework that minimizes total
logistics costs while satisfying customer demand and
respecting manufacturing and depot capacity constraints.

The framework will determine optimal transportation
quantities between plants, depots and customer zones,
identify the most cost-effective depot configuration,
and evaluate network performance under different
business scenarios such as fuel price increases,
demand growth and manufacturing disruptions.

The ultimate goal is to improve distribution efficiency,
reduce avoidable logistics expenditure and support
better strategic supply chain decisions.

### 2.1 Management Objectives

1. Minimize overall transportation and distribution costs.
2. Identify the optimal distribution depot configuration.
3. Ensure 100% customer demand fulfilment.
4. Improve manufacturing plant and depot utilization.
5. Evaluate supply chain resilience under different
   business scenarios.

---

## 3. Optimization Model Definition

### 3.1 Decision Variables

The optimization model will determine the following:

1. Quantity transported from each manufacturing plant
   to each distribution depot.

2. Quantity transported from each distribution depot
   to each customer demand zone.

3. Whether each candidate distribution depot should
   remain operational or be closed.

### 3.2 Objective Function

The primary objective is to minimize total monthly
logistics costs.

Total Logistics Cost consists of:

- Primary transportation cost (Plant to Depot).
- Secondary transportation cost (Depot to Customer Zone).
- Fixed operating cost of open depots.
- Handling and holding cost at depots.

Mathematical formulation:

Minimize:

Z = Primary Transportation Cost
  + Secondary Transportation Cost
  + Depot Fixed Operating Cost
  + Depot Handling/Holding Cost

Detailed mathematical formulation:

Min Z =
SUM(C_pd * X_pd)
+ SUM(C_dj * Q_dj)
+ SUM(F_d * Y_d)
+ SUM(H_d * Q_dj)

Where:

X_pd = Tonnes transported from plant p to depot d.

Q_dj = Tonnes transported from depot d to zone j.

Y_d = Binary depot opening decision.

C_pd = Primary transportation cost per tonne.

C_dj = Secondary transportation cost per tonne.

F_d = Monthly fixed operating cost of depot d.

H_d = Handling/holding cost per tonne at depot d.

### 3.3 Model Constraints

The optimization model will operate under these
business constraints:

1. Plant Capacity Constraint

Total dispatch from a plant must not exceed its
available production capacity.

2. Depot Flow Balance Constraint

Total goods received by a depot must equal total
goods dispatched from that depot.

3. Depot Capacity Constraint

Total goods handled by a depot must not exceed
its available capacity.

4. Customer Demand Fulfilment Constraint

Every customer demand zone must receive its
required quantity.

5. Depot Opening Constraint

A depot can either be open or closed.

If a depot is closed, it cannot receive or
dispatch any products.

6. Non-Negativity Constraint

Transportation quantities cannot be negative.

7. Optional Service Distance Constraint

Transportation between a depot and a customer
zone can be restricted if the delivery distance
exceeds the defined service limit.

### 3.4 Mathematical Model Variables

X_pd >= 0

Q_dj >= 0

Y_d belongs to {0,1}

The model will use Linear Programming and
Mixed Integer Linear Programming techniques.

---

## 4. Key Performance Indicators (KPIs)

The following KPIs will be used to measure
supply chain network performance.

### 4.1 Total Logistics Cost

Measures total monthly expenditure on transportation,
depot operations and handling.

Unit: INR per month.

Objective: Minimize.

### 4.2 Logistics Cost per Tonne

Formula:

Total Logistics Cost / Total Demand

Unit: INR per tonne.

Objective: Minimize.

### 4.3 Plant Utilization Percentage

Formula:

(Total Plant Dispatch / Plant Capacity) * 100

Unit: Percentage.

Purpose: Monitor manufacturing capacity utilization.

### 4.4 Depot Utilization Percentage

Formula:

(Total Depot Throughput / Depot Capacity) * 100

Unit: Percentage.

Purpose: Monitor distribution infrastructure utilization.

### 4.5 Demand Fulfilment Percentage

Formula:

(Total Delivered Quantity / Total Demand) * 100

Unit: Percentage.

Target: 100%.

### 4.6 Average Delivery Distance

Formula:

SUM(Delivery Distance * Delivered Quantity)
/
Total Delivered Quantity

Unit: Kilometres.

Purpose: Measure the weighted average delivery distance.

### 4.7 Cost Savings Percentage

Formula:

((Baseline Cost - Optimized Cost)
 / Baseline Cost) * 100

Unit: Percentage.

Objective: Maximize cost savings.

### 4.8 Number of Active Depots

Formula:

SUM(Depot Opening Decisions)

Unit: Number of depots.

Purpose: Identify the recommended depot network.

---

## 5. Network Configuration

The fictional supply chain network consists of:

| Network Component | Quantity |
|-------------------|----------|
| Raw Material Suppliers | 3 |
| Manufacturing Plants | 3 |
| Candidate Distribution Depots | 5 |
| Customer Demand Zones | 12 |

Supply chain flow:

Suppliers -> Manufacturing Plants
Manufacturing Plants -> Distribution Depots
Distribution Depots -> Customer Demand Zones

The initial optimization model will focus on the
Plant-to-Depot-to-Customer distribution network.

Supplier-to-Plant transportation will be considered
as an optional extension.

A separate direct Plant-to-Customer transportation
model will also be developed as an initial
optimization learning exercise.

---

## 6. Project Scope

The project will cover:

1. Supply chain network design.
2. Synthetic data creation and validation.
3. Transportation cost calculation.
4. Baseline logistics cost estimation.
5. Basic transportation optimization.
6. Multi-echelon network optimization.
7. Distribution depot selection.
8. Cost versus service-distance analysis.
9. Scenario and sensitivity analysis.
10. Interactive Streamlit dashboard.
11. Business recommendations and reporting.

---

## 7. Scenario Analysis

The optimization framework will evaluate the
following business scenarios:

- Increase in fuel and transportation costs.
- Increase in customer demand.
- Manufacturing plant disruption.
- Distribution depot closure.
- Changes in customer service-distance limits.

The objective is to understand how these changes
affect total logistics cost and network feasibility.

---

## 8. Assumptions and Limitations

1. All company and operational data will be fictional
   and illustrative.

2. The initial model will consider a single product.

3. Customer demand will be deterministic and
   represented as monthly demand.

4. Transportation cost will be modelled using
   distance multiplied by a freight rate.

5. Depot operating and handling costs will be
   represented using fixed and per-tonne costs.

6. Transportation quantities will be continuous
   non-negative variables.

7. Vehicle routing, truck-size restrictions and
   detailed inventory policies will not be included
   in the initial model.

8. Supplier-to-plant inbound transportation will
   initially remain outside the core network model.

9. All optimization decisions will be based on
   the available synthetic data and assumptions.

Future improvements may include multi-product
optimization, inventory planning, stochastic demand
and vehicle routing.

---

## 9. Expected Project Deliverables

1. Data preparation and exploration notebooks.
2. Transportation optimization models.
3. Multi-echelon network optimization model.
4. Depot selection optimization model.
5. Scenario analysis and comparison.
6. Supply chain performance visualizations.
7. Interactive Streamlit dashboard.
8. Business recommendations and final report.
9. GitHub documentation and reusable project code.

---

## 10. Project Goal

Develop a reusable, data-driven supply chain network
optimization framework that helps manufacturing
organizations improve distribution decisions,
reduce logistics costs, optimize depot networks
and evaluate supply chain resilience.

The framework will be designed to support different
industries by replacing input datasets and assumptions
without changing the core optimization architecture.
