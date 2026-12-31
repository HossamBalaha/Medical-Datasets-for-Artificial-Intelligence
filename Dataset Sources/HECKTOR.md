### 🗣️ HECKTOR

**Study**: Andrearczyk, et al. (2023). Overview of the HECKTOR Challenge at MICCAI 2022: Automatic Segmentation of Head
and Neck Primary Tumor and Lymph Nodes in PET/CT. Head and Neck Tumor Segmentation and Outcome Prediction (HECKTOR).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                       |
|-------------------------|---------------------------------------------------------------|
| **📛 Title**            | HECKTOR                                                       |
| **🔗 Source**           | https://hecktor.grand-challenge.org/                          |
| **🗣️ Target Organ**     | Head and Neck (Tumor, Lymph Node)                             |
| **📅 Last Accessed**    | December 31, 2026                                             |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Head and neck tumor), 📈 Survival Prediction |
| **📐 Image Size**       | ❓ Not specified in the source record                         |
| **📁 Data Format**      | NIfTI compressed volumes (.nii.gz)                            |
| **👥 Demographics**     | ❓ Not specified in the source record                         |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                         |

| Category                | Details                                       |
|-------------------------|-----------------------------------------------|
| **🖼️ Total Images**     | 882                                           |
| **🏥 Imaging Modality** | Positron Emission Tomography with CT (PET/CT) |
| **🔐 License**          | ❓ Not specified in the source record         |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of tumor, lymph node.
- **Target Structures**: 2 label(s) in the source record (Tumor, Lymph Node)

#### 💡 Usage Notes

- 📅 The source record dates the collection to June 2022.
- ✅ Carries voxel-level annotations for tumor, lymph node, assembled for segmentation research.
- 🔐 License: ❓ Not specified in the source record.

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
@InCollection{Andrearczyk2023,
author    = {Andrearczyk, V. and Oreiller, V. and Hatt, M. and Depeursinge, A.},
title     = {Overview of the HECKTOR Challenge at MICCAI 2022: Automatic Head and Neck Tumor Segmentation and Outcome Prediction in PET/CT},
booktitle = {Head and Neck Tumor Segmentation and Outcome Prediction. HECKTOR 2022. Lecture Notes in Computer Science},
year      = {2023},
volume    = {13626},
publisher = {Springer},
address   = {Cham},
doi       = {https://doi.org/10.1007/978-3-031-27420-6_1},
editor    = {Andrearczyk, V. and Oreiller, V. and Hatt, M. and Depeursinge, A.}
}
```

---
