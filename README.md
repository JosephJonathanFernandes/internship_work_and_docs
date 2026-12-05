# Internship Work and Documentation

This repository contains internship reports, weekly activity records, feedback
forms, presentation material, supporting images, and a Python simulation for
automotive CAN communication and AUTOSAR-style diagnostic workflows.

## Repository contents

| Path | Description |
| --- | --- |
| `CAN.py` | Python simulation of CAN arbitration, CAN FD, ISO 15765-2 CAN TP, PDU routing, UDS security access, and ECU flashing |
| `report/` | Final internship report, report parts, weekly diary PDFs, report format, and supporting images |
| `feedback forms/` | Industry and student internship feedback forms in PDF and DOCX format |
| `internship_ppt.pptx` | Internship presentation |
| `deeptej/` | Additional internship report sources and final PDFs of seniors from Visteon |

## CAN and AUTOSAR simulation

`CAN.py` demonstrates the main flow of an AUTOSAR automotive communication
stack:

- CAN and CAN FD frame handling
- CAN bus arbitration
- CAN Interface (CanIf)
- CAN Transport Protocol (CanTp) segmentation and reassembly
- PDU routing through PduR
- UDS Security Access (`0x27`)
- UDS request download and transfer services (`0x34`, `0x36`, `0x37`)
- ECU security check and flashing result

### Run the simulation

Python 3 is required. No additional packages are needed.

```bash
python3 CAN.py
```

The script prints the arbitration result, CAN FD frame, UDS security exchange,
CAN TP frames, and final flashing status.

## Internship reports

The primary report files are available under `report/`:

- `report/internship_report.pdf`
- `report/daily diary/`
- `report/during intenrship/`
- `report/parts/`

The `deeptej/reports final/` directory also contains the final internship report,
weekly activity diary, and declaration examples from seniors of Visteon.
