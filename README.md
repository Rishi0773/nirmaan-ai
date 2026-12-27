# NIRMAAN AI — Garbage Hotspot Prioritization

**An academic prototype for image-assisted waste reporting, geographic hotspot discovery, and explainable cleanup prioritization in Greater Bengaluru.**

> **Important:** NIRMAAN AI is an independent academic research prototype. It is not an official BBMP or Government of Karnataka system, and it is not connected to live municipal complaint data.

## Overview

NIRMAAN AI is a Python and Streamlit application that demonstrates how waste complaints could be assessed and prioritized using image processing, geographic clustering, and a transparent scoring model.

The prototype is designed to help users:

- Submit waste reports with an image, ward and location.
- Review image detections and estimate visible waste coverage.
- Assign a Low, Medium or High severity level.
- Identify nearby reports that may be duplicates (60 m warning threshold).
- Group geographically close reports into potential hotspots.
- Rank reports using an explainable four-factor priority score.
- Manage cleanup tasks through role-based demo workflows.
- Compare before-and-after cleanup images and request human review.
- View reports on a map and export selected information to PDF or CSV.

The application uses demonstration and test data. Results from the FCFS comparison are simulations, not measured municipal field outcomes.

## Features

| Feature | What it does |
|---|---|
| Incident reporting | Accepts a waste category, ward/location and an image or supported fallback input. |
| Image processing | Uses the available YOLOv8 model and OpenCV processing/fallbacks. |
| Severity assessment | Estimates visible coverage and assigns Low, Medium or High severity using rule-based thresholds. |
| Duplicate warning | Checks for nearby active reports within 60 metres. This is a warning, not an automatic merge. |
| Hotspot clustering | Uses a Haversine-distance, pure-NumPy DBSCAN implementation to group nearby reports. |
| Priority queue | Ranks reports using severity, recurrence, waste type and waiting time. |
| Role-based workflows | Demonstrates Citizen, Cleanup Worker, Sanitation Supervisor, Ward Officer and Administrator views. |
| Cleanup verification | Compares before/after image coverage and uses ORB feature matching as a viewpoint aid. Human review remains required. |
| Civic assistant | Provides rule-based guidance and report lookups using application data. It is not an LLM chatbot. |
| Maps and exports | Displays report locations with Folium/OpenStreetMap and generates PDF/CSV exports. |
| Evaluation | Simulates FCFS versus priority-based dispatch under configurable daily crew capacity. |

## Technology stack

| Area | Technology |
|---|---|
| Language | Python 3.12 (tested project environment: Python 3.12.4) |
| Web application | Streamlit |
| Object detection | Ultralytics YOLOv8n (pretrained COCO weights currently used) |
| Image processing | OpenCV |
| Numerical/data processing | NumPy, Pandas |
| Geographic clustering | Haversine distance + custom pure-NumPy DBSCAN |
| Interactive maps | Folium, streamlit-folium, OpenStreetMap tiles |
| Database | SQLite 3 with WAL mode and foreign-key enforcement |
| PDF reports | ReportLab |
| Tests | pytest |

The exact installed package versions depend on `requirements.txt` and the environment in which the project is installed. Check the installed versions locally with `python -m pip list`.

## How prioritization works

For each active report, the priority score is calculated as:

\[
P = 0.35S + 0.25R + 0.20W + 0.20T
\]

Where:

- **S — Severity:** image-based severity score.
- **R — Recurrence:** hotspot/recurrence score; reports not assigned to a hotspot use the implementation's default value.
- **W — Waste type:** configured hazard weight for the selected waste category.
- **T — Waiting-time urgency:** increases as a report remains pending.

The default waiting-time component is calculated as:

\[
T = \operatorname{clip}(12.5 \times \text{days pending}, 5, 100)
\]

The default weights are 0.35, 0.25, 0.20 and 0.20 respectively. The score is intended to make the dispatch order explainable; it is not a prediction of actual cleanup time.

### Severity rules

The current rule-based severity logic includes the following cases:

- Hazardous waste triggers High severity.
- More than 6 detected objects or at least 40% estimated coverage triggers High severity.
- At most 2 detected objects and less than 15% estimated coverage triggers Low severity.
- Other cases are generally classified as Medium severity.

