# Acceptance Test Plan (Test-First — Rev 7)

No test is marked `PASS` without recorded evidence in `tests/records/`. All physical and unexecuted checks remain `NOT RUN`.

| Test ID | Req ID | Source | Subsys | Phase | Method | Numeric Pass Limit | Status |
|---|---|---|---|---|---|---|---|
| TST-001 | REQ-XYG-001 | D01 | XYG | Phase 1 | Inspection | 100% conformance to REQ-XYG-001 | NOT RUN |
| TST-002 | REQ-FRM-001 | D02 | FRM | Phase 1 | Inspection | 100% conformance to REQ-FRM-001 | NOT RUN |
| TST-003 | REQ-FRM-002a | D03 | FRM | Phase 1 | Test | >= 300.0 mm unobstructed travel | NOT RUN |
| TST-004 | REQ-FRM-002b | D03 | FRM | Phase 1 | Test | >= 300.0 mm unobstructed travel | NOT RUN |
| TST-005 | REQ-FRM-002c | D03 | FRM | Phase 1 | Test | >= 300.0 mm unobstructed travel | NOT RUN |
| TST-006 | REQ-FRM-003a | D04 | FRM | Phase 1 | Inspection | 100% conformance to REQ-FRM-003a | NOT RUN |
| TST-007 | REQ-FRM-003b | D04 | FRM | Phase 1 | Inspection | R_in = 2.0 +/- 0.3 mm; flange >= 10.0 mm (OML working datum) | NOT RUN |
| TST-008 | REQ-FRM-003c | D04 | FRM | Phase 1 | Inspection | Hole/slot edge to bend line >= 8.0 mm | NOT RUN |
| TST-009 | REQ-ZAX-001a | D05 | ZAX | Phase 1 | Inspection | 100% conformance to REQ-ZAX-001a | NOT RUN |
| TST-010 | REQ-ZAX-001b | D05 | ZAX | Phase 1 | Inspection | 100% conformance to REQ-ZAX-001b | NOT RUN |
| TST-011 | REQ-UI-001 | D06 | UI | Phase 1 | Inspection | Window 98.0x40.5, enc Ø7.5, rst Ø7.0, buz Ø13.0 mm (BREP) | NOT RUN |
| TST-012 | REQ-XYG-002a | D07 | XYG | Phase 1 | Inspection | 100% conformance to REQ-XYG-002a | NOT RUN |
| TST-013 | REQ-XYG-002b | D07 | XYG | Phase 1 | Inspection | Flat unbent 1.6 mm CRMS top/bottom plates to start; confirmed by joiner prototype | NOT RUN |
| TST-014 | REQ-XYG-003 | D08 | XYG | Phase 1 | Inspection | 100% conformance to REQ-XYG-003 | NOT RUN |
| TST-015 | REQ-TOOL-001 | D09 | TOOL | Phase 1 | Inspection | 100% conformance to REQ-TOOL-001 | NOT RUN |
| TST-016 | REQ-XYG-004a | D10 | XYG | Phase 1 | Analysis | 10.00 +/- 0.05 mm OD; X clear span set by toolhead/probe margins (404 mm); LM10LUU fit & prov. parallelism (X 0.10, Y 0.15 mm) checked | NOT RUN |
| TST-017 | REQ-XYG-004b | D10 | ZAX | Phase 1 | Analysis | 2x 10.00 +/- 0.05 mm Z rods separate from screws; slotted holders + XY-float T8 mounts (D12); prov. Z parallelism 0.15 mm | NOT RUN |
| TST-018 | REQ-ZAX-002 | D11 | ZAX | Phase 1 | Inspection | 3x T8 (8 mm lead, 400 steps/mm @ 1.8°/1/16) triangle + 1 NEMA 17 (>=0.48 N*m hold @ <=1.2-1.5 A, SF>=2.0 vs pull-out @ <=8 mm/s; A4988 I_trip=1.15-1.20 A) + 1 closed GT2 belt | NOT RUN |
| TST-019 | REQ-ZAX-003a | D12 | ZAX | Phase 1 | Inspection | 100% conformance to REQ-ZAX-003a | NOT RUN |
| TST-020 | REQ-ZAX-003b | D12 | ZAX | Phase 1 | Inspection | Belt tensioning slots (+/-15 mm) on Z motor mount; deck flange screw holes & Z rod holders slotted for assembly alignment | NOT RUN |
| TST-021 | REQ-ZAX-004 | D13 | ZAX | Phase 1 | Inspection | 100% conformance to REQ-ZAX-004 | NOT RUN |
| TST-022 | REQ-BED-001 | D14 | BED | Phase 1 | Inspection | 100% conformance to REQ-BED-001 | NOT RUN |
| TST-023 | REQ-FRM-004 | D15 | FRM | Phase 1 | Inspection | Our own joints M3/M5 only (bought-part hardware exempt; CR-004 & D19 M8 exceptions) | NOT RUN |
| TST-024 | REQ-ELEC-001 | D16 | ELEC | Phase 1 | Inspection | NEMA 17 motors; step angle (1.8° vs 0.9°) verified & recorded for X, Y, Z, E; Z motor >=0.48 N*m hold (42x48 mm) & A4988 V_ref set to 1.15-1.20 A | NOT RUN |
| TST-025 | REQ-XYG-005a | D17 | XYG | Phase 1 | Test | 100% conformance to REQ-XYG-005a | NOT RUN |
| TST-026 | REQ-XYG-005b | D17 | XYG | Phase 1 | Inspection | 100% conformance to REQ-XYG-005b | NOT RUN |
| TST-027 | REQ-XYG-006 | D18 | XYG | Phase 1 | Inspection | Exactly 2 SKUs: 20T GT2 5 mm bore & 20T GT2 8 mm bore | NOT RUN |
| TST-028 | REQ-EXT-001 | D19 | EXT | Phase 1 | Inspection | Frame-mounted Bowden; MK8 kit avail TBD (CAD EXT phase); Wade's M8 fallback | NOT RUN |
| TST-029 | REQ-TOOL-002 | D20 | TOOL | Phase 1 | Inspection | V6 1.75 mm; owner picks avail TBD (CAD TOOL phase): 12 V 40 W heater, 100k NTC, 4010 fan, 5015 blower | NOT RUN |
| TST-030 | REQ-BED-002 | D21 | BED | Phase 1 | Inspection | Plate 310 x 310 mm; usable print area 300 x 300 mm | NOT RUN |
| TST-031 | REQ-BED-003 | D22 | BED | Phase 2 | Inspection | Phase 1: space/mount/wiring path reserved; Phase 2: TBD (Phase 2 heated bed) | NOT RUN |
| TST-032 | REQ-BED-004 | D23 | BED | Phase 2 | Inspection | Phase 2: denser perimeter loops; pass limit TBD (Phase 2 heated bed) | NOT RUN |
| TST-033 | REQ-ELEC-002 | D24 | ELEC | Phase 1 | Inspection | 100% conformance to REQ-ELEC-002 | NOT RUN |
| TST-034 | REQ-ELEC-003 | D25 | ELEC | Phase 1 | Inspection | 100% conformance to REQ-ELEC-003 | NOT RUN |
| TST-035 | REQ-ELEC-004 | D26 | ELEC | Phase 1 | Inspection | 100% conformance to REQ-ELEC-004 | NOT RUN |
| TST-036 | REQ-UI-002 | D27 | UI | Phase 1 | Inspection | 100% conformance to REQ-UI-002 | NOT RUN |
| TST-037 | REQ-UI-003 | D28 | UI | Phase 1 | Inspection | 100% conformance to REQ-UI-003 | NOT RUN |
| TST-038 | REQ-UI-004a | D29 | UI | Phase 1 | Inspection | 100% conformance to REQ-UI-004a | NOT RUN |
| TST-039 | REQ-UI-004b | D29 | UI | Phase 1 | Inspection | 100% conformance to REQ-UI-004b | NOT RUN |
| TST-040 | REQ-ELEC-005 | D30 | ELEC | Phase 1 | Inspection | Mega USB-B accessible outside the electronics bay | NOT RUN |
| TST-041 | REQ-ELEC-006 | D31 | ELEC | Phase 1 | Inspection | X & Y microswitches on 10 mm rods; NO Z microswitch | NOT RUN |
| TST-042 | REQ-FW-001 | D31 | FW | Phase 1 | Demonstration | 100% conformance to REQ-FW-001 | NOT RUN |
| TST-043 | REQ-PRB-001 | D32 | PRB | Phase 1 | Inspection | 100% conformance to REQ-PRB-001 | NOT RUN |
| TST-044 | REQ-PRB-002 | D33 | PRB | Phase 1 | Inspection | 100% conformance to REQ-PRB-002 | NOT RUN |
| TST-045 | REQ-PRB-003 | D34 | PRB | Phase 1 | Test | 5.0 +/- 0.2 V under load; GND < 0.5 ohm | NOT RUN |
| TST-046 | REQ-PRB-004 | D35 | PRB | Phase 1 | Inspection | 100% conformance to REQ-PRB-004 | NOT RUN |
| TST-047 | REQ-PRB-005a | D36 | PRB | Phase 1 | Inspection | 100% conformance to REQ-PRB-005a | NOT RUN |
| TST-048 | REQ-PRB-005b | D36 | PRB | Phase 1 | Test | PE continuity < 1.0 ohm on frame, metallic bed support, motors; PE != 12 V GND; glass excluded | NOT RUN |
| TST-049 | REQ-FW-002 | D37 | FW | Phase 1 | Demonstration | AUTO_BED_LEVELING_BILINEAR enabled (3x3 or 5x5 grid) | NOT RUN |
| TST-050 | REQ-FW-003 | D38 | FW | Phase 1 | Demonstration | ENABLE_LEVELING_FADE_HEIGHT + DEFAULT_LEVELING_FADE_HEIGHT 10.0 (M420 Z10) | NOT RUN |
| TST-051 | REQ-FRM-005 | D39 | FRM | Phase 1 | Inspection | 100% conformance to REQ-FRM-005 | NOT RUN |
| TST-052 | REQ-FRM-006 | D40 | FRM | Phase 1 | Inspection | SUPERSEDED by TST-059 (REQ-PRD-007) | SUPERSEDED |
| TST-053 | REQ-PRD-001 | PROD | FRM | Phase 1 | Test | 100% conformance to REQ-PRD-001 | NOT RUN |
| TST-054 | REQ-PRD-002 | PROD | XYG | Phase 1 | Test | 20 mm cube: X, Y, Z each 19.80–20.20 mm | NOT RUN |
| TST-055 | REQ-PRD-003 | PROD | FRM | Phase 1 | Test | Diagonal diff <= 1.0 mm on each face (X-Y, X-Z, Y-Z) | NOT RUN |
| TST-056 | REQ-PRD-004 | PROD | ELEC | Phase 1 | Test | Strain relief present; fused mains inlet; covered 12 V terminals; PE continuity < 1.0 ohm (frame/metallic bed support/motors; PE != 12 V GND; glass excluded) | NOT RUN |
| TST-057 | REQ-PRD-005 | PROD | FRM | Phase 1 | Inspection | Record actual hours only (no pass/fail) | NOT RUN |
| TST-058 | REQ-PRD-006 | PROD | FRM | Phase 1 | Inspection | Record actual count only (no pass/fail) | NOT RUN |
| TST-059 | REQ-PRD-007 | PROD | FRM | Phase 1 | Inspection | Separate commercial sheet <= PKR 50,000 | NOT RUN |
| TST-060 | REQ-FAB-001 | FAB | FRM | Phase 1 | Inspection | First-article record only (non-blocking); working K=0.42 | NOT RUN |
| TST-061 | REQ-ZAX-005 | OWN-Z | ZAX | Phase 1 | Test | Rated for axial bed + radial belt load; KFL08 availability TBD (CAD ZAX phase) | NOT RUN |
| TST-062 | REQ-ZAX-006 | OWN-Z | ZAX | Phase 1 | Analysis | Wrap angle & teeth-in-mesh computed on all 4 Z pulleys; min limit TBD (CAD ZAX skeleton) | NOT RUN |
| TST-063 | REQ-ZAX-007 | OWN-Z | ZAX | Phase 1 | Test | Record bed drop speed/distance, Z unpowered; pass limit TBD (Phase 1 prototype test) | NOT RUN |
| TST-064 | REQ-FW-004 | OWN-Z | FW | Phase 1 | Demonstration | DISABLE_INACTIVE_Z false (Z energized while idle) | NOT RUN |
| TST-065 | REQ-ZAX-008 | D12 | ZAX | Phase 1 | Inspection | All 3 T8 nut mounts float in XY / rigid in Z; T8 screw tops free (unconstrained) | NOT RUN |
| TST-066 | REQ-XYG-007 | D08;D17 | XYG | Phase 1 | Analysis | `scripts/19_check_belt_tangency.py` PASS (span dist = pitch/eff R +/-0.10 mm, toothed-side on all 20T pulleys, 0 link/rect belt bodies); belt-to-edge clearance >= 1.5 mm & 0 interference w/ belt solids across full X/Y travel | PASS (CAD) |
| TST-067 | REQ-XYG-008 | OWN-R10 | XYG | Phase 1 | Analysis | `scripts/19_check_belt_tangency.py` verifies XY 20T drive pulleys >= 5.0 teeth in mesh (>= 90 deg; actual 5.15T / 92.66 deg) at tension >= T_target and Z 20T pulleys >= 6.0 teeth in mesh (>= 108 deg; actual 6.82–8.35T) | PASS (CAD) |
