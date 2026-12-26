
# Exploratory Data Analysis (EDA) Findings
## Supply Chain Network Optimization – Company X

**Project:** Generic Supply Chain Network Optimization  
**Company:** Fictional Company X  
**Analysis Phase:** Phase 3 – Exploratory Data Analysis  
**Planning Horizon:** Monthly  
**Currency:** Indian Rupees (INR)

---

## 1. Executive Summary

Exploratory Data Analysis was performed on the synthetic supply chain datasets
developed for fictional Company X.

The analysis covers manufacturing capacity, depot capacity, customer demand,
transportation distances, and preliminary nearest-depot assignments.

The objective was to understand the structure, quality, and operational
characteristics of the proposed supply chain network before developing
mathematical optimization models.

All business quantities and costs are synthetic illustrative assumptions.
Transportation distances are approximate estimates, not verified live
road-routing measurements.

## 2. Supply Chain Network Overview

The network contains:

- 3 manufacturing plants
- 5 candidate distribution depots
- 12 customer demand zones
- 15 plant-to-depot transportation connections
- 60 depot-to-zone transportation connections

### Manufacturing Plants

| Plant | Monthly Capacity (Tonnes) |
|---|---:|
| Ahmedabad | 4,500 |
| Pune | 4,000 |
| Hyderabad | 3,500 |
| **Total** | **12,000** |

### Distribution Depots

| Depot | Monthly Capacity (Tonnes) |
|---|---:|
| Mumbai | 3,000 |
| Indore | 2,500 |
| Nagpur | 2,500 |
| Bengaluru | 3,000 |
| Delhi | 3,500 |
| **Total** | **14,500** |

### Customer Demand

Total monthly customer demand across the 12 zones is:

**10,000 tonnes/month**

## 3. Data Quality Assessment

The six datasets were checked for:

- Missing values
- Duplicate records
- Duplicate transportation routes
- Dataset dimensions
- Column names and data types

The validation and exploratory checks completed successfully.

The datasets contain the expected number of records:

| Dataset | Records |
|---|---:|
| Plants | 3 |
| Depots | 5 |
| Demand zones | 12 |
| Plant-to-depot distances | 15 |
| Depot-to-zone distances | 60 |
| Assumptions | 4 |

## 4. Capacity and Demand Analysis

The overall capacity comparison is:

| Metric | Quantity |
|---|---:|
| Total plant capacity | 12,000 tonnes/month |
| Total depot capacity | 14,500 tonnes/month |
| Total customer demand | 10,000 tonnes/month |
| Plant capacity surplus | 2,000 tonnes/month |
| Depot capacity surplus | 4,500 tonnes/month |

### Capacity Utilization

Plant capacity utilization:

**83.33%**

Depot capacity utilization:

**68.97%**

### Key Observation

The network has sufficient aggregate manufacturing and depot capacity
to satisfy total customer demand.

However, aggregate capacity does not guarantee operational feasibility.
Individual depot capacity limits and transportation connections must also
be considered.

## 5. Transportation Distance Analysis

Two transportation stages were analysed:

### Primary Transportation
Manufacturing plant to distribution depot.

- 15 transportation connections were analysed.
- A distance matrix and heatmap were generated.
- A histogram was generated to understand distance distribution.

### Secondary Transportation
Distribution depot to customer demand zone.

- 60 transportation connections were analysed.
- A distance matrix and heatmap were generated.
- A histogram was generated to understand distance distribution.

The distance values are illustrative estimates and should be replaced
with validated routing data before any real-world implementation.

## 6. Nearest-Depot Baseline Analysis

Each of the 12 customer demand zones was assigned to its geographically
nearest candidate depot using the available distance dataset.

The analysis included:

- Nearest depot identification
- Nearest depot distance
- Monthly customer demand
- Demand-weighted average nearest-depot distance
- Demand assigned to each depot
- Depot capacity utilization
- Potential depot capacity violations

### Business Interpretation

The nearest-depot approach is a preliminary distance-based baseline.

It does not automatically account for:

- Depot capacity constraints
- Plant production capacity
- Depot fixed operating costs
- Handling costs
- Total network transportation costs

Therefore, nearest-depot allocation is not necessarily the lowest-cost
or operationally feasible network configuration.

## 7. Transportation Cost Assumptions

The initial transportation assumptions are:

| Cost Parameter | Assumption |
|---|---:|
| Primary freight rate | ₹3.50 per tonne-km |
| Secondary freight rate | ₹5.00 per tonne-km |

These rates are synthetic illustrative assumptions.

Transportation costs will be calculated using shipment quantities and
corresponding route distances in subsequent optimization phases.

## 8. Key Business Insights

1. The network has sufficient aggregate production capacity to meet demand.
2. Total depot capacity is also greater than total customer demand.
3. Individual depot capacity constraints may create allocation challenges.
4. Geographical proximity is useful but does not guarantee minimum total cost.
5. Primary and secondary transportation costs must be considered together.
6. Fixed depot and handling costs may influence which depots should operate.
7. A mathematical optimization model is required to identify a cost-effective
   and capacity-feasible network configuration.

## 9. Data Limitations

The current analysis has the following limitations:

- Business capacities, demand and cost assumptions are synthetic.
- Transportation distances are approximate estimates.
- Live traffic and road conditions are not included.
- Freight rates are assumed constant.
- Demand is assumed to remain fixed during the planning period.
- Supplier-to-plant transportation is outside the initial model scope.

These limitations should be considered when interpreting the results.

## 10. Conclusion

Phase 3 established an initial analytical understanding of the fictional
Company X supply chain network.

The datasets passed the initial quality checks, and exploratory analysis
identified important capacity, demand and transportation characteristics.

The analysis provides the foundation for developing a baseline
transportation model and subsequently a multi-echelon network optimization
model.

**Next Phase:** Phase 4 – Baseline Transportation Analysis.