The image coverage estimate uses HSV saturation and luminance variation with morphological processing. These heuristics can be affected by lighting, surface texture and image quality.

### Hotspot clustering

The implemented clustering uses Haversine geographic distance with:

- `eps = 200 metres`
- `min_samples = 2`
- A pure-NumPy implementation (not scikit-learn DBSCAN)

The current pairwise-distance implementation has O(n²) time/space behaviour and is intended for prototype-sized datasets, not city-scale production workloads.

## Requirements

- Python **3.12** is recommended (the project was audited with Python 3.12.4).
- Git.
- `pip` (included with standard Python installations).
- Internet access for installing packages and loading external map tiles/fonts. Core application data is stored locally.

A GPU is not required to start the application. CPU inference may be slow, especially for larger images.

## Installation and setup

### Windows (PowerShell)

1. Clone the repository and enter the project directory:

```powershell
git clone https://github.com/Rishi0773/nirmaan-ai.git
cd nirmaan-ai
```

2. Create a virtual environment:

```powershell
py -3.12 -m venv .venv
```

If `py` is not available, try:

```powershell
python -m venv .venv
```

3. Activate the environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, allow it only for the current terminal session and activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

4. Upgrade pip and install dependencies:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

5. (Optional) Initialize the demonstration dataset:

```powershell
python -m src.database.seed_data
```

Run the seeder only when you need the demonstration records in a fresh/local database. If your database already contains the sample records, do not rerun it unnecessarily. The application initializes/migrates its SQLite schema when it starts.

6. Start the application:

```powershell
streamlit run app.py
```

7. Open the URL printed in the terminal. The default local address is:

```text
http://localhost:8501
```

### macOS / Linux

1. Clone the repository:

```bash
git clone https://github.com/Rishi0773/nirmaan-ai.git
cd nirmaan-ai
```

2. Create and activate a virtual environment:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

3. Install dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

4. (Optional) Seed demonstration data in a fresh/local database:

```bash
python -m src.database.seed_data
```

5. Run the application:

```bash
streamlit run app.py
```

Then open `http://localhost:8501` in your browser.

## Demo roles

The prototype includes demo personas for these roles:

- Administrator
- Ward Officer
- Sanitation Supervisor
- Cleanup Worker
- Citizen

The local demo database may include usernames such as `admin_blr`, `officer_east`, `officer_west`, `supervisor_01`, `supervisor_02`, `worker_01`, `worker_02` and `citizen_blr`. Select a persona using the application's demo login/persona switcher.

**Security notice:** This is demo-mode persona switching, not production authentication. It does not provide password-based authentication, SSO, OAuth or MFA. Do not expose the prototype publicly with real personal or municipal data.

## Data and model notes

### Local database and demonstration data

- The application uses a local SQLite database at `data/nirmaan.db`.
- The audited database schema contains 14 tables.
- The demonstration seeder creates 15 simulated Bengaluru reports across sample wards.
- Additional test submissions may exist in a developer's local database; they are not part of a clean clone by default.
- Seeded/demo records are marked as simulated in the application data.

The sample ward names and coordinates are for academic demonstration. They do not represent an official BBMP complaint dataset.

### YOLOv8 model limitation

The currently available `yolov8n.pt` is the standard pretrained COCO model, not a custom waste-trained model. The custom weights file `data/models/yolov8_waste_best.pt` was not present in the project audit. Consequently, COCO detections should not be described as validated waste-class detection.

The detector has fallback behaviour using OpenCV contour/saliency heuristics if model loading or inference is unavailable. The fallback is a heuristic demonstration, not a trained classifier. Custom waste-model training and evaluation (for example, mAP, precision and recall on a labeled waste test set) remain future work.

### External datasets

TACO (Trash Annotations in Context) and TrashNet are referenced in project documentation as possible datasets. They are **not bundled or downloaded automatically** by this repository. Obtain them from their official sources and review their licences and usage terms before training or redistributing data.

No real Bengaluru/BBMP complaint dataset is included.

## Run the tests

Activate the virtual environment, then run:

```bash
python -m pytest tests/ -v
```

Use the result printed by your own checkout as the current test status. Test counts can change as the code is updated. The test suite covers selected functions and workflows; it does not establish real-world YOLO accuracy, full browser-based end-to-end coverage or production readiness.

