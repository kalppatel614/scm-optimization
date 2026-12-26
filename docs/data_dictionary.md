
# Company X — Data Dictionary

## 1. Project Data Policy

Company X is a fictional organization.

All business capacities, customer demand values, freight rates,
fixed costs and handling costs are synthetic assumptions.

Road distances are approximate planning estimates and are not
verified live routing observations.

All monetary values are in Indian Rupees (INR).

The planning period is one month.

---

## 2. plants.csv

Purpose: Stores manufacturing plant information.

| Column | Description | Unit |
|---|---|---|
| plant | Plant name | Text |
| state | State where plant is located | Text |
| capacity_tonnes_per_month | Maximum monthly production capacity | Tonnes/month |
| data_type | Classification of data | Text |

Expected records: 3

Total capacity: 12,000 tonnes/month

---

## 3. depots.csv

Purpose: Stores candidate distribution depot information.

| Column | Description | Unit |
|---|---|---|
| depot | Depot name | Text |
| state | State where depot is located | Text |
| capacity_tonnes_per_month | Maximum monthly handling capacity | Tonnes/month |
| fixed_cost_inr_per_month | Monthly fixed operating cost | INR/month |
| handling_cost_inr_per_tonne | Variable handling cost | INR/tonne |
| data_type | Classification of data | Text |

Expected records: 5

Total capacity: 14,500 tonnes/month

---

## 4. zones.csv

Purpose: Stores monthly customer demand by demand zone.

| Column | Description | Unit |
|---|---|---|
| zone | Demand zone name | Text |
| state | State where demand zone is located | Text |
| demand_tonnes_per_month | Monthly customer demand | Tonnes/month |
| data_type | Classification of data | Text |

Expected records: 12

Total demand: 10,000 tonnes/month

---

## 5. dist_plant_depot.csv

Purpose: Stores road-distance estimates between plants and depots.

| Column | Description | Unit |
|---|---|---|
| plant | Origin plant | Text |
| depot | Destination depot | Text |
| distance_km | Estimated road distance | Kilometres |
| source | Distance data classification/source | Text |
| collection_date | Date recorded | Date |

Expected records: 15

---

## 6. dist_depot_zone.csv

Purpose: Stores road-distance estimates between depots and demand zones.

| Column | Description | Unit |
|---|---|---|
| depot | Origin depot | Text |
| zone | Destination demand zone | Text |
| distance_km | Estimated road distance | Kilometres |
| source | Distance data classification/source | Text |
| collection_date | Date recorded | Date |

Expected records: 60

---

## 7. assumptions.csv

Purpose: Stores key model assumptions.

| Column | Description | Unit |
|---|---|---|
| assumption_name | Name of assumption | Text |
| value | Numeric assumption value | Numeric |
| unit | Measurement unit | Text |
| description | Explanation of assumption | Text |
| data_type | Classification of data | Text |

Key assumptions:

- Primary freight rate: ₹3.50/tonne-km
- Secondary freight rate: ₹5.00/tonne-km
- Planning period: 1 month
- Reporting currency: INR

---

## 8. Network Summary

| Metric | Value |
|---|---:|
| Plants | 3 |
| Candidate depots | 5 |
| Demand zones | 12 |
| Plant-to-depot routes | 15 |
| Depot-to-zone routes | 60 |
| Total plant capacity | 12,000 tonnes/month |
| Total depot capacity | 14,500 tonnes/month |
| Total demand | 10,000 tonnes/month |

---

## 9. Data Limitations

1. Company X is fictional.
2. All business cost, capacity and demand figures are illustrative.
3. Road distances are approximate planning estimates.
4. No live traffic or seasonal road conditions are considered.
5. Freight rates are assumed constant across routes.
6. The model initially assumes one product and one monthly planning period.
7. Supplier-to-plant transportation is outside the initial optimization model.
