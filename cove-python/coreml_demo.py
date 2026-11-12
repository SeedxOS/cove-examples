# Core ML inference with the built-in `coreml` module and NumPy.
# Pass the path to a .mlpackage, .mlmodel or compiled .mlmodelc model as an argument:
#   python3 coreml_demo.py path/to/Model.mlpackage
# Without a model file, this script inspects the `coreml` module and explains how to run one.
from pathlib import Path
import sys

import coreml
import numpy as np


def run_model(model_path: Path):
    if model_path.suffix in (".mlmodel", ".mlpackage"):
        print(f"Compiling {model_path.name}...")
        compiled = coreml.compile(str(model_path))
    else:
        compiled = str(model_path)

    model = coreml.load(compiled, compute_units="all")
    meta = coreml.metadata(model)
    spec = coreml.describe(model)
    print("Metadata:", meta)
    print("Inputs:", spec.get("inputs"))
    print("Outputs:", spec.get("outputs"))

    inputs = {}
    for entry in spec.get("inputs", []):
        name = entry["name"]
        shape = entry.get("shape") or [1]
        clean_shape = [dim if isinstance(dim, int) and dim > 0 else 1 for dim in shape]
        inputs[name] = np.zeros(clean_shape, dtype=np.float32)

    if inputs:
        result = coreml.predict(model, inputs)
        print("Prediction keys:", list(result.keys()))


if len(sys.argv) > 1:
    target = Path(sys.argv[1])
    if not target.exists():
        sys.exit(f"Model not found: {target}")
    run_model(target)
else:
    available = [name for name in ("compile", "load", "describe", "predict", "batch_predict", "metadata")
                 if hasattr(coreml, name)]
    print("coreml module ready:", ", ".join(available))
    print("To run a model on Apple Neural Engine / GPU / CPU:")
    print("  1. Drop a .mlpackage, .mlmodel or .mlmodelc file into this folder.")
    print("  2. Run: python3 coreml_demo.py YourModel.mlpackage")
