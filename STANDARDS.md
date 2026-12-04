# NTDB 1:2,000 Presentation Theme & Design Guidelines (STANDARDS.md)

This document establishes the official design system, typography, geometric parameters, and color palette applied across the NTDB 1:2,000 scale presentation decks in `1isto2k`.

---

## 1. Color Palette: Executive Navy & Royal Indigo Theme

To distinguish this deck from legacy presentations while retaining maximum executive authority, crisp contrast, and readability, the following palette is strictly enforced:

| Role | Color Name | Hex Code | RGB (0.0 – 1.0) | Usage |
| :--- | :--- | :--- | :--- | :--- |
| **Primary Accent / Slide Titles** | **Royal Indigo / Cobalt** | `#1A237E` | `rgb(0.102, 0.137, 0.494)` | All slide titles (Arial 20–22 pt Bold). |
| **Table Header Background** | **Deep Midnight Navy** | `#0D47A1` | `rgb(0.051, 0.278, 0.631)` | Table Header Row (Row 0) background fill. |
| **Table Header Text** | **Pure White** | `#FFFFFF` | `rgb(1.000, 1.000, 1.000)` | Table Header Row text (Arial 8.5–9.5 pt Bold). |
| **Alternating Row (Odd Rows)** | **Ice Blue / Light Mist** | `#EBF3FB` | `rgb(0.922, 0.953, 0.984)` | Alternating table data rows for scanning ease. |
| **Alternating Row (Even Rows)**| **Pure White** | `#FFFFFF` | `rgb(1.000, 1.000, 1.000)` | Standard table data rows. |
| **Table Body Text** | **Pure Black** | `#000000` | `rgb(0.000, 0.000, 0.000)` | All body text inside table cells. |
| **Border / Table Outlines** | **Subtle Slate Blue** | `#BBDEFB` | `rgb(0.733, 0.871, 0.984)` | Cell borders and dividing lines. |

---

## 2. Strict Layout Rules: Title and Table Only

Every content slide in the presentation adheres to a uniform **two-element structure**:
1. **Slide Title** (Top)
2. **Data Table** (Center / Body)

No floating unanchored cards, miscellaneous bullet text boxes, or decorative shapes are permitted.

---

## 3. Strict Coordinate & Layout Geometry (16:9 Widescreen)

The presentation canvas is standard **16:9 Widescreen** (`9,144,000 x 5,143,500 EMU`):

* **Left Margin:** Exactly **`450,000 EMU`** (`0.49 in` / `35 pt`).
* **Right Margin:** Exactly **`450,000 EMU`** (`0.49 in` / `35 pt`).
* **Total Content Width:** Exactly **`8,244,000 EMU`** (`9,144,000 - 2 x 450,000`).

### Title Placement:
* **Placeholder:** Theme Title Placeholder (`placeholder: TITLE`)
* `translateX: 450,000 EMU`
* `translateY: 300,000 EMU`
* `scaleX: 2.748`, `scaleY: 0.15` (Effective height `~450,000 EMU`, bottom edge at `750,000 EMU`)
* **Styling:** Arial, 20–22 pt, Bold, Color `#1A237E`, `indentStart: 0 PT`, `alignment: START`.
* **Single-line Rule:** Every title must remain on **exactly one line**.

### Table Placement & Breathing Room:
* **Table Top Coordinate:** Standardized to start at **`translateY: 1,050,000 EMU`**.
* **Title-to-Table Gap:** Mandatory minimum gap of **`300,000 EMU`** (`~0.33 in` / `24 pt`) between title bottom (`750,000 EMU`) and table top (`1,050,000 EMU`).
* **Table Width:** Exactly **`8,244,000 EMU`** across all slides.
* **Row Heights:** `170,000 – 240,000 EMU` depending on row count, ensuring zero bottom edge overflow (`Y < 4,900,000 EMU`).
* **Cell Padding / Indentation:** `indentStart: 6 PT`, `indentFirstLine: 6 PT` for clean left breathing room.

---

## 4. Slide Index & Structure

| Slide No. | Slide Title | Table Focus |
| :---: | :--- | :--- |
| **1** | Creation of 1:2,000 Scale Topographical Database (NTDB) | Document Attributes & Project Metadata |
| **2** | Milestones and High-Resolution Data Availability | Dataset Vintage, Area (Sq Km), and Milestone Alignment |
| **3** | SGO Out-Turn Norms & Mandays Requirement | Tentative Out-Turns vs Departmental & Outsourced Mandays |
| **4** | Departmental Manpower Baseline & Availability (AAP 2026–27) | Sanctioned/In-Position Technical Cadres, Deductions & Pools |
| **5** | Outsourcing Scope & Dedicated In-House QC Strategy | GeM Empanelled Outsourcing Packages & SoI Supervision |
| **6** | Detailed Quality Control Framework: Tier 1 vs Tier 2 QC | Tier 1 (Hired/Shift-2) vs Tier 2 (Regular/Shift-1) Audit Protocols |
| **7** | Geo-ICT Infrastructure: Existing Audit vs Proposed GeM Upgrades | Existing Aging Inventory vs Minimum Technical Specs via GeM |
| **8** | Comprehensive Fund Summary & Budget Requisition | Consolidated ₹2.08 Cr Budget Matrix across Heads |
| **9** | Conclusion & Submissions for Administrative Approval | Operational Compliance Pillars & Prayer for Approval |
