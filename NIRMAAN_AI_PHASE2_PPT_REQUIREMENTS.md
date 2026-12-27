# NIRMAAN AI — Phase 2 Mini Project PPT Requirements Document (for Claude)

> **Purpose:** Evidence-based, repository-verified specification for Claude to generate the **NIRMAAN AI – Phase 2 Mini Project PowerPoint** by continuing the existing Phase 1/draft presentation and following the **official college Phase 2 PPT template** (attachments 1 & 2).  
> **Audit Date:** 2026-12-26 | **Repo:** `c:\Projects\nirmaan ai` | **Latest Commit:** `f290ed9` (`fix: repair assistant rendering and UI contrast`)  
> **Strict Rule:** Every claim below is verified from actual code, live SQLite database (`data/nirmaan.db`, read-only inspection), and live `pytest` execution. Unverified or missing items are marked explicitly as `[MISSING]` or `[NOT IMPLEMENTED]`.

---

## 0. Instructions for Claude (Read First)

Claude will receive **three attachments**: (1) Official college Phase 2 PPT template, (2) Existing NIRMAAN AI presentation, (3) This document.

1. **Preserve existing PPT design:** Retain the color palette, typography, logo placement, headers/footers, slide masters, and visual motifs from the existing NIRMAAN AI presentation while strictly matching the **section order and formatting rules** of the official college Phase 2 template.
2. **Do not break layout consistency:** Reuse existing title slides/layouts, table styles, and badge styling from the attached NIRMAAN AI deck. Where the app theme is referenced for diagrams/charts, use its verified palette: Navy `#0A1128` / `#0F172A`, Teal `#0D9488` / `#2DD4BF`, Emerald `#059669` / `#10B981`, Amber `#D97706`, Red `#DC2626`, Slate `#475569` / `#F8FAFC`.
3. **Never copy outdated claims from `README.md` or `docs/` without checking Section 10 (Discrepancies & Known Defects).** This document supersedes older docs wherever they contradict the actual code.
4. **Never invent metrics, citations, screenshots, team details, or college metadata.** Insert visible `[PLACEHOLDER: ...]` tags for any `[MISSING]` item listed in Section 11.
5. **Distinguish simulation/demo data from real-world deployment:** Explicitly state that NIRMAAN AI is an **independent academic research prototype** (not an official BBMP/Govt. of Karnataka deployment), uses **15 simulated seeded reports + 5 later test uploads** in `data/nirmaan.db`, and runs **base COCO `yolov8n.pt`** (not custom waste-trained weights).
6. **Exact official slide sequence to follow:**  
   `Introduction` → `Objectives` → `Literature Survey` → `Drawbacks of Existing System` → `Problem Statement` → `Proposed System` → `Requirement Engineering` → `Conceptual/Analysis Modelling` → `System Architecture` → `Modules` → `Sequence Diagram` → `Activity Diagram` → `Algorithms` → `Implementation` → `Testing` → `Results` → `Conclusion` → `References`.
7. **Screenshots:** This repository contains **NO UI screenshots** (`assets/images/` only holds the hero backdrop `bengaluru_hero.jpg`/`.png`, and `data/uploads/` holds synthetic/test incident images). Leave clean labeled screenshot frames on Implementation/Results slides for the user to drop in live Streamlit captures.

---

## 1. Complete Project Overview

| Attribute | Verified Value | Source |
| :--- | :--- | :--- |
| **Project Title** | **NIRMAAN AI — Garbage Hotspot Prioritization** | `app.py:2,11`, `README.md:1` |
| **Domain** | Urban Solid Waste Management (SWM), Civic Tech, Computer Vision, Spatiotemporal Geospatial Analytics, Decision-Support Systems | `README.md:10-22`, `src/config.py:42-92` |
| **Geographic Scope** | Greater Bengaluru (validation bounds: Lat `12.7500–13.2500`, Lon `77.4000–77.8500`; center `12.9716, 77.5946`) | `src/config.py:42-49` |
| **Target Context** | Academic prototype modeled on municipal grievance workflows (BBMP-style wards: Koramangala, Indiranagar, Malleshwaram, Whitefield, Jayanagar, Shivajinagar, HSR Layout, Vijayanagar). Not officially affiliated with BBMP. | `src/config.py:104-107`, `src/database/seed_data.py:101-229` |
| **Application Type** | Single-process multi-page **Python + Streamlit** web application backed by **SQLite 3 (WAL mode)** — no separate REST/FastAPI backend server. | `app.py`, `src/database/connection.py` |
| **License / Author Repo** | README states MIT License (`LICENSE` file is **missing** from repo); git remote ref in README: `https://github.com/Rishi0773/nirmaan-ai.git`. | `README.md:8,165,237` |
| **Core Value Proposition** | Replaces chronological **First-Come-First-Served (FCFS)** garbage complaint dispatch with an **explainable 4-factor mathematical priority queue** combining YOLOv8/OpenCV triage, Haversine DBSCAN hotspot clustering, waste hazard weighting, and aging urgency — closed with before/after CV verification and audit logging. | `src/engine/priority.py`, `src/ml/`, `src/engine/evaluation.py` |

**Problem Statement & Motivation:** Municipal portals process waste complaints sequentially (FCFS), letting large/hazardous/recurring blackspots wait behind older minor litter complaints; chronic repeat sites are tracked as isolated tickets; and field cleanup closure lacks automated visual verification. (`README.md:17-22`, `src/ui/views/landing.py:23-36`)

**Project Objectives (verified against `docs/requirements-audit.md` & actual code):**
1. Detect and grade waste severity (`Low` / `Medium` / `High`) from submitted images using YOLOv8 object detection and OpenCV pixel coverage estimation, with graceful fallback.
2. Persist timestamped, geotagged citizen reports, images, detections, severity, scores, tasks, and verification evidence in a relational SQLite schema.
3. Discover recurring waste hotspots via density-based spatial clustering (DBSCAN with Haversine distance, `eps = 200 m`, `min_samples = 2`).
4. Rank active incidents transparently via `P = 0.35·S + 0.25·R + 0.20·W + 0.20·T` with configurable weights and audit-logged supervisory overrides.
5. Support closed-loop role-based operations (`Administrator`, `Ward Officer`, `Sanitation Supervisor`, `Cleanup Worker`, `Citizen`) including task dispatch, blocked-site reporting, before/after verification, and status history.
6. Quantitatively compare priority-based dispatching against FCFS queuing via discrete-day capacity simulation.

**Existing System vs Proposed System:**
- *Existing (FCFS / Manual Triage):* Chronological ticket ordering; no image-based severity grading; isolated duplicate/repeat complaints; manual closure verification without pre/post comparison; limited transparency across roles.
- *Proposed (NIRMAAN AI):* Vision-assisted triage + ground coverage ratio; 60 m duplicate-report check; 200 m Haversine DBSCAN hotspot clustering; explainable weighted priority formula with aging/starvation protection; 5-role RBAC portal + civic assistant + PDF/CSV exports + ORB/coverage before-after verification + simulation analytics.

---

## 2. Verified Technical Specifications

### 2.1 Technology Stack (Declared vs Installed vs Actually Used)

**Runtime:** Python `3.12.4` (Windows 64-bit, MSC v.1940)

| Layer | Package / Tech | `requirements.txt` | Installed Version | Actually Imported in Code? | Evidence |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Frontend / Web App | `streamlit` | `>=1.35.0` | `1.56.0` | **Yes** | `app.py`, `components/*.py`, `src/ui/views/*.py` |
| GIS / Maps | `folium` | `>=0.16.0` | `0.20.0` | **Yes** | `src/ui/views/map_view.py:10-12` |
| GIS Bridge | `streamlit-folium` | `>=0.20.0` | `0.27.4` | **Yes** | `src/ui/views/map_view.py:12` |
| Computer Vision | `opencv-python` | `>=4.8.0` | `4.13.0.92` | **Yes** (`cv2`) | `detector.py`, `severity.py`, `verification.py`, `seed_data.py` |
| Object Detection | `ultralytics` | `>=8.2.0` | `8.4.53` | **Yes** (lazy import) | `src/ml/detector.py:31` |
| DL Backend | `torch` / `torchvision` | `>=2.0.0` / `>=0.15.0` | `2.12.0` / `0.27.0` | Transitive (via `ultralytics`) | Not directly imported in app source |
| Data / Arrays | `pandas` / `numpy` | `>=2.0.0` / `>=1.24.0` | `3.0.2` / `2.4.4` | **Yes** | `clustering.py`, `priority.py`, `evaluation.py`, `reporting.py`, `dashboard.py`, `audit_logs.py` |
| ML Utilities | `scikit-learn` | `>=1.3.0` | `1.9.1` | **No** (unused!) | `clustering.py` uses **pure NumPy DBSCAN** |
| Plotting | `matplotlib` | `>=3.7.0` | `3.10.9` | **No** (unused!) | Charts use `st.bar_chart` / `st.line_chart` |
| PDF Reports | `reportlab` | `>=4.0.0` | `5.0.1` | **Yes** | `src/utils/reporting.py:11-14` |
| Imaging | `Pillow` | Not listed | `12.2.0` | Transitive | Not directly imported |
| Database | `sqlite3` (stdlib) | Built-in | Python 3.12 stdlib | **Yes** (WAL + FK) | `src/database/connection.py:7` |
| Testing | `pytest` | `>=8.0.0` | `9.1.1` | **Yes** | `tests/*.py`, `pytest.ini` |
| Styling / Fonts | Vanilla CSS + Google Fonts (`Plus Jakarta Sans`, `Space Grotesk`) | N/A | Static | **Yes** | `assets/styles/custom.css`, `src/ui/styles.py` |
| Map Tiles | OpenStreetMap public tiles | N/A | External HTTP | **Yes** | `src/ui/views/map_view.py:122-123` |