## Project structure

```text
nirmaan-ai/
├── app.py                         # Streamlit entry point and page router
├── components/                    # Reusable UI components
├── services/                      # Search, assistant and report services
├── src/
│   ├── auth/
│   │   └── rbac.py                # Role permissions and demo session roles
│   ├── database/
│   │   ├── connection.py          # SQLite connection, WAL and migrations
│   │   ├── repository.py          # Database operations / repository layer
│   │   ├── schema.sql             # Database schema
│   │   └── seed_data.py           # Demonstration data seeder
│   ├── ml/
│   │   ├── detector.py            # YOLOv8 and OpenCV fallback
│   │   ├── severity.py            # Coverage estimation and severity rules
│   │   ├── clustering.py          # Haversine pure-NumPy DBSCAN
│   │   ├── recurrence.py           # Recurrence interval scoring
│   │   └── verification.py        # Before/after coverage and ORB matching
│   ├── engine/
│   │   ├── priority.py             # Four-factor priority score
│   │   └── evaluation.py           # FCFS vs priority simulation
│   ├── utils/
│   │   └── reporting.py           # PDF and CSV reporting
│   └── ui/
│       └── views/                 # Streamlit page views
├── assets/                        # Static images and styles
├── data/                          # Local database, uploads and exports
├── docs/                          # Project documentation
├── tests/                         # Automated tests
├── requirements.txt               # Python dependencies
└── README.md
```

## Troubleshooting

### `python` or `py` is not recognized

Install Python 3.12 and enable the Python launcher/PATH option during installation. Close and reopen PowerShell, then check:

```powershell
python --version
py --version
```

### PowerShell will not activate `.venv`

Run this in the current PowerShell window:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Alternatively, run the environment's Python directly without activation:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

### `ModuleNotFoundError` when starting the app

Make sure the virtual environment is active and dependencies were installed in that same environment:

```powershell
python -m pip install -r requirements.txt
```

### Port 8501 is already in use

Run Streamlit on another port:

```powershell
streamlit run app.py --server.port 8502
```

### Maps or external fonts do not load

The map uses external OpenStreetMap tiles and the UI may load Google Fonts. Check your internet connection. The core local application can still use its local database and files.

### Model inference is slow

The base YOLOv8n model may run on CPU and take several seconds per image. This prototype does not promise real-time inference on every machine. OpenCV fallback behaviour may be used when model inference cannot run.

## Current limitations

- The available YOLOv8n weights are pretrained COCO weights, not fine-tuned waste-detection weights.
- No validated waste-detection mAP/precision/recall benchmark is included.
- Demonstration records are synthetic; no real municipal complaint dataset is bundled.
- Demo persona switching is not production-grade authentication.
- The civic assistant is rule-based, not an LLM-powered chatbot.
- The database is local SQLite; PostgreSQL/PostGIS and a separate REST API are not implemented.
- DBSCAN uses an in-memory O(n²) distance matrix and is intended for prototype-scale data.
- Cleanup verification is an AI-assisted indicator and requires human review.
- The audit log is an application database log, not a cryptographically immutable or signed audit trail.
- Automated fleet route optimization is not implemented; map directions are provided through external map links where available.

## Future work

Possible future improvements include training and evaluating custom waste-detection weights on appropriately licensed datasets and local imagery, adding secure authentication, migrating geospatial storage to PostgreSQL/PostGIS, developing a separate API, improving privacy safeguards, adding scalable clustering and evaluating the workflow with real municipal data under an approved pilot.

## Academic and deployment disclaimer

NIRMAAN AI is an independent academic prototype developed to demonstrate waste-report triage and cleanup-prioritization workflows. It is not an official BBMP portal, is not endorsed by the Government of Karnataka, and must not be used as a substitute for official civic reporting channels.

## License

The earlier README referred to an MIT License, but a `LICENSE` file was not present in the project audit. Add the appropriate `LICENSE` file before claiming a specific open-source licence or inviting reuse under those terms.

## Contributing

Contributions, bug reports and suggestions are welcome. Before opening a pull request:

1. Create a branch for your change.
2. Keep generated databases, uploaded private images, secrets and virtual environments out of Git.
3. Run the tests with `python -m pytest tests/ -v`.
4. Describe the change and the test result in your pull request.
