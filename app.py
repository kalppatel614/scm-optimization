import streamlit as st

st.set_page_config(
    page_title="Supply Chain Network Optimization",
    layout="wide"
)

st.title("Supply Chain Network Optimization Dashboard")
st.caption("Company X | Synthetic and illustrative data")

st.subheader("Network Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Plants", "3")
col2.metric("Candidate Depots", "5")
col3.metric("Demand Zones", "12")

st.divider()

st.subheader("Optimized Network KPIs")

col1, col2 = st.columns(2)

col1.metric("Monthly Demand", "10,000 tonnes")
col2.metric("Total Network Cost", "₹36,221,775")

col3, col4 = st.columns(2)

col3.metric("Cost per Tonne", "₹3,622.18")
col4.metric("Demand Fulfillment", "100%")

st.info("All figures are based on synthetic project assumptions.")

import pandas as pd

st.divider()
st.subheader("Network Cost Breakdown")

cost_data = pd.DataFrame({
    "Cost Component": [
        "Primary Transportation",
        "Secondary Transportation",
        "Depot Fixed Cost",
        "Depot Handling"
    ],
    "Cost (INR)": [
        14739025,
        18403750,
        1970000,
        1109000
    ]
})

st.bar_chart(
    cost_data.set_index("Cost Component")
)

st.divider()
st.subheader("Depot Capacity Utilization")

depot_data = pd.DataFrame({
    "Depot": ["Mumbai", "Indore", "Nagpur", "Bengaluru", "Delhi"],
    "Capacity (tonnes)": [3000, 2500, 2500, 3000, 3500],
    "Allocated (tonnes)": [3000, 2500, 2200, 1950, 350]
})

depot_data["Utilization (%)"] = (
    depot_data["Allocated (tonnes)"] /
    depot_data["Capacity (tonnes)"] * 100
)

st.bar_chart(
    depot_data.set_index("Depot")["Utilization (%)"]
)

st.dataframe(depot_data, use_container_width=True)

st.divider()
st.subheader("Scenario Cost Comparison")

scenario_data = pd.DataFrame({
    "Scenario": [
        "Base Case",
        "Freight Increase 15%",
        "Freight Reduction 10%",
        "Fixed Cost Increase 20%"
    ],
    "Monthly Cost (INR)": [
        36221775,
        41193191.25,
        32907497.50,
        36615775
    ]
})

st.bar_chart(
    scenario_data.set_index("Scenario")
)

st.dataframe(scenario_data, use_container_width=True)

st.divider()
st.subheader("Business Recommendations")

st.markdown("""
1. Monitor plant and depot capacity utilization.
2. Negotiate freight contracts to reduce transportation costs.
3. Review depot allocation to improve network efficiency.
4. Prepare contingency plans for depot disruptions.
5. Reassess network capacity when demand increases.
""")

st.success("Dashboard successfully displays optimization insights.")