### 2.2 Requirement Engineering (Functional & Non-Functional)

**Functional Requirements (FR):**
- **FR1 — Incident Submission:** Citizens/workers upload JPG/PNG photo (or fallback synthetic image if omitted), choose Bengaluru ward preset or custom lat/lon, select waste category from 7 classes, and submit report. (`src/ui/views/report_incident.py`)
- **FR2 — Duplicate Detection:** Warn user of active non-cleared reports within **60 m** (Haversine) before duplicate ticket creation. (`src/database/repository.py:285-307`, `report_incident.py:119-126`)
- **FR3 — CV Detection & Severity Grading:** Run YOLOv8 (or OpenCV adaptive-threshold fallback) to output bounding boxes, classes, confidences, inference ms, annotated image, HSV/value ground coverage %, and `Low`/`Medium`/`High` severity. (`src/ml/detector.py`, `src/ml/severity.py`)
- **FR4 — Spatial Hotspot Clustering:** Cluster reports with valid coordinates (`eps = 200 m`, `min_samples = 2`) into active hotspots with centroid, spread radius (clamped 50–400 m), count, average severity, and recurrence score. (`src/ml/clustering.py`)
- **FR5 — Priority Scoring & Overrides:** Compute normalized 4-factor priority score `[0,100]`, rank all reports, support weight calibration, and allow admin manual score overrides with reason logged to `audit_logs`. (`src/engine/priority.py`, `priority_queue.py`, `settings_view.py`)
- **FR6 — Interactive Map & Search:** Display Folium OSM map with MarkerCluster markers color-coded by priority/status, 200 m cluster circles, 6-dimension filters, out-of-bounds report list, and multi-field search (UID/ward/address/landmark/category/status). (`map_view.py`, `services/search_service.py`)
- **FR7 — Task Operations & RBAC:** Enforce 5-role permissions (`Administrator`, `Ward Officer`, `Sanitation Supervisor`, `Cleanup Worker`, `Citizen`); support team dispatch, worker assignment, task acceptance, blocked-site reporting, escalation, follow-up notes, and ticket reopening. (`src/auth/rbac.py`, `dashboard.py`, `task_management.py`)
- **FR8 — Before/After Verification:** Compute waste coverage reduction % and ORB viewpoint match confidence on pre/post images; assign AI verdict (`Approved` ≥80%, `Uncertain` 50–79.9%, `Rejected` <50%); persist supervisory sign-off. (`src/ml/verification.py`, `verification_view.py`, `dashboard.py`)
- **FR9 — Grounded Civic Assistant:** Rule-based intent & regex dispatcher querying live SQLite for report/task status, ward summaries, formula explanations, KPI totals, and navigation actions. (`services/assistant_service.py`, `components/civic_assistant.py`)
- **FR10 — Evaluation & Exports:** Compare FCFS vs Priority wait times and cumulative severity cleared; generate PDF dossiers (Executive, Ward, Incident) and filtered CSV dumps. (`src/engine/evaluation.py`, `src/utils/reporting.py`, `reports_export.py`)
- **FR11 — Audit & Notifications:** Record status transitions in `report_status_history`, system actions in `audit_logs`, and role-targeted alerts in `notifications`.

**Non-Functional Requirements (NFR):**
- **Reliability / Graceful Degradation:** Automatic fallback from custom YOLO → base `yolov8n.pt` → OpenCV contour heuristic if weights/PyTorch fail; fallback CSS gradient if hero image missing; `15.0 s` SQLite connection timeout.
- **Data Integrity:** `PRAGMA foreign_keys = ON`, `PRAGMA journal_mode = WAL`, `ON DELETE CASCADE`, `CHECK` constraints, unique UIDs, non-destructive schema migration (`apply_migrations`).
- **Explainability & Ethics:** Factor-level score decomposition, explicit `is_simulated` flag and civic disclaimer on UI/PDFs, academic honesty notices on recurrence/CV limitations.
- **Performance (observed, CPU Windows):** Base YOLOv8n inference on live uploads took **`8,009 ms – 68,182 ms`** per image (`data/nirmaan.db` detections — no GPU optimization/batching). Synthetic demo rows have hardcoded `45.2 ms` (NOT measured).
- **Security (Current Limitation):** RBAC permission checks exist in `src/auth/rbac.py`, **but authentication is demo-mode persona switching with no password/SSO/JWT/session hashing**, and `enableCORS = false` / `enableXsrfProtection = false` in `.streamlit/config.toml`. Audit log is append-only SQL, **not cryptographically signed/chained**.

---

## 3. Datasets, Models & External Resources

