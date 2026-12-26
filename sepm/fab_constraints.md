# Sheet-Metal Fabrication Constraints

Source: Local sheet-metal vendor (confirmed 2026-12-26) + owner baseline updates (2026-12-26). Linked to `REQ-FRM-003a/b/c`, `REQ-ZAX-001a/b`, `REQ-UI-001`.

## Working Parameters

| Parameter | Symbol | Value | Status |
|---|---|---|---|
| Material | — | CRMS, `1.6 mm` (16 ga) | `DOCUMENTED` (vendor) |
| Method | — | 90° air bending | `DOCUMENTED` (vendor) |
| V-die opening | `SHOP_V_OPEN` | `12.0 mm` | `DOCUMENTED` (vendor) |
| Punch tip radius | `SHOP_PUNCH_R` | `1.0–1.5 mm` | `DOCUMENTED` (vendor) |
| Inside bend radius | `SHOP_R_IN` | `2.0 mm` | `DOCUMENTED` (vendor) |
| Minimum flange | `SHOP_MIN_FLANGE` | `10.0 mm` | `DOCUMENTED` (vendor) |
| Minimum hole/slot edge to bend | `SHOP_MIN_HOLE_TO_BEND` | `8.0 mm` | `DOCUMENTED` (vendor) |
| K-factor | `SHOP_K_FACTOR` | **`0.42`** (working value — single parameter) | Working baseline (`INFERRED`; may be tuned after first-article) |

## Working Datum Assumptions
- **`SHOP_MIN_FLANGE` (`10.0 mm`):** Measured from outer mold line (OML) to free cut edge.
- **`SHOP_MIN_HOLE_TO_BEND` (`8.0 mm`):** Measured from nearest hole/slot cut edge to inside bend tangent line on the flat face.
- **Outside setback (`OSSB`) at 90°:** `OSSB = R_in + t = 3.6 mm`.
- **Working bend allowance (`BA`, K = 0.42):** `BA = (π/2) × (2.0 + 0.42 × 1.6) = 4.197 mm`.
- **Working bend deduction (`BD`, K = 0.42):** `BD = 2 × OSSB − BA = 3.003 mm`.
- Keep `SHOP_K_FACTOR = 0.42` as a **single parametric constant** referenced by all SolidCraft sheet-metal parts and flat patterns.

## First-Article Check (Non-Blocking)
When the first printer sheet-metal batch is bent, compare actual bent leg lengths `A`, `B`, flat length `L_flat`, thickness `t`, and included angle `θ` against CAD on one production bend or optional `100×50 mm` coupon:
- `BD_meas = (A + B) − L_flat`
- `BA_meas = 2 × (R_in_meas + t) − BD_meas`
- `K_meas = ((BA_meas / (π/2)) − R_in_meas) / t`
- Record results in `tests/records/TST-060.md` and update `SHOP_K_FACTOR` globally if deviation exceeds `0.3 mm` per bend.
