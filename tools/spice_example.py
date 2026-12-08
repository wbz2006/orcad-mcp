"""Prepare and run the checked-in example netlists with the local PSpice engine."""

import argparse
from pathlib import Path
import shutil
import subprocess

from paths import ORCAD_DIR


def run_example(source: Path, default_output: str) -> int:
    parser = argparse.ArgumentParser(description=f"Run the {source.parent.name} PSpice example")
    parser.add_argument("--output-dir", type=Path, default=Path(default_output))
    parser.add_argument("--pspice", type=Path,
                        default=Path(ORCAD_DIR) / "tools" / "pspice" / "psp_cmd.exe")
    parser.add_argument("--prepare-only", action="store_true", help="Copy inputs without running PSpice")
    args = parser.parse_args()
    destination = args.output_dir.resolve()
    if destination == source.resolve():
        parser.error("--output-dir must differ from the checked-in netlist directory")
    if not args.prepare_only and not args.pspice.is_file():
        parser.error("PSpice engine not found; set ORCAD_DIR or pass --pspice")
    engine = args.pspice.resolve()
    destination.mkdir(parents=True, exist_ok=True)
    for template in sorted(source.iterdir()):
        shutil.copyfile(template, destination / template.name)
    print(f"Inputs: {destination}")
    if args.prepare_only:
        return 0
    for template in sorted(source.glob("*.cir")):
        netlist = destination / template.name
        result = subprocess.run([str(engine), "-r", netlist.name], cwd=destination, check=False)
        if result.returncode:
            print(f"PSpice failed: {netlist}. For PSpice 16.6, use an ASCII output path without spaces.")
            return result.returncode
        report = destination / f"{netlist.stem}.out"
        output = report.read_text(encoding="latin-1")
        if "JOB CONCLUDED" not in output or "ERROR" in output:
            print(f"Simulation failed; inspect {report}")
            return 1
        print(f"Completed: {report.name}")
    return 0
