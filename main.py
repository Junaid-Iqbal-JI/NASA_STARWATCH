# =====================================================
# NASA STARWATCH
# Big Data and AI-Based Space Threat Intelligence
# =====================================================

import os

PROJECT_NAME = "NASA STARWATCH"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
MODEL_DIR = os.path.join(BASE_DIR, "models")
REPORT_DIR = os.path.join(BASE_DIR, "reports")

print("=" * 55)
print(PROJECT_NAME)
print("Big Data and AI-Based Space Threat Intelligence")
print("=" * 55)

print("\nProject Directories:")
print("Data:", DATA_DIR)
print("Models:", MODEL_DIR)
print("Reports:", REPORT_DIR)

print("\nAvailable Data Modules:")
print("1. Asteroid Module - NASA NeoWs")
print("2. Solar Flare Module - NOAA")
print("3. Exoplanet Module - NASA Exoplanet Archive")

print("\nNASA STARWATCH initialized successfully!")