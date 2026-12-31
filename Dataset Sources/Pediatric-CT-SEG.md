### 🫁 Pediatric-CT-SEG

**Study**: Jordan, et al. (2022). Pediatric chest-abdomen-pelvis and abdomen-pelvis CT images with expert organ
contours. Medical physics.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                           |
|-------------------------|---------------------------------------------------|
| **📛 Title**            | Pediatric-CT-SEG                                  |
| **🔗 Source**           | https://doi.org/10.7937/TCIA.X0H0-1706            |
| **🫁 Target Organ**     | Respiratory System (Lungs / Chest)                |
| **📅 Last Accessed**    | December 18, 2026                                 |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Abdomen / Chest / Pelvic organs) |
| **📐 Image Size**       | ❓ Not specified in the source record             |
| **📁 Data Format**      | ❓ Not specified in the source record             |
| **👥 Demographics**     | ❓ Not specified in the source record             |
| **🔄 Train/Test Split** | ❓ Not specified in the source record             |

#### 📊 Dataset Composition

| Category                | Details                  |
|-------------------------|--------------------------|
| **🖼️ Total Images**     | 359                      |
| **🏥 Imaging Modality** | Computed Tomography (CT) |
| **🔐 License**          | CC By 4.0                |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of abdomen, chest, pelvic organs.
- **Target Structures**: 29 label(s) in the source record (Abdomen, Chest, Pelvic organs).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for abdomen, chest, pelvic organs, built for segmentation research.
- 📅 The source record dates the collection to 2022.
- 🔐 License: CC By 4.0.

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
@article{jordan2022pediatric,
title={Pediatric chest-abdomen-pelvis and abdomen-pelvis CT images with expert organ contours},
author={Jordan, Petr and Adamson, Philip M and Bhattbhatt, Vrunda and Beriwal, Surabhi and Shen, Sangyu and Radermecker, Oskar and Bose, Supratik and Strain, Linda S and Offe, Michael and Fraley, David and others},
journal={Medical physics},
volume={49},
number={5},
pages={3523--3528},
year={2022}
}
```

---
