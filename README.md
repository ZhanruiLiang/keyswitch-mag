# MX Keyswitch Magazine — Acrylic Side Panel Edition (`keyswitch-mag.sc`)

A parametric, support-free FDM 3D-printable magazine container for Cherry MX–style mechanical keyswitches, featuring a clear acrylic `-Y` side panel, a 60° outward-angled press-to-unlock display keyswitch, and a single slide-stop lid that locks both the magazine and the acrylic sheet in place with no glue.

## Design Files
* `keyswitch-mag.sc`: SolidCraft parametric CAD design containing:
  * `Case` (`Container`): Printable magazine body with top-loaded `-Y` acrylic channel, 60° tilted MX switch mounting bay, lid rail grooves, and `+X` front label recess.
  * `Lid` (`Lid`): Single press-to-unlock slide-stop lid with symmetric 45°-beveled grip grooves, `-X` locking tongue, and underside stop bump tuned for the 60° switch.
  * `Acrylic Panel` (`AcrylicPanel`): Translucent reference model of the 2 mm acrylic sheet (default `4 × 6 in` portrait).
  * `MX_Switch`: Imported Cherry MX switch reference model (`switch.step`), positioned at 60° above horizontal.
* `export_3mf.py`: Batch-exports ready-to-slice 3MF plates (`Container` upright + `Lid` upside-down) for all configurations.

## Configurations
| Config | Acrylic Sheet (`X × Z`) | Outer Size (`X × Y × Z`) | Approx. Capacity |
|---|---|---|---|
| `4x6-portrait` (default) | `4 × 6 in` (`101.6 × 152.4 mm`) | `124.0 × 28.8 × 156.2 mm` | ~45 switches |
| `6x4-landscape` | `6 × 4 in` (`152.4 × 101.6 mm`) | `174.8 × 28.8 × 105.4 mm` | ~50 switches |
| `5x7-portrait` | `5 × 7 in` (`127.0 × 177.8 mm`) | `149.4 × 28.8 × 181.6 mm` | ~65 switches |
| `4x4-square` | `4 × 4 in` (`101.6 × 101.6 mm`) | `124.0 × 28.8 × 105.4 mm` | ~30 switches |

## Key Parameters
* `acrylic_width`: Acrylic sheet width along X (default: `4 in` / `101.6 mm`).
* `acrylic_height`: Acrylic sheet height along Z (default: `6 in` / `152.4 mm`).
* `acrylic_thickness`: Acrylic sheet thickness along Y (default: `2 mm`).
* `acrylic_clearance`: Per-side slide-in clearance for the acrylic channel (default: `0.2 mm`, giving a `2.4 mm` slot).
* `acrylic_lip`: Front (`-Y`) and back (`+Y`) retaining lip thickness around the acrylic groove (default: `1.2 mm`).
* `acrylic_groove_depth`: Overlap depth of the acrylic sheet into the `-X`, `+X`, and bottom walls (default: `3 mm`).
* `wall`: Outer wall thickness for FDM printing (default: `2 mm`).
* `inner_width`: Internal switch cavity width (default: `22 mm`).
* `switch_angle`: Angle of the MX switch stem above horizontal (default: `60 deg`, tilted `30 deg` outward toward `+X`).
* `stop_bump_height` / `stop_bump_width` / `stop_bump_length` / `stop_bump_ramp_run`: Underside lid stop bump geometry (`2.9 × 10 × 12 mm`, `3.5 mm` camming ramp).

## Key Features
* **Top-Loaded Acrylic Side Panel (`-Y` side only)**:
  * A standard `4 × 6 in × 2 mm` acrylic sheet drops straight down from the top into a 3-sided U-channel (`-X`, `+X`, and bottom walls) with `3 mm` edge engagement and `0.2 mm` per-side clearance.
  * When `Lid` is slid shut, `LidTopPlate` (`Z = height - 1.5 .. height`) sits `0.3 mm` above the top edge of the acrylic sheet, retaining it without glue or fasteners.
* **60° Outward-Angled MX Switch Lock (Symmetric Front Bay)**:
  * The switch bay extends `18 mm` forward (`+X`) past the acrylic panel's `+X` retaining pillar (`acrylic_end_x`), with the front `+X` wall following forward and symmetric `4 mm` front corners.
  * The integrated `1.5 mm` MX switch mounting plate (`14 × 14 mm` cutout) is centered on `outer_width / 2` and tilted `30°` from horizontal so the switch stem points `60°` above horizontal.
  * `DisplayOpening` cuts symmetrically all the way through `-Y` to `+Y` down to the `30°` switch deck while leaving the acrylic panel channel untouched behind it.
* **Single Press-to-Unlock Slide-Stop Lid (`Lid`)**:
  * Rides in chamfered `+Y` and `-Y` rail grooves plus a `-X` end-wall locking tongue groove (with rails stopping cleanly before the open switch bay).
  * Front (`+X`) end bends downward at `30°` (`90° - switch_angle`) with a `1.5 mm` bend fillet to follow the switch angle and frame the 60° switch stem cleanly.
  * `LidStopBump` engages the unpressed 60° switch stem by `0.92 mm` vertically while clearing the switch top housing by `0.66 mm` and the pressed stem by `2.54 mm`.

## FDM 3D Printability (Support-Free, PLA)
* **`Container`**: Print upright (`Z = 0` on bed). The `-Y` acrylic window is open at the top, all lid rail grooves have `0.6 mm` 45° top chamfers, and the `+X` label recess has a `0.55 mm` 45° top chamfer.
* **`Lid`**: Print upside-down (`Z = height` flat on bed). Both rails, the `-X` locking tongue, and the ramped stop bump print cleanly with zero supports.
