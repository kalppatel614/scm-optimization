
from pathlib import Path
import pandas as pd

# Project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data"

# Load CSV files
files = {
    "plants": "plants.csv",
    "depots": "depots.csv",
    "zones": "zones.csv",
    "plant_depot": "dist_plant_depot.csv",
    "depot_zone": "dist_depot_zone.csv",
    "assumptions": "assumptions.csv"
}

data = {}

print("\n========== COMPANY X DATA VALIDATION ==========\n")

# Check files and load data
for key, filename in files.items():
    file_path = DATA_DIR / filename

    if not file_path.exists():
        raise FileNotFoundError(f"Missing file: {filename}")

    df = pd.read_csv(file_path)

    # Remove accidental spaces from column names and text values
    df.columns = df.columns.str.strip()

    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].str.strip()

    data[key] = df
    print(f"[OK] Loaded {filename}: {len(df)} rows")

# Required columns
required_columns = {
    "plants": ["plant", "state", "capacity_tonnes_per_month"],
    "depots": [
        "depot", "state", "capacity_tonnes_per_month",
        "fixed_cost_inr_per_month", "handling_cost_inr_per_tonne"
    ],
    "zones": ["zone", "state", "demand_tonnes_per_month"],
    "plant_depot": ["plant", "depot", "distance_km"],
    "depot_zone": ["depot", "zone", "distance_km"],
    "assumptions": ["assumption_name", "value", "unit"]
}

for key, columns in required_columns.items():
    missing = set(columns) - set(data[key].columns)

    if missing:
        raise ValueError(f"{key}: Missing columns {missing}")

# Check missing values in required columns
for key, columns in required_columns.items():
    if data[key][columns].isnull().any().any():
        raise ValueError(f"{key}: Missing values found in required columns")

# Check duplicate network names
for key, column in [
    ("plants", "plant"),
    ("depots", "depot"),
    ("zones", "zone")
]:
    if data[key][column].duplicated().any():
        raise ValueError(f"Duplicate {column} found")

# Convert numeric columns and validate positive values
numeric_columns = {
    "plants": ["capacity_tonnes_per_month"],
    "depots": [
        "capacity_tonnes_per_month",
        "fixed_cost_inr_per_month",
        "handling_cost_inr_per_tonne"
    ],
    "zones": ["demand_tonnes_per_month"],
    "plant_depot": ["distance_km"],
    "depot_zone": ["distance_km"],
    "assumptions": ["value"]
}

for key, columns in numeric_columns.items():
    for col in columns:
        data[key][col] = pd.to_numeric(data[key][col], errors="coerce")

        if data[key][col].isnull().any():
            raise ValueError(f"{key}: Invalid numeric values in {col}")

        if (data[key][col] <= 0).any():
            raise ValueError(f"{key}: Non-positive values in {col}")

# Check duplicate routes
if data["plant_depot"].duplicated(["plant", "depot"]).any():
    raise ValueError("Duplicate plant-to-depot routes found")

if data["depot_zone"].duplicated(["depot", "zone"]).any():
    raise ValueError("Duplicate depot-to-zone routes found")

# Check that all route locations exist
plants = set(data["plants"]["plant"])
depots = set(data["depots"]["depot"])
zones = set(data["zones"]["zone"])

if not set(data["plant_depot"]["plant"]).issubset(plants):
    raise ValueError("Unknown plant found in plant-depot distances")

if not set(data["plant_depot"]["depot"]).issubset(depots):
    raise ValueError("Unknown depot found in plant-depot distances")

if not set(data["depot_zone"]["depot"]).issubset(depots):
    raise ValueError("Unknown depot found in depot-zone distances")

if not set(data["depot_zone"]["zone"]).issubset(zones):
    raise ValueError("Unknown zone found in depot-zone distances")

# Check complete route combinations
expected_plant_routes = len(plants) * len(depots)
expected_depot_routes = len(depots) * len(zones)

if len(data["plant_depot"]) != expected_plant_routes:
    raise ValueError(
        f"Expected {expected_plant_routes} plant-depot routes, "
        f"found {len(data['plant_depot'])}"
    )

if len(data["depot_zone"]) != expected_depot_routes:
    raise ValueError(
        f"Expected {expected_depot_routes} depot-zone routes, "
        f"found {len(data['depot_zone'])}"
    )

# Check total capacity and demand
plant_capacity = data["plants"]["capacity_tonnes_per_month"].sum()
depot_capacity = data["depots"]["capacity_tonnes_per_month"].sum()
total_demand = data["zones"]["demand_tonnes_per_month"].sum()

if plant_capacity < total_demand:
    raise ValueError("Plant capacity is less than total demand")

if depot_capacity < total_demand:
    raise ValueError("Depot capacity is less than total demand")

# Display summary
print("\n========== NETWORK SUMMARY ==========")
print(f"Number of plants: {len(plants)}")
print(f"Number of candidate depots: {len(depots)}")
print(f"Number of demand zones: {len(zones)}")
print(f"Plant-depot routes: {len(data['plant_depot'])}")
print(f"Depot-zone routes: {len(data['depot_zone'])}")

print(f"\nTotal plant capacity: {plant_capacity:,.0f} tonnes/month")
print(f"Total depot capacity: {depot_capacity:,.0f} tonnes/month")
print(f"Total demand: {total_demand:,.0f} tonnes/month")

print("\n========== VALIDATION SUCCESSFUL ==========")
print("All six datasets passed the validation checks.")
