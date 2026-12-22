# MX Keyswitch Magazine (`keyswitch-mag.sc`)

A parametric, support-free FDM 3D-printable magazine container for Cherry MX–style mechanical keyswitches, featuring a sliding lid locked by a press-to-unlock display keyswitch.

## Design Files
* `keyswitch-mag.sc`: SolidCraft parametric CAD design containing `Container`, two alternative lid designs (`Lid` simple stop-bump lid, and `Lid_SideGrip` + `GrabHandle` print-in-place dual-side-grip lid), plus the imported `MX_Switch` reference.
* `switch.step`: Imported Cherry MX switch STEP reference model.

## Key Parameters
* `capacity`: Target number of switches to hold (`20`, `50`, `100`, `120`; current: `20`).
* `bottom_row_size`: Number of switches along the bottom row (current: `5`).
* `corner_radius`: Fillet radius for the container's vertical corners (current: `4 mm`; inner cavity rounds follow `corner_radius - wall`, bottom perimeter rounds `2 mm`).
* `wall` (`wall_thickness`): Container wall thickness for FDM printing (current: `2 mm`).
* `inner_width`: Inner cavity width sized for a single row of MX switches with headroom (current: `22 mm`).
* `inner_length`: Derived from `bottom_row_size * 18` (`90 mm`).
* `height`: Inferred from `wall + (capacity / bottom_row_size) * 15.5 mm + 12 mm` (`76 mm`).
* `sw_x`: Derived MX switch center X (`inner_length + wall - 7.95 mm`, `84.05 mm`), keeping `0.13 mm` clearance from the `+X` inner wall.
* `sw_y`: Derived MX switch center Y (`wall + inner_width / 2`, `13 mm`).
* `sw_plate_z`: Derived top Z of the `1.5 mm` MX switch mounting plate (`height - 11.95 mm`, `64.05 mm`).
* `stop_bump_height`: Protrusion of the lid underside stop bump below `LidTopPlate` (current: `2.5 mm`).
* `stop_bump_width`: Width (Y) of the lid underside stop bump (current: `7.0 mm`).
* `stop_bump_length`: Base length (X) of the lid underside stop bump (current: `5.2 mm`).
* `stop_bump_ramp_run`: Horizontal run (X) of each symmetric stop bump ramp (current: `1.8 mm`, giving `~53.7°` ramps).

## Key Features
* **Container Body (`Container`)**:
  * Narrow rectangular prism with rounded vertical corners (`corner_radius`) and `2 mm` bottom perimeter rounds, with full-height side walls framing the switch bay.
  * Integrated `1.5 mm` MX switch mounting plate (`14 × 14 mm` cutout) near the `+X` end with a simple right-angled, full-width open corner cutout (`DisplayOpening`, `x = sw_x - 2.4 mm .. +X`, `z = sw_plate_z .. height`), exposing the MX switch from the front, top, and both sides while keeping the lid rails fully supported.
  * Recessed `14 × 50 mm` vertical label pocket (`0.6 mm` deep) on the `+X` front face beneath the switch deck with a `0.55 mm` 45° top overhang chamfer, plus a parametric engraved `capacity` number below the label.
  * Sliding rail grooves with `0.6 mm` 45° print chamfers along the top inner walls.
* **Press-to-Unlock Sliding Lid (`Lid`)**:
  * The MX switch stays permanently snapped into `Container` and exposed at the `+X` end for direct finger press.
  * `LidTopPlate` (`1.5 mm` thick, `Z = height - 1.5 .. height`) stops at `sw_x - 2.6 mm` (`0.35 mm` behind the unpressed MX switch stem cross) and clears the unpressed switch stem top by `0.52 mm`, with symmetric arrays of 5 transverse `45°`-beveled capsule grip grooves (`inner_width - 7.0 mm × 1.6 mm × 0.55 mm` deep, `3.0 mm` pitch) at both ends.
  * Two separate side rails (`LidRails` and `LidRailPosY`, `2.25 mm` wide at `Z = height - 3.0 .. height - 1.5`) ride in the container's rail grooves while keeping `2.51 mm` Y-clearance per side from the switch housing.
  * A simple ramped stop bump (`LidStopBump` + `LidStopBumpRamps`) centered on the underside of `LidTopPlate` protrudes `2.5 mm` down to `Z = height - 4.0 mm` (`1.98 mm` vertical engagement with the unpressed switch stem, `1.64 mm` vertical clearance above the switch housing). High `53.7°` ramps (`2.45 mm` rise over `1.8 mm` run on both `-X` and `+X` sides, `1.6 mm` flat crest) lock firmly against accidental opening while smoothly camming over the switch stem when sliding the lid shut.

## FDM 3D Printability (Support-Free, PLA)
* **`Container`**: Print upright (`Z = 0` on bed). Underside of the MX switch socket uses parametric `(inner_width - 14 mm) / 2 - 0.05 mm` side-ledge chamfers plus symmetric 45° bridge ramps on both `-X` and `+X` bars to keep bridges `≤ 8 mm` (`≥ 6 mm` preserved for the switch snap-in notches).
* **`Lid`**: Print upside-down (`Z = height` flat on bed). Both side rails have `0.6 mm` 45° print chamfers along their outer steps, and the stop bump's ramped sides slope inward upward from the lid underside (zero overhang).
