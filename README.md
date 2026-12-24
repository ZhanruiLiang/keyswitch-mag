# MX Keyswitch Magazine — Acrylic Side Panel Edition (`keyswitch-mag.sc`)

A parametric, support-free FDM 3D-printable magazine container for Cherry MX–style mechanical keyswitches, featuring a clear `-Y` acrylic side panel secured by a top-loaded dovetail tie bar, a 60° outward-angled press-to-unlock display keyswitch, and a single slide-stop lid with a 30° bent nose.

## Design Files
* `keyswitch-mag.sc`: SolidCraft parametric CAD design containing:
  * `Case` (`Container`): Printable magazine body with top-loaded `-Y` acrylic channel and rounded view window, internal vertical dovetail bosses, symmetric 60° tilted MX switch bay, lid rail grooves, `+X` front label recess, and parametric engraved capacity.
  * `Panel Bar` (`PanelTopBar`): Top-loaded press-fit tie bar with inward vertical dovetail tongues that pull the `-X` and `+X` opening walls together, close the top of the acrylic slot, and provide the full-length `-Y` lid rail groove.
  * `Lid` (`Lid`): Single press-to-unlock slide-stop lid with symmetric full-length `-Y`/`+Y` rails, `-X` locking tongue, 45°-beveled grip grooves, 4 rounded corners, and a prominent 30° bent nose framing the 60° switch.
  * `Acrylic Panel` (`AcrylicPanel`): Translucent reference model of the 2 mm acrylic sheet (default `4 × 6 in` portrait).
  * `MX_Switch`: Imported Cherry MX switch reference model (`switch.step`), positioned at 60° above horizontal.
* `export_3mf.py`: Batch-exports ready-to-slice 3MF plates (`Container` upright + `Lid` upside-down + `PanelTopBar` upright) for all configurations.

## Configurations
| Config | Acrylic Sheet (`X × Z`) | Outer Size (`X × Y × Z`) | Est. Capacity |
|---|---|---|---|
| `4x6-portrait` (default) | `4 × 6 in` (`101.6 × 152.4 mm`) | `140.0 × 28.8 × 162.4 mm` | `70` switches |
| `6x4-landscape` | `6 × 4 in` (`152.4 × 101.6 mm`) | `190.8 × 28.8 × 111.6 mm` | `65` switches |
| `5x7-portrait` | `5 × 7 in` (`127.0 × 177.8 mm`) | `165.4 × 28.8 × 187.8 mm` | `100` switches |
| `6x8-portrait` | `6 × 8 in` (`152.4 × 203.2 mm`) | `190.8 × 28.8 × 213.2 mm` | `130` switches |

## Key Parameters
* `acrylic_width`: Acrylic sheet width along X (default: `4 in` / `101.6 mm`).
* `acrylic_height`: Acrylic sheet height along Z (default: `6 in` / `152.4 mm`).
* `acrylic_thickness`: Acrylic sheet thickness along Y (default: `2 mm`).
* `acrylic_clearance`: Per-side slide-in clearance for the acrylic channel (default: `0.2 mm`, giving a `2.4 mm` slot).
* `acrylic_lip`: Front (`-Y`) and back (`+Y`) retaining lip thickness around the acrylic groove (default: `1.2 mm`).
* `acrylic_groove_depth`: Overlap depth of the acrylic sheet into the `-X`, `+X`, and bottom walls (default: `3 mm`).
* `neg_x_ext`: Extra internal cavity extension on the `-X` side of the acrylic panel (default: `10 mm`, bringing `4x6-portrait` to `70` switches).
* `bar_height`: Height of `PanelTopBar` above the acrylic sheet (default: `8 mm`).
* `wall`: Outer wall thickness for FDM printing (default: `2 mm`).
* `inner_width`: Internal switch cavity width (default: `22 mm`).
* `switch_angle`: Angle of the MX switch stem above horizontal (default: `60 deg`, tilted `30 deg` outward toward `+X`).
* `capacity`: Automatically estimated from inner dimensions as `floor(((outer_length - 2 * wall) * (height - wall - 14 mm)) / (18 mm * 15.5 mm * 5)) * 5` and engraved on the `+X` front face.

## Key Features
* **Top-Loaded Acrylic Side Panel & Dovetail Tie Bar (`PanelTopBar`)**:
  * A standard `2 mm` acrylic sheet drops straight down from the top into the 3-sided `-Y` U-channel (`3 mm` edge overlap, `4 mm` rounded bottom window corners).
  * `PanelTopBar` (`7.8 mm` tall) drops straight in on top of the acrylic sheet, locking into two internal vertical dovetail bosses (`DovetailBossNegX`/`PosX`, shifted inward in `+Y` below the lid rail with `0.05 mm` snug press-fit clearance) that mechanically tie the `-X` and `+X` sides of the opening together while providing the full-length chamfered `-Y` lid rail groove.
* **60° Outward-Angled MX Switch Lock (Symmetric Front Bay)**:
  * The switch bay extends `21 mm` forward (`+X`) past the `5 mm` `+X` pillar with symmetric `4 mm` front corners and a centered `14 × 50 mm` recessed label pocket + engraved `capacity`.
  * `DisplayOpening` cuts symmetrically all the way through `-Y` to `+Y` down to the 30° switch mounting deck with `2.5 mm` top-front shoulder rounds (`DisplayOpeningTopRounds`) cut before the lid rail grooves.
* **Single Press-to-Unlock Slide-Stop Lid (`Lid`)**:
  * Rides symmetrically in full-length chamfered `+Y` (`Container`) and `-Y` (`PanelTopBar` + `-X`/`+X` ends) rail grooves plus a `-X` locking tongue groove.
  * Prominent `13.8 mm` long 30° bent nose (`2.5 mm` top bend fillet, 4 rounded corners) frames the 60° switch stem and engages it with `LidStopBump` (`0.92 mm` unpressed engagement, `0.66 mm` clearance above top housing, `2.54 mm` clearance above pressed stem).

## FDM 3D Printability (Support-Free, PLA)
* **`Container`**: Print upright (`Z = 0` on bed). All lid rail grooves have `0.6 mm` 45° top chamfers, the `+X` label recess has a `0.55 mm` 45° top chamfer, and both internal dovetail bosses have 45° underside ramps.
* **`Lid`**: Print upside-down (`Z = height` flat on bed).
* **`PanelTopBar`**: Print upright on its flat bottom (`Z = 0` on bed) so layer lines run continuously along X from dovetail tail to dovetail tail for maximum tensile strength.
