"""Read the saved YOLOv9s validation outputs without executing notebook code."""

from __future__ import annotations

import argparse
import json
import re
from decimal import Decimal
from pathlib import Path


NOTEBOOK = (
    Path(__file__).resolve().parents[1]
    / "Group5_Notebook_IPYNB"
    / "Group5_Notebook02_ContinuationTraining.ipynb"
)
METRICS = ("precision", "recall", "mAP50", "mAP50-95")


def extract(notebook):
    """Keep the epoch summary and the separate best.pt validation distinct."""
    outputs = []
    for cell in notebook["cells"]:
        for output in cell.get("outputs", []):
            text = output.get("text", output.get("data", {}).get("text/plain", []))
            outputs.append("".join(text))
    lines = "\n".join(outputs)
    rows = re.findall(
        r"(?m)^[ \t]*\d+\s+Best by mAP50-95\s+(\d+)((?:[ \t]+\d+\.\d+){4})[ \t]*$",
        lines,
    )
    if len(rows) != 1:
        raise ValueError("Expected one best-epoch row in the continuation notebook.")
    epoch, scores = rows[0]
    # Only the printed validation summary is parsed. No notebook code is run.
    validations = re.findall(r"(?m)^results_dict: (\{.*\})$", lines)
    counts = re.findall(r"(?m)^nt_per_class: array\(\[(\d+)\]\)\s+nt_per_image: array\(\[(\d+)\]\)", lines)
    if len(validations) != 1 or len(counts) != 1 or "names: {0: 'license_plate'}" not in lines:
        raise ValueError("Expected one single-class validation of the continued detector.")
    instances, images = counts[0]
    values = dict(re.findall(r"'metrics/([\w-]+)\(B\)': ([0-9.]+)", validations[0]))
    if set(values) != set(METRICS):
        raise ValueError("The saved detector metric names have changed.")
    return {
        "epoch": int(epoch),
        "images": int(images),
        "instances": int(instances),
        "epoch_summary": dict(zip(METRICS, scores.split())),
        "best_pt_validation": {key: values[key] for key in METRICS},
    }


def verify(record):
    """Check the rounded values reported in the README for each recorded run."""
    if (record["epoch"], record["images"], record["instances"]) != (25, 9463, 13712):
        raise ValueError("Epoch or validation counts differ from the documented run.")
    for run, expected in (
        ("epoch_summary", ("0.99448", "0.99373", "0.99450", "0.77006")),
        ("best_pt_validation", ("0.99433", "0.99358", "0.99449", "0.77010")),
    ):
        for name, reference in zip(METRICS, expected):
            value = Decimal(record[run][name])
            if not value.is_finite() or format(value, ".5f") != reference:
                raise ValueError(f"{run} {name} differs from the recorded result.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("notebook", nargs="?", type=Path, default=NOTEBOOK)
    args = parser.parse_args()
    try:
        results = extract(json.loads(args.notebook.read_text(encoding="utf-8-sig")))
        verify(results)
    except (ValueError, OSError, KeyError, TypeError, ArithmeticError) as error:
        parser.error(str(error))
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