### 3.1 Model Weights Present in Repository
| Artifact | Exists? | Size / Details | Role |
| :--- | :---: | :--- | :--- |
| `yolov8n.pt` (repo root) | **Yes** | `6,549,796 bytes` (~6.25 MB) | Standard Ultralytics **pretrained COCO 80-class** nano weights (fallback #1). Actually used on live uploads (`NIRMAAN-base_yolo`). |
| `data/models/yolov8_waste_best.pt` | **No** | Directory `data/models/` does not exist | Referenced target path for fine-tuned waste YOLOv8 model (`src/config.py:38`). |
| OpenCV contour detector | **Yes** (code) | Zero external weights | Fallback #2 (`opencv_saliency_demo`) when PyTorch/YOLO unavailable. |

> **Critical Model Finding:** Because `yolov8_waste_best.pt` is absent, live inference runs **COCO `yolov8n.pt`** with `conf=0.25` and returns **raw COCO class names** with **no mapping** to the 7 NIRMAAN waste classes. Evidence in `data/nirmaan.db`: `REP-BLR-F641AE` detected `{"truck": 1}` (`conf=0.55`), `REP-BLR-1A4CA4` detected `{"scissors": 1}` (`conf=0.72`), and `REP-BLR-EC4AFB`, `B49EB9`, `C16041` detected `0` objects (`max_confidence=0.0`). Their severity scores were driven primarily by OpenCV pixel coverage (`6.3%`–`85.0%`) and the user-selected `waste_category`.

### 3.2 Datasets — Verified Local vs Referenced External
| Dataset | Status in Repo | Format / Size | Details & Limitations |
| :--- | :--- | :--- | :--- |
| **Synthetic Seeded Bengaluru Dataset** (`src/database/seed_data.py`) | **Present & Active** | SQLite + generated 640×480 JPGs (`~136–140 KB` each) | **15 reports** (`REP-BLR-001` to `015`) across 8 wards, 3 clusters (Koramangala 4, Indiranagar 3, Malleshwaram 3) + 5 isolated sites. All flagged `is_simulated=1`. Synthetic ellipse/circle graphics on grey asphalt canvas with demo detection/verification values (`max_confidence=0.92`, `inference_time_ms=45.2`, `waste_reduction_pct=95.4`). |
| **Live Test Uploads in `data/uploads/reports/`** | **Present (5 DB rows + 1 orphan)** | JPG (`128 KB–1.26 MB`) | 5 additional DB rows created Oct 12–13, 2026: 3 uploaded photos (`REP-BLR-EC4AFB` & `B49EB9`, identical `1,259,876 B`, `932×1471`; `F641AE`, `1,065,456 B`, `555×947`; all `is_simulated=0`) + 2 synthetic form submits (`C16041`, `1A4CA4`, `is_simulated=1`). **Note:** `REP-BLR-0E564D_upload.jpg` (`1,065,456 B`) & `_annotated.jpg` exist on disk but have **no DB row** (orphan untracked test files). |
| **TACO (Trash Annotations in Context)** | **Referenced only (NOT downloaded/bundled)** | Documented as COCO JSON, 60 classes / 6 super-categories, CC BY 4.0 (`docs/model-setup-and-datasets.md:53-57`) | Proença & Simões (2020). Limitation: close-up coastal/park/roadside litter, under-represents large overflowing Indian municipal blackspots. `[MISSING: image count & exact download URL not stored in repo]`. |
| **TrashNet** | **Referenced only (NOT downloaded/bundled)** | Documented as 2,527 images, 6 classes (`glass, paper, cardboard, plastic, metal, trash`) (`docs/model-setup-and-datasets.md:59-62`) | Thung & Yang, Stanford (2016). Limitation: controlled indoor white-background photos; poor domain transfer to complex outdoor streets. |
| **Real Bengaluru / BBMP Municipal Complaints** | **NOT present** | N/A | Listed in `docs/bbmp-pilot-proposal-guide.md:33-36` as future pilot prerequisite (ward GeoJSON, beat maps, 6–12 mo anonymized Sahaya/1912 dump). |

---

## 4. System Architecture & Component Interactions

**Architecture Pattern:** Layered Monolith (Single-Process Streamlit Portal) — Presentation → Navigation/UI Components → Application Services & RBAC → Domain Engines (ML/CV + Priority/Evaluation) → Data Repository (DAO) → SQLite 3 WAL + Local File Storage.

```mermaid
flowchart TB
    subgraph UI["Presentation Layer (Streamlit 1.56 + Custom CSS)"]
        APP["app.py (Page Router — 15 routes)"]
        NAV["components/ (navbar, hero, civic_assistant, kpi_cards, shared_ui)"]
        VIEWS["src/ui/views/ (14 routed views + 1 unrouted user_management.py)"]
    end

    subgraph SVC["Services & Authorization Layer"]
        RBAC["src/auth/rbac.py (5-role session RBAC)"]
        ASST["services/assistant_service.py (Intent/regex SQL dispatcher)"]
        SRCH["services/search_service.py (Multi-field filter)"]
        REPSVC["services/report_service.py (Validation — currently unused by UI!)"]
    end

    subgraph CORE["ML / CV & Decision Engines"]
        DET["src/ml/detector.py (YOLOv8n COCO -> OpenCV Contour Fallback)"]
        SEV["src/ml/severity.py (HSV/Val Coverage + Low/Med/High Grading)"]
        CLU["src/ml/clustering.py (Pure-NumPy Haversine DBSCAN, eps=200m)"]
        REC["src/ml/recurrence.py (Repeat Interval Index)"]
        VER["src/ml/verification.py (Coverage Reduction % + ORB Matching)"]
        PRI["src/engine/priority.py (0.35S + 0.25R + 0.20W + 0.20T)"]
        EVAL["src/engine/evaluation.py (FCFS vs Priority Day Simulator)"]
        RPT["src/utils/reporting.py (ReportLab PDF + Pandas CSV)"]
    end

    subgraph DATA["Persistence Layer"]
        REPO["src/database/repository.py (DAO, 890 LOC)"]
        CONN["src/database/connection.py (WAL, FK, Migrations)"]
        DB[("data/nirmaan.db (SQLite 3 — 14 Tables)")]
        FS[("data/uploads/ & data/exports/")]
    end

    EXT["External: OpenStreetMap Tiles & Google Maps Link"]

    APP --> NAV & VIEWS
    NAV --> ASST & SRCH & RBAC
    VIEWS --> RBAC & DET & SEV & CLU & REC & VER & PRI & EVAL & RPT & REPO
    ASST & SRCH --> REPO
    REPO --> CONN --> DB
    DET & VER & RPT --> FS
    VIEWS --> EXT
```

### API / Internal Service Surface
**Important:** This repository exposes **NO HTTP/REST API endpoints** (no FastAPI, Flask, or Django routes). All interactions occur via direct Python function calls inside Streamlit callbacks (`app.py`).

| Logical Interface | File | Key Functions / Routes |
| :--- | :--- | :--- |
| **Streamlit Page Routes (`nav_page`)** | `app.py:75-283` | `Home`, `Report Garbage`, `Live Map`, `Track Report`, `Hotspots`, `Analytics` (role-switched across 5 dashboards), `About`, `Login` / `Admin Console`, `Priority Queue`, `Operations`, `Verification`, `Recurrence`, `Evaluation`, `Exports`, `Audit Trail`, `Settings` |
| **Report Validation Service** | `services/report_service.py` | `validate_report_submission(lat, lon, ward, category, has_image)` — tested by unit tests, **not called from `report_incident.py`** |
| **Search Service** | `services/search_service.py` | `search_reports(query, repo)` |
| **Civic Assistant Service** | `services/assistant_service.py` | `process_assistant_query(query, repo)` (11 intent handlers + fallback) |
| **Repository DAO** | `src/database/repository.py` | Users (6 methods), Reports & Lifecycle (11), Images/Detections/Severity (4), Hotspots (4), Priority (2), Tasks (8), Verification (2), Notifications/Audit (5), Metrics/Health (2) |

---

## 5. Database Design (Verified Live Schema — 14 Tables)

**Engine:** SQLite 3 (`data/nirmaan.db`, `172,032 bytes` / `168 KB`), `PRAGMA foreign_keys = ON`, `PRAGMA journal_mode = WAL`.  
**Indexes (6):** `idx_reports_status`, `idx_reports_ward`, `idx_reports_uid`, `idx_tasks_status`, `idx_tasks_worker` (added via `apply_migrations`), `idx_status_history_report`.

```mermaid
erDiagram
    users ||--o{ reports : "citizen_id"
    users ||--o{ cleanup_tasks : "supervisor_id / worker_id"
    users ||--o{ cleanup_verifications : "verified_by"
    users ||--o{ report_status_history : "changed_by_user_id"
    users ||--o{ report_followups : "user_id"
    reports ||--o{ reports : "duplicate_of_id"
    reports ||--o{ report_images : "has"
    reports ||--|| detections : "1:1"
    reports ||--|| severity_assessments : "1:1"
    reports ||--|| priority_scores : "1:1"
    reports ||--o| cleanup_tasks : "1:1"
    reports ||--o{ hotspot_reports : "clustered"
    hotspots ||--o{ hotspot_reports : "groups"
    reports ||--o{ report_status_history : "timeline"
    reports ||--o{ report_followups : "notes"
    cleanup_tasks ||--o| cleanup_verifications : "1:1"
```

| # | Table | Live Rows | Key Columns & Constraints |
| :-: | :--- | :-: | :--- |
| 1 | `users` | 8 | `id` PK, `username` UK, `full_name`, `role` (CHECK 5 roles), `email`, `phone`, `ward_assigned` |
| 2 | `reports` | 20 | `id` PK, `report_uid` UK, `latitude`, `longitude`, `ward_name`, `waste_category`, `status` (CHECK 14 lifecycle states), `citizen_id` FK, `duplicate_of_id` FK, `escalated`, `is_simulated`, `is_flagged` |
| 3 | `report_images` | 28 | `id` PK, `report_id` FK, `image_type` (`incident`/`before_cleanup`/`after_cleanup`), `file_path`, `annotated_path` |
| 4 | `detections` | 20 | `id` PK, `report_id` FK UK, `model_version`, `total_objects`, `detected_classes_json`, `bounding_boxes_json`, `max_confidence`, `inference_time_ms` |
| 5 | `severity_assessments` | 20 | `id` PK, `report_id` FK UK, `severity_level` (`Low`/`Medium`/`High`), `severity_score` (0–100), `coverage_ratio`, `factors_json`, `assessed_by` |
| 6 | `hotspots` | 3 | `id` PK, `hotspot_code` UK, `ward_name`, `centroid_lat`, `centroid_lon`, `radius_meters`, `incident_count`, `recurrence_score`, `avg_severity`, `status` |
| 7 | `hotspot_reports` | 14 | Composite PK (`hotspot_id` FK, `report_id` FK) — many-to-many join |
| 8 | `priority_scores` | 20 | `id` PK, `report_id` FK UK, `score` (0–100), `severity_component`, `recurrence_component`, `waste_type_component`, `waiting_time_component`, `rank`, `manual_override_score`, `override_reason` |
| 9 | `cleanup_tasks` | 9 | `id` PK, `task_code` UK, `report_id` FK UK, `assigned_team`, `supervisor_id` FK, `worker_id` FK, `status` (CHECK 9 states), `priority_level`, `started_at`, `completed_at`, `blocked_reason` |
| 10 | `cleanup_verifications` | 4 | `id` PK, `task_id` FK UK, `before_image_path`, `after_image_path`, `waste_reduction_pct`, `ai_verdict` (`Approved`/`Uncertain`/`Rejected`), `supervisor_decision`, `verified_by` FK |
| 11 | `notifications` | 7 | `id` PK, `target_role`, `title`, `message`, `category` (CHECK 4 types), `is_read`, `link_ref` |
| 12 | `audit_logs` | 8 | `id` PK, `user_id`, `user_name`, `action`, `entity_type`, `entity_id`, `old_value`, `new_value`, `ip_address` (no FK, plain append-only SQL) |
| 13 | `report_status_history` | 4 | `id` PK, `report_id` FK, `old_status`, `new_status`, `changed_by_user_id` FK, `changed_by_name`, `reason` |
| 14 | `report_followups` | 0 | `id` PK, `report_id` FK, `user_id` FK, `user_name`, `notes` |

**Live Hotspots in DB (`data/nirmaan.db`):**
- `HS-BLR-001` (Koramangala): centroid `(12.9352, 77.6245)`, radius `63.2 m`, `8` reports (4 seed + 4 test submits), recurrence `100.0`, avg severity `67.5`
- `HS-BLR-002` (Malleshwaram): centroid `(13.0031, 77.5702)`, radius `57.6 m`, `3` reports, recurrence `85.3`, avg severity `68.7`
- `HS-BLR-003` (Indiranagar): centroid `(12.9718, 77.6413)`, radius `72.5 m`, `3` reports, recurrence `84.9`, avg severity `66.0`
*(Note: 6 remaining reports — Shivajinagar, Jayanagar, HSR Layout, Whitefield, Vijayanagar, and 1 Koramangala outlier `F641AE` — are noise/isolated points outside the 3 active clusters.)*

**Seeded Demo Users (8 rows, passwordless switcher):** `admin_blr` (Administrator), `officer_east` & `officer_west` (Ward Officer), `supervisor_01` & `supervisor_02` (Sanitation Supervisor), `worker_01` & `worker_02` (Cleanup Worker), `citizen_blr` (Citizen).

---

## 6. Module Decomposition

| Module / Path | Responsibility | Status |
| :--- | :--- | :--- |
| `app.py` | Page config, DB auto-init/migration, theme injection, top navbar, 15-page router, persona switcher portal | Implemented |
| `src/config.py` | Paths, Bengaluru bounds, 7 waste classes & hazard weights, default priority weights, severity thresholds, DBSCAN params, roles, disclaimer | Implemented |
| `src/auth/rbac.py` | 5-role permission matrix (`ROLE_PERMISSIONS`), session user getter/setter, `has_permission`, `enforce_permission` | Implemented (demo auth only) |
| `src/database/` (`schema.sql`, `connection.py`, `repository.py`, `seed_data.py`) | 14-table DDL, WAL/FK connection, non-destructive migration, DAO CRUD & lifecycle transitions, synthetic Bengaluru seeder | Implemented |
| `src/ml/detector.py` | Lazy YOLOv8 loader (`custom_yolo` → `base_yolo` → `opencv_saliency_demo`), bounding-box annotation writer | Implemented (base COCO active) |
| `src/ml/severity.py` | HSV saturation + median-blur luminance coverage % (`clip[0,85]`), 3-tier severity rule engine | Implemented |
| `src/ml/clustering.py` | Pure-NumPy pairwise Haversine distance matrix + DBSCAN (`eps=200m, min_samples=2`), hotspot persistence | Implemented |
| `src/ml/recurrence.py` | Empirical inter-report interval analyzer (Low / Moderate / Elevated / High risk) | Implemented |
| `src/ml/verification.py` | Pre/post coverage reduction % + ORB (`nfeatures=500`) + BFMatcher viewpoint check + AI verdict | Implemented |
| `src/engine/priority.py` | 4-factor composite scorer (`0.35S+0.25R+0.20W+0.20T`), batch rank recalculation | Implemented |
| `src/engine/evaluation.py` | Discrete-day crew-capacity simulation comparing FCFS vs Priority wait times & cumulative severity | Implemented |
| `src/utils/reporting.py` | ReportLab PDFs (Executive, Incident, Ward) + Pandas CSV export | Implemented (exec PDF has 1 hardcoded KPI — see §10) |
| `services/` (`assistant_service.py`, `search_service.py`, `report_service.py`) | Rule-based civic assistant (11 intents), substring report search, submission validator | Implemented (`report_service` unused by UI) |
| `components/` (`navbar.py`, `hero.py`, `civic_assistant.py`, `kpi_cards.py`, `shared_ui.py`) | Top nav, Vidhana Soudha hero + search, LaTeX-safe chat widget, 5-card live KPI strip, HTML table/badge helpers | Implemented |
| `src/ui/views/` (15 files) | `report_incident`, `map_view`, `incident_details`, `hotspot_intel`, `dashboard` (5 role consoles, 867 LOC), `landing`, `priority_queue`, `task_management`, `verification_view`, `recurrence_view`, `analytics_eval`, `reports_export`, `audit_logs`, `settings_view`, `user_management` | 14 routed; `user_management.py` **unrouted**; 1 runtime bug in `dashboard.py:844` |

---

## 7. Workflows (Sequence & Activity Diagrams)

### 7.1 Sequence Diagram — End-to-End Incident Reporting to Verified Closure

```mermaid
sequenceDiagram
    actor Citizen
    participant UI as Streamlit UI (report_incident / dashboard)
    participant CV as Detector + Severity (src/ml)
    participant DB as Repository + SQLite (14 tables)
    participant GEO as DBSCAN + Priority Engine
    actor Officer as Ward Officer / Supervisor
    actor Worker as Cleanup Worker
    participant VER as Verification Engine (ORB + Coverage)

    Citizen->>UI: Upload photo, GPS, ward, category
    UI->>DB: find_duplicate_reports(lat, lon, 60m)
    DB-->>UI: Nearby active matches (warning only)
    UI->>CV: detect_waste(img) + compute_waste_coverage(img) + evaluate_severity()
    CV-->>UI: Boxes, classes, conf, annotated JPG, coverage %, Low/Med/High
    UI->>DB: create_report() + add_report_image() + save_detection() + save_severity()
    UI->>GEO: run_hotspot_clustering() + calculate_and_save_all_priorities()
    GEO->>DB: Replace hotspots/links & upsert priority_scores + ranks
    UI->>DB: log_audit("REPORT_CREATE") + add_notification()
    Officer->>UI: Inspect Priority Queue / Map & dispatch task
    UI->>DB: create_task() (status -> Under Cleanup) + assign_task_to_worker()
    Worker->>UI: Accept task (In Progress) / optionally Report Blocked
    Worker->>UI: Upload Before/After photos & submit completion
    UI->>VER: verify_cleanup_images(before, after)
    VER-->>UI: reduction %, ORB match confidence, ai_verdict
    UI->>DB: save cleanup_verifications + status -> Awaiting Verification
    Officer->>UI: Review photos & commit verdict (Verified Clean / Needs Re-cleaning)
    UI->>DB: status -> Cleared (or Reopened) + report_status_history + audit_logs
```

### 7.2 Activity Diagram — Incident Ticket Lifecycle

```mermaid
flowchart TD
    A([Start: Citizen Files Report]) --> B{Active ticket within 60m?}
    B -->|Yes| C[Show Duplicate Warning<br/>Recommend Follow-up Note]
    B -->|No| D[Run YOLOv8n / OpenCV Fallback]
    C -->|Proceed Anyway| D
    D --> E[Compute HSV/Value Coverage % & Severity Tier]
    E --> F[Save Report, Image, Detection, Severity]
    F --> G[Re-run Haversine DBSCAN eps=200m, min_samples=2]
    G --> H[Recompute Priority Scores & Ranks]
    H --> I[Officer Views Priority Queue / Map]
    I --> J[Dispatch Task to Strike Team / Assign Worker]
    J --> K{Site Accessible?}
    K -->|No| L[Worker Reports Blocked + Reason]
    L --> M[Supervisor Unblocks -> In Progress]
    M --> K
    K -->|Yes| N[Worker Executes Cleanup & Uploads Before/After]
    N --> O[AI Verification: Coverage Reduction % & ORB Matches]
    O --> P{Officer Decision}
    P -->|Verified Clean| Q[Status: Cleared / Closed + History & Audit]
    P -->|Needs Re-cleaning| R[Status: Reopened]
    R --> J
    Q --> S([End])
```

---

## 8. Algorithms, Formulas & Verified Code Excerpts

### 8.1 Multi-Criteria Priority Scoring (`src/engine/priority.py:15-92`)
$$P_i = w_s S_i + w_r R_i + w_w W_i + w_t T_i, \quad \sum w = 1.0, \quad P_i \in [0, 100]$$
- Default weights (`src/config.py:75-80`): $w_s = 0.35$, $w_r = 0.25$, $w_w = 0.20$, $w_t = 0.20$.
- Waste hazard weights $W_i$ (`src/config.py:63-71`): `hazardous=95`, `organic=80`, `mixed_trash=75`, `plastic=60`, `glass=55`, `metal=45`, `paper=35` (unknown default `60.0`).
- Recurrence $R_i$: hotspot's `recurrence_score` if clustered, else default `20.0` (`priority.py:116`).
- Aging urgency $T_i$: `clip(elapsed_days × 12.5, 5.0, 100.0)` — caps at **8 days pending**.
- Action tiers: `≥80 CRITICAL (6h)` | `≥60 HIGH (24h)` | `≥40 MODERATE (48h)` | `<40 LOW (routine)`.

### 8.2 Waste Coverage & Severity Grading (`src/ml/severity.py:15-110`)
- **Coverage %:** Convert BGR → HSV; `sat_mask = (S > 55)`; `val_mask = (|V - medianBlur(V, 21)| > 40)`; `combined = sat_mask OR val_mask`; morphological `CLOSE` (7×7 rect, 2 iterations); `clip((nonzero / total_px) × 100, 0.0, 85.0)`.
- **Severity Rules (`SEVERITY_THRESHOLDS`: `low_max_obj=2, low_max_cov=15%, med_max_obj=6, med_max_cov=40%`):**
  1. `hazardous` present → `High`, `base=95.0`
  2. `total_objects > 6` OR `coverage >= 40%` → `High`, `min(100, 75 + 0.5·C + 1.5·N)`
  3. `total_objects <= 2` AND `coverage < 15%` → `Low`, `max(10, 15 + 1.2·C + 3.0·N)`
  4. Otherwise → `Medium`, `clamp(40 + 0.6·C + 2.5·N, 40, 74)` (+`8.0` if `organic`, capped at `74.0`).

### 8.3 Pure-NumPy Haversine DBSCAN (`src/ml/clustering.py:18-178`)
- Great-circle distance (`R = 6,371,000 m`), pairwise $O(n^2)$ matrix + BFS queue expansion (`eps = 200.0 m`, `min_samples = 2`).
- Cluster radius clamped to `[50.0, 400.0] m`; **Recurrence score:** `min(100.0, 25.0 × incident_count + 0.15 × avg_severity)`.
- *Time complexity:* $O(n^2)$ — fine for prototype scale (~tens/hundreds of reports), requires PostGIS/BallTree at city scale.

### 8.4 OpenCV Fallback Detection (`src/ml/detector.py:47-99`)
- Grayscale → GaussianBlur `(5,5)` → Adaptive Gaussian Threshold (`BINARY_INV, block=15, C=4`) → Dilate `(5,5, iter=2)` → External Contours.
- Keep `250 < area < 0.45 × img_area`; heuristic confidence `clip(0.65 + 0.25 × circularity, 0.50, 0.94)`; cap top 15 boxes. Note: class labels in fallback cycle `["plastic","mixed_trash","organic","paper"]` by index (demo heuristic, **not real classification**).

### 8.5 Before/After Verification (`src/ml/verification.py:16-86`)
- `reduction_pct = clamp(((cov_before - cov_after) / cov_before) × 100, 0, 100)`.
- Viewpoint check: `ORB(nfeatures=500)` + `BFMatcher(NORM_HAMMING, crossCheck=True)`; `viewpoint_confidence = clip(40 + 0.8 × match_count, 40, 95)`.
- Verdict: `≥80% Approved` | `50–79.9% Uncertain` | `<50% Rejected`. Always flags `human_verification_required = True`.

### 8.6 Recurrence Interval Index (`src/ml/recurrence.py:13-69`)
- Sorts timestamps, computes mean interval days: `≤3d` → High (`base=90`), `≤7d` → Elevated (`base=72`), `>7d` → Moderate (`base=45`), isolated → Low (`15.0`); `clip(base + 2.5 × count, 0, 100)`.

### 8.7 FCFS vs Priority Simulation (`src/engine/evaluation.py:14-104`)
- `daily_capacity = max(1, crews × cleanups_per_crew_day)`; `wait_days = (queue_index // daily_capacity) + 0.5`.
- Compares FIFO (`created_at ASC`) vs Priority (`priority_score DESC`) mean wait days by severity tier & cumulative severity resolved per day.

**Core Snippet — `src/engine/priority.py:48-57`:**
```python
T = float(np.clip(elapsed_days * 12.5, 5.0, 100.0))
total_score = (
    w["severity"] * S + w["recurrence"] * R +
    w["waste_type"] * W + w["waiting_time"] * T
)
final_score = round(float(np.clip(total_score, 0.0, 100.0)), 1)
```

---

## 9. Testing & Live Results Evidence

### 9.1 Verified Automated Test Suite (`python -m pytest tests/ -v`)
- **Result (run live 2026-12-26):** **`30 passed in 70.11s (100% pass rate)`** across **11 test files** (Python 3.12.4, pytest 9.1.1).

| Test File | Count | What Is Verified |
| :--- | :-: | :--- |
| `test_assistant_render.py` | 3 | LaTeX `$$...$$` segmentation, exact formula string, tracking card markdown |
| `test_clustering.py` | 2 | Koramangala–Indiranagar Haversine (~4.5 km), 3 clustered + 1 isolated noise point |
| `test_database.py` | 3 | User CRUD, report lifecycle, task creation & status sync |
| `test_detector.py` | 2 | OpenCV contour fallback on synthetic image, `FileNotFoundError` handling |
| `test_evaluation.py` | 1 | Priority high-severity wait ≤ FCFS wait on 2-ticket case |
| `test_priority.py` | 2 | Critical (`≥80`) and Low (`<40`) priority scoring & action strings |
| `test_rbac.py` | 1 | Role keys & Citizen vs Admin permission boundaries |
| `test_redesign.py` | 5 | Search service, assistant intents, report validation bounds, hero fallback CSS, badge HTML |
| `test_role_workflows.py` | 6 | Full RBAC matrix + `enforce_permission`, 4-stage lifecycle history, worker accept/blocked/submit, citizen follow-ups + duplicate matching, PDF/CSV generation, assistant DB grounding |
| `test_severity.py` | 4 | Low, Medium, High (volume), High (hazardous override) |
| `test_verification.py` | 1 | Before/after synthetic pair yields `≥70%` waste reduction |

*Testing Gap:* No automated tests cover live YOLOv8n accuracy/mAP on real waste photos, Streamlit E2E browser UI rendering, concurrent multi-user SQLite writes, or the `dashboard.py:844` admin recalibration call.

### 9.2 Live Simulation Results (`data/nirmaan.db`, 20 reports, `cap/crew/day = 2`)
*(Computed live by running `evaluate_fcfs_vs_priority(repo)` against the current database — clearly label as **SIMULATED** on slides.)*

| Active Crews | Daily Cap | FCFS High-Sev Avg Wait | NIRMAAN High-Sev Avg Wait | High-Sev Reduction | Med Wait (FCFS → NIRMAAN) | Low Wait (FCFS → NIRMAAN) |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 crew | 2/day | `5.12 days` | `2.75 days` | **`-46.3%`** | `3.50 → 5.07 d` | `6.90 → 8.50 d` |
| **2 crews (default)** | **4/day** | **`2.62 days`** | **`1.38 days`** | **`-47.6%`** | `1.79 → 2.64 d` | `3.30 → 4.10 d` |
| 3 crews | 6/day | `1.75 days` | `1.12 days` | **`-35.7%`** | `1.21 → 1.50 d` | `2.30 → 2.90 d` |

**Cumulative Severity Resolved (Default: 2 crews, 4 tickets/day, total severity = `1303.2`):**

| Dispatch Day | FCFS Cumulative | NIRMAAN Cumulative | Advantage |
| :-: | :-: | :-: | :-: |
| Day 1 | `296.0` | `367.0` | `+71.0 (+24.0%)` |
| Day 2 | `608.0` | `691.0` | `+83.0 (+13.7%)` |
| Day 3 | `790.0` | `961.0` | `+171.0 (+21.6%)` |
| Day 4 | `976.6` | `1180.6` | `+204.0 (+20.9%)` |
| Day 5 | `1303.2` | `1303.2` | Tie (all 20 resolved) |

**Live DB Snapshot:** `20` total reports (`11` Pending, `5` Under Cleanup, `4` Cleared), `8` high-severity unresolved, `3` active hotspots, avg priority `66.2/100`, `9` tasks, `4` verifications (all seeded `95.4%`), `8` users, `8` audit logs, `7` unread notifications, `0` follow-up notes.  
**Top Ranked Pending Reports:** `#1 REP-BLR-001` (Koramangala, mixed_trash, High, `91.9`), `#2 REP-BLR-008` (Malleshwaram, organic, High, `90.2`), `#3 REP-BLR-002` (Koramangala, organic, High, `85.4`), `#4 REP-BLR-005` (Indiranagar, hazardous, High, `81.0`).

---

## 10. Actual Implementation Status, Discrepancies & Known Defects

| Feature / Area | Actual Status | Details |
| :--- | :--- | :--- |
| Streamlit multi-page portal & 5 role dashboards | **Implemented** | 14 routed views + dark navy/emerald glassmorphic UI (`app.py`, `dashboard.py`) |
| SQLite 14-table schema, WAL, migrations | **Implemented** | Live DB healthy; verified 14 tables & 6 indexes |
| Priority engine & FCFS simulator | **Implemented** | Verified & tested; exact formula matches UI/assistant |
| Pure-NumPy Haversine DBSCAN & recurrence index | **Implemented** | Works cleanly without sklearn |
| Before/after coverage + ORB verification | **Implemented** | Works on synthetic/real pairs; UI auto-maps verdict in `verification_view.py:111` |
| ReportLab PDF & CSV exports | **Implemented** | Executive PDF line `99` hardcodes `"35.8% (Simulated)"` instead of live eval |
| Grounded rule-based civic assistant & search | **Implemented** | Queries live SQLite; not an LLM |
| Custom waste-trained YOLOv8 (`yolov8_waste_best.pt`) | **Unimplemented** | Weights absent; running base COCO `yolov8n.pt` |
| Production auth / SSO / OAuth2 / MFA | **Unimplemented** | Demo persona switcher defaults to `Administrator` |
| Automated route optimization (VRP / OR-Tools) | **Unimplemented** | Only an external Google Maps GPS link (`dashboard.py:105`) |
| Cryptographic audit trail | **Unimplemented** | Plain append-only SQLite table; no hashes/signatures |
| REST API / FastAPI / PostgreSQL+PostGIS / WhatsApp | **Planned (P2)** | Documented in `docs/feature-roadmap.md` & pilot guide only |
| Face/license-plate blurring & road-centerline snapping | **Planned** | Mentioned in pilot guide ethics section only |

**Doc-vs-Code Discrepancies (Do NOT repeat outdated doc text!):**
1. **Clustering library:** `README.md`, `docs/*`, `landing.py`, and `assistant_service.py` say **"Scikit-learn DBSCAN"** → actual `src/ml/clustering.py` is **pure-NumPy DBSCAN** (`scikit-learn` is never imported).
2. **Table count:** `docs/database-architecture.md` says **12 tables**, `dashboard.py:812` hardcodes **15 Tables** → actual `schema.sql` & `data/nirmaan.db` have **14 tables**.
3. **Test count:** `README.md` badge says **27 passed**, `README.md` text says **21 passed**, `implementation-audit.md` says **16 passed** → actual live pytest run is **30 passed**.
4. **Verification method:** `README.md:85` says **"color-histogram differencing"** → actual `verification.py` uses **HSV/luminance pixel coverage % + ORB feature matching**.
5. **File paths in `README.md`:** Lists `src/ml/priority_engine.py` & `src/ml/evaluation.py` → actual paths are `src/engine/priority.py` & `src/engine/evaluation.py`.
6. **Hardcoded bug in Admin Calibration (`src/ui/views/dashboard.py:844`):** Passes `weights=weights_dict` to `calculate_and_save_all_priorities()`, which expects `custom_weights=` → **raises `TypeError` at runtime** (`settings_view.py:70` uses `custom_weights=` correctly).
7. **Other minor bugs:** `reports_export.py` exec PDF hardcodes `35.8%`; `services/report_service.py` is unused by `report_incident.py`; `src/ui/views/user_management.py` is unrouted; `dashboard.py:346` puts literal `&mdash;` inside `st.selectbox`; `create_report()` logs initial history as `'Submitted'` while table default is `'Pending'`.
8. **Git hygiene note:** `tatus` (15 KB) is an accidental committed `git status` dump; `REP-BLR-0E564D` images on disk have no DB row.

---

## 11. Literature Survey & Missing Information

### 11.1 Verified References Present in Repository
| # | Reference | Verified Metadata in Repo | Status / Missing Fields |
| :-: | :--- | :--- | :--- |
| 1 | **TACO Dataset** — Pedro F. Proença & Pedro Simões, *TACO: Trash Annotations in Context for Litter Detection*, 2020 | Mentioned in `docs/model-setup-and-datasets.md:53-57`; CC BY 4.0, 60 classes / 6 super-categories, COCO JSON | `[MISSING: arXiv ID / venue / DOI / URL]` |
| 2 | **TrashNet Dataset** — Gary Thung & Mindy Yang, *Classification of Trash for Recyclability Status*, Stanford University, 2016 | Mentioned in `docs/model-setup-and-datasets.md:59-62`; 2,527 images, 6 classes | `[MISSING: URL / GitHub link / paper venue]` |
| 3 | **Ultralytics YOLOv8** | Used via `ultralytics 8.4.53`, `README.md:5` links `https://github.com/ultralytics/ultralytics` | `[MISSING: official citation / release year in repo]` |
| 4 | **DBSCAN** — Ester, Kriegel, Sander, Xu (1996) | Algorithm implemented in `src/ml/clustering.py` (no citation text in repo) | `[VERIFY: add full KDD 1996 citation from literature]` |
| 5 | **ORB** — Rublee et al. (2011) | Used via `cv2.ORB_create(nfeatures=500)` in `src/ml/verification.py:46` | `[VERIFY: add full ICCV 2011 citation if citing]` |
| 6 | **OpenStreetMap / Folium / Streamlit / OpenCV / ReportLab** | Used directly in codebase | Software library citations only |

### 11.2 Missing Information Claude Must Flag as `[PLACEHOLDER]`
- `[MISSING]` Team member names, USNs/roll numbers, guide name, department, college name, semester/academic year (take from existing PPT attachment if present).
- `[MISSING]` Formal **Literature Survey papers** (IEEE/Springer/ACM waste-detection & smart-SWM papers, comparative accuracy table) — repo only cites TACO & TrashNet, so Claude must NOT fabricate additional papers.
- `[MISSING]` Fine-tuned YOLOv8 training metrics (**mAP@0.5, mAP@0.5:0.95, precision, recall, F1, confusion matrix, epoch curves**) — model has **not been trained yet**.
- `[MISSING]` Empirical before/after verification accuracy vs human inspector ground truth.
- `[MISSING]` Real Bengaluru/BBMP complaint dataset statistics (the "40% re-dumping within 72 hours" line in `docs/bbmp-pilot-proposal-guide.md:18` has **no source citation** — do NOT present it as a proven statistic unless the user supplies a source!).
- `[MISSING]` Live UI screenshots (landing hero, Live Map, Report Incident, Priority Queue, Role Dashboards, Verification, Evaluation chart).
- `[MISSING]` `LICENSE` file referenced in `README.md:8,237`.

---

## 12. Slide-by-Slide PPT Requirements (Official College Template Sequence)

> Follow exact order below. Keep bullets crisp (4–6 short lines max per slide) and preserve existing NIRMAAN AI PPT visual design.

### Slide 1 — Introduction
- **Title:** Introduction (preceded by Cover Slide preserving existing PPT title/team metadata)
- **Content:** Project identity (**NIRMAAN AI — Garbage Hotspot Prioritization**); domain (AI-assisted urban solid waste triage & civic decision support); Bengaluru context (ward-based municipal sanitation prototype); core shift from reactive FCFS ticketing to explainable, evidence-driven triage; Phase 2 progress summary (end-to-end Streamlit + SQLite + CV + DBSCAN + RBAC prototype).
- **Technical details:** Independent academic prototype (not official BBMP); 14-table SQLite WAL backend; 14 active operational screens; 30/30 passing automated tests.
- **Visual:** Existing Vidhana Soudha hero backdrop (`assets/images/bengaluru_hero.jpg`) + compact 4-stage icon strip (Detect → Cluster → Prioritize → Verify).
- **Sources:** `app.py`, `src/config.py:104-107`, `README.md:10-22`.
- **Must NOT claim:** Official BBMP deployment, government endorsement, or live city-wide sensor feed.

### Slide 2 — Objectives
- **Title:** Project Objectives
- **Content:** 6 concise objectives: (1) Automated waste detection & 3-tier severity grading (`Low/Med/High`); (2) Structured geotagged incident storage with lifecycle history; (3) Spatiotemporal hotspot detection (`eps=200 m`); (4) Transparent 4-factor priority ranking with aging prevention; (5) Closed-loop 5-role task dispatch & before/after visual verification; (6) Quantitative simulation comparing priority queuing vs FCFS.
- **Technical details:** Map each objective to its implemented status (`5 Implemented`, `CV fine-tuning Pending custom weights`).
- **Visual:** 2×3 numbered card grid with status pill per objective.
- **Sources:** `docs/requirements-audit.md`, `src/ml/`, `src/engine/`, `src/database/`.
- **Must NOT claim:** Custom YOLOv8 waste-class accuracy achieved or route optimization (VRP) completed.

### Slide 3 — Literature Survey
- **Title:** Literature Survey
- **Content:** Present verified dataset/method references already documented in repo: **TACO** (Proença & Simões, 2020 — 60 classes, CC BY 4.0, limitation: close-up litter vs Indian blackspots), **TrashNet** (Thung & Yang, 2016 — 2,527 indoor images, limitation: clean white backgrounds), **YOLOv8** (real-time single-stage object detection), **DBSCAN** (density-based clustering with Haversine distance), **ORB** (binary feature matching for viewpoint verification). Leave **2–3 clearly marked placeholder rows** for the student's peer-reviewed Phase 1 survey papers from the attached existing PPT.
- **Technical details:** Highlight the **research gap** (existing litter datasets under-represent overflowing municipal dhalos; standalone detectors lack prioritization, recurrence, and closure verification).
- **Visual:** Comparison table: *Work/Dataset | Method/Data | Strength | Limitation / Gap Addressed*.
- **Sources:** `docs/model-setup-and-datasets.md:51-62`, existing Phase 1 PPT attachment.
- **Must NOT claim:** Fabricated IEEE/Springer paper titles, authors, DOIs, or mAP numbers not in the attached Phase 1 PPT.

### Slide 4 — Drawbacks of Existing System
- **Title:** Drawbacks of Existing System
- **Content:** (1) Naive **FCFS ordering** lets hazardous/overflowing blackspots wait behind older minor litter; (2) No automated visual severity assessment (text-only complaints); (3) Repeat complaints at chronic sites treated as isolated tickets; (4) Duplicate reports clutter dispatch queues; (5) Closure relies on manual/unverified calls without before/after visual checks; (6) No aging protection or transparent score rationale for citizens/officers.
- **Technical details:** Tie FCFS drawback directly to the simulation baseline (`2.62 days` avg high-severity wait under 2 crews vs `1.38 days` prioritized on 20-report DB).
- **Visual:** Simple "Before (FCFS Linear Queue)" bottleneck diagram vs pain-point icons.
- **Sources:** `README.md:17-22`, `src/ui/views/landing.py:23-36`, `src/engine/evaluation.py`.
- **Must NOT claim:** Uncited `"40% re-dump within 72 hours"` municipal statistic from pilot guide.

### Slide 5 — Problem Statement
- **Title:** Problem Statement
- **Content:** Crisp 2–3 sentence formal statement: Urban sanitation portals process citizen waste complaints sequentially without accounting for visual severity, waste hazard, chronic recurrence, or elapsed waiting time. As a result, critical health hazards and persistent blackspots face avoidable cleanup delays and weak verification. **Design a transparent, vision-assisted, geospatially aware decision-support platform** that detects/grades waste, aggregates recurring hotspots, prioritizes clearance fairly, and verifies cleanups with full auditability.
- **Technical details:** Define inputs (image, GPS lat/lon, ward, category, timestamp), core constraint (explainable scoring + Bengaluru bounds), and output (ranked dispatch queue + verified closure).
- **Visual:** Single highlighted problem box + 3 small context callouts (*Severity Blindness · Spatial Blindness · Verification Gap*).
- **Sources:** `README.md:15-22`, `src/ui/views/landing.py:23-36`.
- **Must NOT claim:** Official BBMP Sahaya/1912 database statistics or internal audit figures.

### Slide 6 — Proposed System
- **Title:** Proposed System
- **Content:** End-to-end **NIRMAAN AI** workflow combining: (1) Photo-based triage (YOLOv8n + OpenCV coverage); (2) 60 m Haversine duplicate warning; (3) Pure-NumPy Haversine DBSCAN hotspot clustering (200 m); (4) Explainable scoring `P = 0.35S + 0.25R + 0.20W + 0.20T` with manual override; (5) 5-role civic portal (`Admin, Ward Officer, Supervisor, Worker, Citizen`) + grounded SQL civic assistant; (6) Before/after ORB + coverage verification & PDF/CSV reporting.
- **Technical details:** List **key advantages over FCFS**: urgency-first dispatch, starvation prevention (`T` capped at 8 days), chronic hotspot visibility, graceful CPU/fallback resilience, transparent audit trail.
- **Visual:** Horizontal 6-stage pipeline infographic (Citizen Report → CV Triage → DBSCAN Clustering → Priority Engine → Task Dispatch → Verified Closure).
- **Sources:** `app.py`, `src/ml/`, `src/engine/`, `services/`.
- **Must NOT claim:** LLM/GenAI chatbot, automated truck routing (VRP), or custom fine-tuned model in production.

### Slide 7 — Requirement Engineering
- **Title:** Requirement Engineering
- **Content:** Two-column summary of **Functional Requirements (FR1–FR11)** and **Non-Functional Requirements (NFR)** plus **actual verified tech stack**: Python 3.12.4, Streamlit 1.56.0, OpenCV 4.13.0, Ultralytics 8.4.53 (`yolov8n.pt`), NumPy 2.4.4, Pandas 3.0.2, Folium 0.20.0, ReportLab 5.0.1, SQLite 3 (WAL), Pytest 9.1.1. Note hardware/software constraints (runs on CPU; requires internet only for OSM tiles & Google Fonts).
- **Technical details:** Explicitly distinguish *Implemented* vs *Planned (SSO/OAuth2, PostGIS, custom weights)*.
- **Visual:** Clean 2-column FR/NFR matrix + compact Tech Stack badge row.
- **Sources:** `requirements.txt`, `src/config.py`, `src/auth/rbac.py`, Section 2.1–2.2 above.
- **Must NOT claim:** `scikit-learn` or `matplotlib` used in runtime code; FastAPI/React stack; password authentication.

### Slide 8 — Conceptual / Analysis Modelling
- **Title:** Conceptual / Analysis Modelling
- **Content:** **Use-Case Overview** across 5 actors (`Citizen`, `Cleanup Worker`, `Sanitation Supervisor`, `Ward Officer`, `Administrator`) and **Domain Data Model** highlighting the **14 normalized SQLite tables** (core entities: `users`, `reports`, `detections`, `severity_assessments`, `hotspots`, `hotspot_reports`, `priority_scores`, `cleanup_tasks`, `cleanup_verifications`, `report_status_history`, `report_followups`, `notifications`, `audit_logs`, `report_images`).
- **Technical details:** Show key relationships (1:1 report→detection/severity/priority/task; M:N hotspots↔reports via `hotspot_reports`; 1:1 task→verification; FK cascade + CHECK constraints).
- **Visual:** Left: compact 5-actor Use-Case diagram. Right: simplified ER Diagram from Section 5 (group minor tables cleanly for legibility).
- **Sources:** `src/database/schema.sql`, `src/auth/rbac.py:10-37`.
- **Must NOT claim:** 12 or 15 tables (actual = **14**); PostgreSQL/PostGIS deployed.

### Slide 9 — System Architecture
- **Title:** System Architecture
- **Content:** **4-Layer Modular Monolith** inside Streamlit: (1) Presentation Layer (`app.py`, `components/`, 14 routed views); (2) Services & RBAC Layer (`rbac.py`, `assistant_service.py`, `search_service.py`); (3) ML/CV & Decision Engines (`detector`, `severity`, `clustering`, `recurrence`, `verification`, `priority`, `evaluation`, `reporting`); (4) Persistence Layer (`repository.py`, `connection.py`, SQLite WAL 14 tables + local image/PDF store). External: OpenStreetMap tiles & Google Maps URL links.
- **Technical details:** Emphasize **fallback chain** inside Vision layer (`custom_yolo → base_yolo → opencv_saliency_demo`) and **no separate REST API** (direct Python calls).
- **Visual:** Clean layered architecture diagram (based on Mermaid flowchart in Section 4) with arrows showing data flow & fallback path.
- **Sources:** `app.py`, `src/`, `components/`, `services/`.
- **Must NOT claim:** Microservices, FastAPI backend, cloud S3 storage, or active GPU cluster.

### Slide 10 — Modules
- **Title:** System Modules & Responsibilities
- **Content:** Group codebase into 8 cohesive modules: (1) Incident Ingestion & Duplicate Check; (2) CV Detection & Severity Engine; (3) Spatiotemporal Hotspot & Recurrence; (4) Priority Scoring & Simulation Engine; (5) Interactive GIS Map & Universal Search; (6) RBAC Operations & Task Workflow; (7) Before/After Verification & Audit Trail; (8) Civic Assistant & PDF/CSV Reporting.
- **Technical details:** Map each module to exact file path + key metric (e.g., `14` routed UI views, `5` roles, `11` assistant intents, `3` PDF dossier types, `890`-line DAO).
- **Visual:** Compact 8-row table (*Module | Core Files | Key Responsibility | Status*).
- **Sources:** Section 6 Module Decomposition.
- **Must NOT claim:** `user_management.py` standalone route active (it lives as a tab inside `dashboard.py`) or `report_service.py` wired into UI.

### Slide 11 — Sequence Diagram
- **Title:** Sequence Diagram — End-to-End Incident & Cleanup Flow
- **Content:** Step-by-step message exchange across `Citizen`, `Streamlit UI`, `CV Engine`, `SQLite Repository`, `DBSCAN + Priority Engine`, `Ward Officer`, `Cleanup Worker`, and `Verification Engine` — from photo submission through ranked dispatch, cleanup proof upload, AI reduction check, and final supervisory closure.
- **Technical details:** Include duplicate warning check (`60 m`), recalculation trigger (`run_hotspot_clustering` + `calculate_and_save_all_priorities`), and audit/history writes.
- **Visual:** Redraw Mermaid `sequenceDiagram` from Section 7.1 cleanly with 7–8 lifelines and numbered steps (1–12) for slide readability.
- **Sources:** `src/ui/views/report_incident.py:128-215`, `src/database/repository.py`, `src/ui/views/dashboard.py`.
- **Must NOT claim:** Async webhook/message-queue brokers or REST HTTP payloads.

### Slide 12 — Activity Diagram
- **Title:** Activity Diagram — Incident Lifecycle Workflow
- **Content:** Decision-driven workflow covering: duplicate check (`≤60 m`?) → CV detection/fallback → severity grading → clustering & scoring → officer dispatch → **site accessible?** (branch to `Blocked` → Supervisor unblock) → upload Before/After proof → AI verification (`Approved ≥80%` / `Uncertain 50–79%` / `Rejected <50%`) → **officer sign-off** (`Verified Closed/Cleared` vs `Reopened` loop).
- **Technical details:** Reference the actual `reports.status` 14-value state constraint and `report_status_history` timeline log.
- **Visual:** Clean vertical/two-column Activity Diagram from Section 7.2 with diamond decision nodes and color-coded terminal states.
- **Sources:** `src/database/schema.sql:29-33,138-141`, `src/database/repository.py:597-775`, `src/ml/verification.py:60-68`.
- **Must NOT claim:** Automated ticket closure without human review (`human_verification_required = True`).

### Slide 13 — Algorithms
- **Title:** Core Algorithms & Mathematical Formulations
- **Content:** Four verified algorithms with concise formulas/pseudocode:
  1. **Priority Scoring:** `P = 0.35·S + 0.25·R + 0.20·W + 0.20·T` (`T = clip(days×12.5, 5, 100)`, `W` hazard lookup `35–95`).
  2. **HSV/Luminance Coverage & Severity Grading:** `sat>55 OR |V−medianBlur(V,21)|>40`, closing `7×7×2`, capped `85%`; Low/Med/High thresholds + hazardous override (`95`).
  3. **Pure-NumPy Haversine DBSCAN:** Great-circle distance matrix (`eps=200 m, min_samples=2`), BFS cluster expansion; `R = min(100, 25·count + 0.15·avg_sev)`.
  4. **Cleanup Verification:** `% reduction = (C_b − C_a)/C_b × 100` + ORB (`500` keypoints) Hamming BFMatcher viewpoint check.
- **Technical details:** Mention time complexity of DBSCAN (`O(n²)`) and OpenCV contour fallback rule (`250 < area < 0.45·total`).
- **Visual:** 4 clean formula cards (2×2 layout) with exact threshold pills.
- **Sources:** `src/engine/priority.py`, `src/ml/severity.py`, `src/ml/clustering.py`, `src/ml/verification.py`, `src/config.py`.
- **Must NOT claim:** Scikit-learn DBSCAN, color-histogram differencing, or trained ML recurrence forecasting.

### Slide 14 — Implementation
- **Title:** Implementation Highlights
- **Content:** Summarize working prototype build: **4 key code layers** (DB migration/WAL, CV 3-tier fallback, 5-role Streamlit dashboards, PDF/CSV & grounded assistant); **live database state** (`20` reports, `3` active hotspots, `9` tasks, `4` verifications, `8` users); **real image triage test** (live uploads run through `yolov8n.pt`, saved annotated outputs in `data/uploads/annotated/`). Highlight UI hygiene fixes from latest commit `f290ed9` (LaTeX equation splitting, contrast fixes, safe HTML table rendering via `st.html()`).
- **Technical details:** Note current repo stats (`4,500+` approx Python/CSS lines? — omit exact LOC unless counted; use verified counts: `14` SQL tables, `14` routed views, `5` roles, `6` DB indexes, `168 KB` SQLite DB).
- **Visual:** 2–3 labeled **`[SCREENSHOT PLACEHOLDER]`** boxes (Home Hero + Civic Assistant | Live Folium Hotspot Map | Report Triage & Priority Queue) + compact code snippet box (`priority.py:48-57`).
- **Sources:** `app.py`, `components/`, `src/ui/views/`, `data/nirmaan.db`, commit `f290ed9`.
- **Must NOT claim:** Zero bugs (acknowledge known `dashboard.py:844` `weights=` calibration bug in Limitations if asked, or keep slide focused on implemented working flows).

### Slide 15 — Testing
- **Title:** Testing & Verification
- **Content:** Present live **unit & workflow test execution**: `python -m pytest tests/ -v` → **`30/30 passed (100%)` in `70.11 s`** across **11 test files** (Python 3.12.4, pytest 9.1.1). Highlight key test coverage groups: CV fallback & severity rules (`6`), Geospatial DBSCAN & Haversine (`2`), Priority & FCFS evaluation (`3`), Database CRUD & RBAC workflows (`10`), UI services/rendering/assistant grounding (`8`), Verification (`1`).
- **Technical details:** Explicitly note **testing boundary**: synthetic/unit fixtures verified; **no mAP/F1 dataset evaluation or Selenium/Playwright E2E UI test yet**.
- **Visual:** Summary KPI banner (`30 Passed | 0 Failed | 11 Test Suites | 70.11 s`) + compact category table (from Section 9.1).
- **Sources:** Live `pytest` run log (Section 9.1), `tests/*.py`.
- **Must NOT claim:** 16, 21, or 27 tests (outdated docs), code-coverage %, or real-world CV accuracy %.

### Slide 16 — Results
- **Title:** Results & Discussion (Simulated Evaluation)
- **Content:** **Clearly label data as SIMULATED (15 seeded + 5 test uploads = 20 reports, `data/nirmaan.db`).** Show **live FCFS vs NIRMAAN Priority simulation** (default 2 crews × 2 cleanups/day): High-severity avg wait drops **`2.62 → 1.38 days` (`-47.6%`)**; sensitivity across 1 crew (`-46.3%`) and 3 crews (`-35.7%`). Cumulative severity resolved by Day 4: **`1180.6` (NIRMAAN) vs `976.6` (FCFS)** (`+20.9%`). Trade-off: Medium (`1.79 → 2.64 d`) & Low (`3.30 → 4.10 d`) intentionally defer slightly to protect urgent sites, while `T` aging prevents starvation. Also note **honest live CV finding:** base COCO `yolov8n.pt` yielded `0` waste detections on 3 uploaded images (`8–68 s` CPU), confirming need for custom fine-tuned weights.
- **Technical details:** Show top 3 active hotspots (`HS-BLR-001` Koramangala `8` inc / `100.0`, `HS-BLR-002` Malleshwaram `3` / `85.3`, `HS-BLR-003` Indiranagar `3` / `84.9`).
- **Visual:** Side-by-side **Bar Chart** (High/Med/Low Avg Wait: FCFS vs NIRMAAN, 2 crews) + **Line Chart** (Days 1–5 Cumulative Severity Resolved, exact values from §9.2) + optional screenshot box of Live Map/Evaluation UI.
- **Sources:** Live run of `src/engine/evaluation.py` on `data/nirmaan.db` (Section 9.2).
- **Must NOT claim:** Hardcoded `35.8%` from `reporting.py`, real municipal field outcomes, or fine-tuned YOLOv8 detection accuracy.

### Slide 17 — Conclusion
- **Title:** Conclusion & Future Enhancements
- **Content:** *Conclusion:* Delivered a working, tested, explainable Phase 2 civic decision-support prototype replacing naive FCFS waste dispatch with CV-assisted triage, Haversine DBSCAN clustering, weighted scoring, 5-role workflows, before/after verification, and audit logging. Simulated evaluation confirms strong critical-dwell reduction (`-35.7%` to `-47.6%` across 1–3 crews). *Key Limitations:* Base COCO `yolov8n.pt` (no custom waste weights), demo-mode auth, simulated data, O(n²) in-memory DBSCAN, minor defects (`dashboard.py:844`, hardcoded PDF KPI). *Future Work:* (1) Fine-tune YOLOv8 on TACO + Indian street blackspot images; (2) Migrate SQLite → PostgreSQL/PostGIS + FastAPI; (3) OAuth2/SSO & mobile/WhatsApp ingestion; (4) Fleet route optimization (OR-Tools VRP); (5) Longitudinal ML recurrence forecasting & privacy blurring; (6) Controlled BBMP 2-ward pilot.
- **Technical details:** Clean split: *Achievements* vs *Limitations* vs *Phase 3 / Pilot Roadmap*.
- **Visual:** 3-column layout (Achieved | Current Limitations | Future Roadmap arrows).
- **Sources:** `docs/feature-roadmap.md`, `docs/bbmp-pilot-proposal-guide.md`, Section 10.
- **Must NOT claim:** Pilot already approved by BBMP or production readiness achieved.

### Slide 18 — References
- **Title:** References
- **Content:** Formatted numbered reference list containing ONLY verified sources from Section 11.1 (TACO 2020, TrashNet 2016, Ultralytics YOLOv8 repo, DBSCAN — Ester et al. 1996, ORB — Rublee et al. 2011, OpenCV, Streamlit, Folium/OpenStreetMap, ReportLab), plus `[PLACEHOLDER]` slots for any extra Phase 1 literature papers from the attached existing PPT.
- **Technical details:** Keep consistent IEEE/APA citation style matching existing PPT template.
- **Visual:** Clean numbered list (two columns if >7 items).
- **Sources:** `docs/model-setup-and-datasets.md`, `requirements.txt`, `README.md`, existing Phase 1 PPT.
- **Must NOT claim:** Invented DOIs, volume/page numbers, or unverified paper links.
