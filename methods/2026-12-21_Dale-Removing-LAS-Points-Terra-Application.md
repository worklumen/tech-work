# Dale Technologies — Removing LAS Points Using Building Footprint Vector Data in Terra Application

| Field | Detail |
|---|---|
| **Correspondence Ref.** | 717328/2026/KERALA & LAKSHADWEEP WING |
| **File No.** | KLGDC-T044-B/1/2026-KER-SZ (Computer No. 33131) |
| **Date** | 21 December 2026 (5:06:13 PM +0530) |
| **From** | Samay Kumar Chintada, Manager Projects, Dale Technologies (`samay@daletechnologies.in`, Mob: +91-9110519265) |
| **To** | Kerela Wing (`ker.gdc.soi@gov.in`) |
| **Cc** | Raju Soi (`raju.soi@gov.in`), Madhuchembath Soi (`madhuchembath.soi@gov.in`), S Koti (`koti@dale-technologies.com`), Lal (`lal@dale-technologies.com`), Vamshi Mandarapu (`vamshi@dale-technologies.com`) |
| **Subject** | Re: Regarding Amrut FE Vector data |
| **Attachment** | Removing las points using building footprint vector data in Terra Application (1.8 MB) |
| **Source File** | `methods/KLGDC-T044-B_1_2026-KER-SZ_correspondence_717328_2026_KERALA  LAKSHADWEEP WING_22-12-2026_12-51-08pm.pdf` |
| **Captured** | 2026-12-22 |

---

## Email

> Dear Sir,
>
> Please find the attached "Removing las points using building footprint vector data in Terra Application" document with this email.
>
> Thanks,  
> Samay.ch

---

## Technical Workflow — MicroStation & TerraScan (Terra Application)

1. **Software Environment:** Bentley MicroStation with TerraScan (Terra Application) used for the DSM-to-DTM conversion process.
2. **Load Tile LAS Data:** Open the project DGN (e.g., `VALANCHERY_DWG.dgn`) and select any tile LAS file to load (example tile: `C43K1F23.las`, Format: `LAS 1.2`, ~260,007,080 points).
3. **Input Point Cloud Classes:** Input LAS data contains only three classes:
   - `Never classified`
   - `Unclassified` (`1`)
   - `Ground` (`2`)
4. **Problem Identified:** Ground-classified points (`2 - Ground`) appear inside building footprints.
5. **Reclassification Using Building Footprint Vector Polygons:**
   - Select the building footprint polygon(s) in MicroStation.
   - Run TerraScan tool **`Classify Points Inside Shapes`**:
     - **From class:** `2 - Ground`
     - **To class:** `1 - Unclassified`
     - **Expand shape by:** `0.000 m`
6. **Result:** All LAS points inside the building footprint are moved from `Ground` (`2`) to `Unclassified` (`1`), leaving clean ground points outside the building structures for accurate DTM generation.
