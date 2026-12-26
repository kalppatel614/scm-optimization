# Multi-Echelon Supply Chain Network Optimization

## 1. Project Overview

This phase develops a multi-echelon supply chain network optimization model for a fictional organization, Company X.

The objective is to identify a cost-efficient distribution network by optimizing:

- Plant-to-depot shipment quantities.
- Depot-to-demand-zone shipment quantities.
- Depot opening and closing decisions.

The model uses synthetic business data and illustrative transportation distance estimates. It is designed as a reusable supply chain optimization case study.

## 2. Network Structure

The modeled network consists of:

| Network Component | Count |
|---|---:|
| Manufacturing plants | 3 |
| Candidate distribution depots | 5 |
| Demand zones | 12 |
| Plant-to-depot routes | 15 |
| Depot-to-zone routes | 60 |

Total monthly demand is 10,000 tonnes.

Total plant capacity is 12,000 tonnes per month, while total candidate depot capacity is 14,500 tonnes per month.

## 3. Optimization Objective

The model minimizes total monthly supply chain network cost.

The objective includes four cost components:

1. Primary transportation cost: Plant to depot.
2. Secondary transportation cost: Depot to demand zone.
3. Depot fixed operating cost.
4. Depot handling cost.

Mathematically:

**Minimize:**

Total Network Cost = Primary Transportation + Secondary Transportation + Depot Fixed Cost + Depot Handling Cost.

## 4. Decision Variables

The model uses three types of decision variables:

- X(p,d): Quantity transported from plant p to depot d.
- Q(d,j): Quantity transported from depot d to demand zone j.
- Y(d): Binary depot opening decision, where 1 represents open and 0 represents closed.

The model contains 80 decision variables.

## 5. Model Constraints

The following constraints are implemented:

- Plant capacity: Outbound shipments cannot exceed plant capacity.
- Depot flow balance: Inbound quantity must equal outbound quantity.
- Depot capacity: Shipments cannot exceed depot capacity when a depot is open.
- Depot opening: Closed depots cannot receive shipments.
- Demand fulfillment: Every demand zone must receive its complete monthly demand.
- Non-negativity: Shipment quantities cannot be negative.
- Binary decisions: Depot opening variables must be either 0 or 1.

The model contains 25 constraints.

## 6. Solver and Implementation

The optimization model was developed in Python using:

- Pandas for data processing.
- NumPy for numerical operations.
- PuLP for mathematical optimization.
- CBC for solving the linear mixed-integer optimization model.
- Matplotlib and Seaborn for visualization.

The solver returned an Optimal solution.

## 7. Optimized Cost Results

The validated monthly network cost is:

| Cost Component | Monthly Cost |
|---|---:|
| Primary transportation | ₹14,739,025 |
| Secondary transportation | ₹18,403,750 |
| Depot fixed operating cost | ₹1,970,000 |
| Depot handling | ₹1,109,000 |
| **Total Network Cost** | **₹36,221,775** |

The total network cost was independently reconciled against the PuLP objective value.

Both values matched successfully.

## 8. Operational Performance Measures

The model evaluates:

- Total monthly demand fulfilled.
- Network cost per tonne.
- Primary and secondary transportation costs.
- Plant capacity utilization.
- Depot capacity utilization.
- Active depot count.
- Depot opening and closing decisions.
- Demand allocation by depot.
- Demand-weighted transportation distances.

The corresponding KPI results are saved in the outputs folder.

## 9. Business Interpretation

The optimization model provides a structured way to evaluate distribution network design.

Potential operational insights include:

- Identifying economically viable depot locations.
- Understanding the relationship between transportation and facility costs.
- Improving capacity allocation across the network.
- Identifying unused depot capacity.
- Evaluating the cost implications of opening or closing distribution facilities.
- Supporting data-driven network planning decisions.

Depot decisions should be interpreted alongside service levels, operational feasibility, and business continuity considerations.

## 10. Assumptions and Limitations

- All business data is synthetic and illustrative.
- Transportation distances are approximate road-distance reference estimates, not verified live routing data.
- Freight rates, handling costs, capacities, and fixed costs are assumed.
- The model uses a single monthly planning period.
- Demand is treated as deterministic.
- Transportation costs are assumed to be linear with shipment quantity and distance.
- Inventory holding costs, taxes, vehicle constraints, delivery time windows, and disruption risks are not included.
- The model represents a simplified network planning problem rather than a complete operational transportation system.

## 11. Output Files

Key outputs are stored in the `outputs/` directory.

These include:

- Optimized plant-to-depot shipment allocations.
- Optimized depot-to-zone shipment allocations.
- Positive shipment routes.
- Depot opening decisions.
- Plant and depot utilization summaries.
- Demand fulfillment results.
- Network cost breakdown.
- Consolidated optimization KPIs.
- Cost reconciliation results.

## 12. Conclusion

The multi-echelon optimization model demonstrates how mathematical optimization can support strategic supply chain network design.

By jointly optimizing transportation flows and depot opening decisions, the model identifies a cost-efficient network under the specified synthetic assumptions and operational constraints.

The framework can be extended to different industries and business scenarios by replacing the illustrative datasets with appropriate business inputs.