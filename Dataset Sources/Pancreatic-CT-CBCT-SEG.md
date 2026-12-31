### 🩺 Pancreatic-CT-CBCT-SEG

**Study**: Han, et al. (2021). Deep-learning-based image registration and automatic segmentation of organs-at-risk in
cone-beam CT scans from high-dose radiation treatment of pancreatic cancer. Medical physics.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                |
|-------------------------|----------------------------------------|
| **📛 Title**            | Pancreatic-CT-CBCT-SEG                 |
| **🔗 Source**           | https://doi.org/10.7937/TCIA.ESHQ-4D90 |
| **🩺 Target Organ**     | Gastrointestinal Tract (Pancreas)      |
| **📅 Last Accessed**    | December 18, 2026                      |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Organ at risk)        |
| **📐 Image Size**       | ❓ Not specified in the source record  |
| **📁 Data Format**      | ❓ Not specified in the source record  |
| **👥 Demographics**     | ❓ Not specified in the source record  |
| **🔄 Train/Test Split** | ❓ Not specified in the source record  |

#### 📊 Dataset Composition

| Category                | Details                  |
|-------------------------|--------------------------|
| **🖼️ Total Images**     | 40                       |
| **🏥 Imaging Modality** | Computed Tomography (CT) |
| **🔐 License**          | CC BY 4.0                |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of organ at risk.
- **Target Structures**: 3 label(s) in the source record (Organ at risk).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for organ at risk, built for segmentation research.
- 📅 The source record dates the collection to 2022.
- 🔐 License: CC BY 4.0.

#### ⚠️ Usage Considerations

| Aspect                | Recommendation                                                                                                                                                                      |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Structure Balance** | The target structures differ in size and prevalence; report per-structure Dice and surface distances, not only the case-level mean.                                                 |
| **Split Discipline**  | Follow the publisher's official train/validation/test split when one ships with the data; for challenge collections, keep the held-out set untouched for leaderboard comparability. |

#### 💡 Suggested Preprocessing Pipeline

1. **Preserve the Metadata**: Load the images with the publisher's reference reader and keep the original spacing,
   orientation, and label definitions.
2. **Normalize per Modality**: Apply the modality's standard intensity scheme (windowing for CT, per-volume z-scoring
   for MRI, stain normalization for histology).
3. **Resample and Patch**: Resample to the model's working resolution, pad or crop to a coherent patch grid, and keep
   the original resolution for final metric computation.
4. **Validate the Labels**: Reconcile the label set against the source record before training; unexpected label values
   usually indicate a silent reader or encoding mismatch.

#### 📚 Citation

```bibtex
@article{han2021deep,
title={Deep-learning-based image registration and automatic segmentation of organs-at-risk in cone-beam CT scans from high-dose radiation treatment of pancreatic cancer},
author={Han, Xu and Hong, Jun and Reyngold, Marsha and Crane, Christopher and Cuaron, John and Hajj, Carla and Mann, Justin and Zinovoy, Melissa and Greer, Hastings and Yorke, Ellen and others},
journal={Medical physics},
volume={48},
number={6},
pages={3084--3095},
year={2021}
}
```

---
