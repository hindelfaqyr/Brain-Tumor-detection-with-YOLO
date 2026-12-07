# Brain-Tumor-detection-with-YOLO
Brain tumor detection in MRI images using a fine-tuned YOLO model
# Brain Tumor Detection with YOLO
## Team Tasks & Project Progress

### Person 1 – Dataset Preparation
**Tasks:**
- Download and extract the dataset.
- Organize images and labels into Train and Validation.
- Verify image-label correspondence.
- Analyze class distribution and class mapping.
- Detect missing labels, orphan labels, and empty annotations.
- Analyze class mismatches and multi-class annotations.
- Prepare the YOLO dataset and `data.yaml`.
- Generate dataset audit reports.

**Status:**
- [x] Dataset extracted and organized.
- [x] Train/Validation structure prepared.
- [x] Images and labels checked.
- [x] Class distribution and mapping analyzed.
- [x] Dataset audit reports generated.
- [x] Provisional 4-class YOLO dataset prepared.
- [x] Dataset and reports prepared for the repository.
- [ ] Final validation of annotations with the professor/team.

**Deliverables:** `data/processed/YOLO_Dataset_4Classes_Provisional/` and `members/person_1_dataset_preparation/outputs/`

---

### Person 2 – Model Training
**Tasks:**
- Install and configure YOLO dependencies.
- Load the prepared dataset using `data.yaml`.
- Select and configure the YOLO model.
- Train the model using the training dataset.
- Validate model performance.
- Evaluate Precision, Recall, mAP50 and mAP50-95.
- Save the trained weights (`best.pt`, `last.pt`).
- Generate training curves and evaluation results.

**Status:**
- [ ] Dataset checked and loaded.
- [ ] Training environment configured.
- [ ] YOLO model configured.
- [ ] Model training completed.
- [ ] Model evaluation completed.
- [ ] Best model and results saved.

**Deliverables:** `members/person_2_model_training/`

---

### Person 3 – [Role to Confirm]
**Tasks:** To be confirmed by the team.

**Status:**
- [ ] Tasks and responsibilities confirmed.
- [ ] Assigned work started.
- [ ] Implementation completed.
- [ ] Results documented.

**Deliverables:** `members/person_3/`

---

### Person 4 – [Role to Confirm]
**Tasks:** To be confirmed by the team.

**Status:**
- [ ] Tasks and responsibilities confirmed.
- [ ] Assigned work started.
- [ ] Implementation completed.
- [ ] Results documented.

**Deliverables:** `members/person_4/`

---

## Overall Project Progress

| Component | Status |
|---|---|
| Dataset preparation | Completed – provisional |
| Model training | Pending confirmation |
| Model evaluation | Pending |
| Person 3 contribution | To confirm |
| Person 4 contribution | To confirm |
| Final integration | Pending |

## Important Notes
- The current dataset uses a provisional 4-class configuration: Glioma, Meningioma, No Tumor and Pituitary.
- The dataset annotations must receive final validation before considering the training configuration definitive.
- Each member should save their code, results, reports and documentation in their own folder.
- Update this README whenever a task is completed.