#!/usr/bin/env python3
"""Batch-export printable 3MF plates for all configuration rows in keyswitch-mag.sc.

Exports one ready-to-slice 3MF file per configuration row into ./exports (by default):
  - <config>.3mf : case (upright) + lid (upside-down beside case) + panel-bar (upright beside lid)

Non-printed hardware (AcrylicPanel and MX_Switch) is excluded from the 3MF plates.

Usage:
  python export_3mf.py
  python export_3mf.py --quality finest --out-dir dist
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DEFAULT_DESIGN = ROOT / "keyswitch-mag.sc"
DEFAULT_OUT_DIR = ROOT / "exports"
PLATE_GAP_MM = 10.0


def find_cli(explicit: str | None) -> str:
    if explicit:
        return explicit
    found = shutil.which("solidcraft-cli")
    if found:
        return found
    for candidate in (
        Path(r"E:\SolidCraft\solidcraft-cli.exe"),
        Path(r"C:\Program Files\SolidCraft\solidcraft-cli.exe"),
    ):
        if candidate.is_file():
            return str(candidate)
    sys.exit("Error: solidcraft-cli not found on PATH. Pass --cli <path>.")


def run_cli(cli: str, design: Path, commands: list[dict]) -> dict:
    payload = json.dumps({"commands": commands})
    proc = subprocess.run(
        [cli, "run", "-", "--in", str(design), "--results", "--quiet"],
        input=payload,
        text=True,
        capture_output=True,
        check=False,
    )
    if proc.returncode != 0:
        sys.stderr.write(proc.stderr or proc.stdout)
        sys.exit(f"solidcraft-cli failed (exit {proc.returncode})")
    return json.loads(proc.stdout)


def get_config_rows(cli: str, design: Path) -> list[str]:
    res = run_cli(cli, design, [{"command": "config.table", "params": {}}])
    results = res["results"] if isinstance(res, dict) else res
    table = results[0]
    if "result" in table and isinstance(table["result"], dict):
        table = table["result"]
    rows = [row["name"] for row in table.get("rows", [])]
    if not rows:
        sys.exit("Error: no configuration rows found in design.")
    return rows


def layout_and_rename_plate(
    path: Path,
    name_map: dict[str, str],
    gap_mm: float = PLATE_GAP_MM,
) -> None:
    """Place Container upright on Z = 0, flip Lid upside-down onto Z = 0 beside
    Container, place PanelTopBar upright on Z = 0 beside Lid, and apply clean
    slicer-facing object names."""
    ns = "http://schemas.microsoft.com/3dmanufacturing/core/2015/02"
    ET.register_namespace("", ns)

    with zipfile.ZipFile(path, "r") as zin:
        entries = {name: zin.read(name) for name in zin.namelist()}

    model_key = next((k for k in entries if k.lower().endswith(".model")), None)
    if not model_key:
        return

    root = ET.fromstring(entries[model_key])
    objs = root.findall(f".//{{{ns}}}resources/{{{ns}}}object")

    container_y_max = 0.0
    lid_vertices: list[ET.Element] = []
    bar_vertices: list[ET.Element] = []

    for obj in objs:
        raw_name = obj.attrib.get("name", "")
        vs = obj.findall(f".//{{{ns}}}vertex")
        if vs:
            if raw_name == "Container":
                container_y_max = max(float(v.attrib["y"]) for v in vs)
                container_z_min = min(float(v.attrib["z"]) for v in vs)
                if abs(container_z_min) > 1e-6:
                    for v in vs:
                        v.attrib["z"] = f"{(float(v.attrib['z']) - container_z_min):.6f}"
            elif raw_name == "Lid":
                lid_vertices.extend(vs)
            elif raw_name == "PanelTopBar":
                bar_vertices.extend(vs)
            if raw_name in name_map:
                obj.attrib["name"] = name_map[raw_name]

    next_y = container_y_max + gap_mm

    if lid_vertices:
        ys = [float(v.attrib["y"]) for v in lid_vertices]
        zs = [float(v.attrib["z"]) for v in lid_vertices]
        y_mid = (min(ys) + max(ys)) / 2.0
        z_max = max(zs)
        y_shift = next_y - min(ys)
        for v in lid_vertices:
            y = float(v.attrib["y"])
            z = float(v.attrib["z"])
            v.attrib["y"] = f"{(2.0 * y_mid - y + y_shift):.6f}"
            v.attrib["z"] = f"{(z_max - z):.6f}"
        next_y = next_y + (max(ys) - min(ys)) + gap_mm

    if bar_vertices:
        ys = [float(v.attrib["y"]) for v in bar_vertices]
        zs = [float(v.attrib["z"]) for v in bar_vertices]
        y_shift = next_y - min(ys)
        z_min = min(zs)
        for v in bar_vertices:
            v.attrib["y"] = f"{(float(v.attrib['y']) + y_shift):.6f}"
            v.attrib["z"] = f"{(float(v.attrib['z']) - z_min):.6f}"

    entries[model_key] = ET.tostring(root, encoding="utf-8", xml_declaration=True)
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as zout:
        for name, data in entries.items():
            zout.writestr(name, data)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Batch-export printable 3MF plates for all acrylic-panel configs."
    )
    parser.add_argument("--design", type=Path, default=DEFAULT_DESIGN)
    parser.add_argument("--out-dir", type=Path, default=DEFAULT_OUT_DIR)
    parser.add_argument(
        "--quality",
        choices=("standard", "fine", "finest"),
        default="fine",
        help="Mesh tessellation quality (default: fine)",
    )
    parser.add_argument("--cli", default=None, help="Path to solidcraft-cli")
    args = parser.parse_args()

    cli = find_cli(args.cli)
    design = args.design.resolve()
    out_dir = args.out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    rows = get_config_rows(cli, design)
    print(f"Found {len(rows)} configurations: {', '.join(rows)}")

    commands: list[dict] = []
    exported_files: list[Path] = []

    for row in rows:
        plate_path = out_dir / f"{row}.3mf"
        commands.append({"command": "config.activate", "params": {"row": row}})
        commands.append(
            {
                "command": "file.save_mesh",
                "params": {
                    "path": str(plate_path),
                    "format": "3mf",
                    "bodies": ["Container", "Lid", "PanelTopBar"],
                    "objects": "body",
                    "quality": args.quality,
                    "lay_on_print_faces": False,
                },
            }
        )
        exported_files.append(plate_path)

    print(f"Exporting {len(exported_files)} 3MF files (quality={args.quality})...")
    run_cli(cli, design, commands)

    for p in exported_files:
        layout_and_rename_plate(
            p,
            name_map={"Container": "case", "Lid": "lid", "PanelTopBar": "panel-bar"},
        )

    print(f"\nExported {len(exported_files)} files to {out_dir}:")
    for p in sorted(exported_files):
        size_kb = p.stat().st_size / 1024.0
        print(f"  {p.name:<28} {size_kb:7.1f} KB")


if __name__ == "__main__":
    main()
