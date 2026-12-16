
from pathlib import Path
import json
from ultralytics import YOLO

# =====================================
# 1. Project paths
# =====================================

ROOT = Path(__file__).resolve().parents[3]

# Model trained by Person 2
MODEL_PATH = (
    ROOT / "members/person_2_model_training/weights/best.pt"
)

# Dataset
DATA_YAML = (
    ROOT / "data/processed/YOLO_Dataset_4Classes_Provisional/data.yaml"
)

# Person 3 owns evaluation outputs
PERSON3_DIR = ROOT / "members/person_3_evaluation_interface"
RESULTS_DIR = PERSON3_DIR / "outputs"
EVALUATION_DIR = RESULTS_DIR / "evaluation"

# =====================================
# 2. Verify files
# =====================================

if not MODEL_PATH.exists():
    raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

if not DATA_YAML.exists():
    raise FileNotFoundError(f"Dataset YAML not found: {DATA_YAML}")

RESULTS_DIR.mkdir(parents=True, exist_ok=True)

# =====================================
# 3. Load trained model
# =====================================

print("Loading YOLO11n model...")
model = YOLO(str(MODEL_PATH))

# =====================================
# 4. Run validation
# =====================================

print("Starting model evaluation...")

metrics = model.val(
    data=str(DATA_YAML),
    split="val",
    imgsz=640,
    batch=16,
    conf=0.001,
    iou=0.6,
    plots=True,
    project=str(RESULTS_DIR),
    name="evaluation",
    exist_ok=True
)

# =====================================
# 5. Global metrics
# =====================================

results = {
    "model": "YOLO11n",
    "dataset": "YOLO_Dataset_4Classes_Provisional",
    "split": "validation",
    "images": 512,
    "Precision": float(metrics.box.mp),
    "Recall": float(metrics.box.mr),
    "mAP50": float(metrics.box.map50),
    "mAP50-95": float(metrics.box.map)
}

print("\n========== PERSON 3 EVALUATION ==========")

for name, value in results.items():
    if isinstance(value, float):
        print(f"{name}: {value:.4f} ({value * 100:.2f}%)")
    else:
        print(f"{name}: {value}")

# =====================================
# 6. Save JSON report
# =====================================

output_file = RESULTS_DIR / "evaluation_metrics.json"

with open(output_file, "w", encoding="utf-8") as file:
    json.dump(results, file, indent=4)

print("\nMetrics saved:", output_file)
print("Plots saved:", EVALUATION_DIR)
print("Person 3 evaluation completed!")
