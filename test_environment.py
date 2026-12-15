
import pandas as pd
import numpy as np
import matplotlib
import seaborn
import pulp
import scipy
import openpyxl
import streamlit

print("Python environment is working!")
print("Pandas version:", pd.__version__)
print("NumPy version:", np.__version__)
print("PuLP version:", pulp.__version__)
print("SciPy version:", scipy.__version__)

# Check whether CBC solver is available
solver = pulp.PULP_CBC_CMD(msg=False)

print("CBC solver available:", solver.available())

print("\nAll library imports completed successfully!")
