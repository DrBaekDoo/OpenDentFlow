# OpenDentFlow

**An open-source toolkit for streamlining in-clinic digital dental workflows.**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Status: Active Development](https://img.shields.io/badge/Status-Active%20Development-brightgreen.svg)]()

---

## Overview

Modern dentistry increasingly relies on digital workflows—from intraoral scanning and CBCT imaging to CAD/CAM prosthodontics and implant planning. However, most clinical tools remain locked behind closed, proprietary ecosystems that limit interoperability, customization, and research accessibility.

**OpenDentFlow** bridges this gap by providing practicing clinicians, dental technicians, and digital-health developers with modular, transparent tools designed to integrate digital workflows directly into daily patient care.

## Core Modules & Features

* **CAD/CAM Data Handling:** Utilities for inspecting, converting, and preprocessing standard dental 3D scan formats (`.stl`, `.ply`, `.obj`) alongside intraoral scan metadata.
* **Prosthodontic & Implant Simulation:** Lightweight simulation workflows to assist with crown/laminate visualization, occlusal analysis, and implant positioning planning.
* **Radiographic Diagnostic Assistance:** Tools for organizing and analyzing 2D panoramic/periapical radiographs and 3D CBCT (`.dcm`) datasets to support clinical decision-making.
* **In-Clinic Workflow Automation:** Scripts and templates to standardize patient case documentation, lab communication, and digital archive management.

## Roadmap

- [x] Project architecture and core data schema definition
- [ ] Intraoral scan (`.stl` / `.ply`) mesh validation and alignment utilities
- [ ] DICOM (`.dcm`) viewer and basic radiographic annotation module
- [ ] Prosthodontic & implant treatment simulation prototype
- [ ] Comprehensive documentation, sample anonymized datasets, and unit tests

## Getting Started

> **Note:** OpenDentFlow is currently in active early development. APIs and module structures may evolve as clinical testing progresses.

```bash
# Clone the repository
git clone[https://github.com/DrBaekDoo/OpenDentFlow.git](https://github.com/DrBaekDoo/OpenDentFlow.git)
cd OpenDentFlow
