# VitalRoute

## Emergency Ambulance and Blood Resource
## Management Simulation System

VitalRoute is an academic web-based simulation
for managing emergency ambulance dispatch and
blood resource allocation.

## Features

- Emergency request registration
- Priority-based ambulance dispatch
- Geographical distance calculation
- Ambulance fleet management
- Dispatch status monitoring
- Blood inventory management
- Blood request allocation
- Blood shortage detection
- Inventory replenishment
- Operations dashboard

## Technology Stack

- HTML, CSS and JavaScript
- Python
- Streamlit
- SQLite
- Pandas
- Pytest

## Installation

pip install -r requirements.txt

## Initialise Sample Data

python seed.py
python seed_blood.py

Run seed_blood.py only once on a fresh database.

## Run the Simulator

python -m streamlit run app.py

## Disclaimer

VitalRoute uses fictional data and simplified
allocation algorithms for academic demonstration.

It is not intended for real emergency dispatch,
medical triage or clinical blood transfusion decisions.
