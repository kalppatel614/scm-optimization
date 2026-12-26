# Supply Chain Network Optimization

## Project Overview
An end-to-end supply chain network optimization project using Python, data analysis, linear programming, and Streamlit.

The project evaluates a synthetic distribution network to minimize total logistics costs while meeting demand and respecting capacity constraints.

## Network Structure
- 3 Manufacturing Plants
- 5 Candidate Distribution Depots
- 12 Demand Zones

## Project Objectives
- Analyze supply chain network data.
- Develop a baseline distribution model.
- Optimize direct transportation.
- Build a multi-echelon network optimization model.
- Evaluate business scenarios.
- Develop actionable business recommendations.
- Present results through an interactive dashboard.

## Tools and Technologies
- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- PuLP
- Streamlit
- Jupyter Notebook
- VS Code

## Key Results
- Monthly demand: 10,000 tonnes
- Optimized monthly network cost: ₹36,221,775
- Demand fulfillment: 100%
- Freight reduction scenario: approximately ₹3.31 million in monthly savings.

## Project Structure
- `data/` – Input datasets
- `notebooks/` – Analysis and optimization
- `src/` – Python source code
- `outputs/` – Generated results
- `docs/` – Reports and documentation
- `app.py` – Interactive dashboard

## How to Run
Install dependencies:

```bash
pip install -r requirements.txt
```

Launch the dashboard:

```bash
streamlit run app.py
```

## Important Note
All company references, operational data, costs, and distance values are synthetic and illustrative. They do not represent actual company operations.

## Conclusion
This project demonstrates practical applications of supply chain analytics, network optimization, scenario planning, and business decision-making.