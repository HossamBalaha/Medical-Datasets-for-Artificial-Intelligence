### 🧠 RHUH-GBM

**Study**: Cepeda, et al. (2023). The Río Hortega University Hospital Glioblastoma Dataset (RHUH-GBM). Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                   |
|-------------------------|-----------------------------------------------------------|
| **📛 Title**            | RHUH-GBM                                                  |
| **🔗 Source**           | https://www.cancerimagingarchive.net/collection/rhuh-gbm/ |
| **🧠 Target Organ**     | Brain (Brain)                                             |
| **📅 Last Accessed**    | December 31, 2026                                         |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Glioblastoma sub-regions)                |
| **📐 Image Size**       | ❓ Not specified in the source record                     |
| **📁 Data Format**      | NIfTI compressed volumes (.nii.gz)                        |
| **👥 Demographics**     | ❓ Not specified in the source record                     |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                     |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 120                                   |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI)      |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of brain.
- **Target Structures**: 3 label(s) in the source record (Brain)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2023.
- ✅ Carries voxel-level annotations for brain, assembled for segmentation research.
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
@article{cepeda2023rio,
title={The R{\'\i}o Hortega University Hospital Glioblastoma dataset: A comprehensive collection of preoperative, early postoperative and recurrence MRI scans (RHUH-GBM)},
author={Cepeda, Santiago and Garc{\'\i}a-Garc{\'\i}a, Sergio and Arrese, Ignacio and Herrero, Francisco and Escudero, Trinidad and Zamora, Tom{\'a}s and Sarabia, Rosario},
journal={Data in Brief},
volume={50},
pages={109617},
year={2023},
publisher={Elsevier}
}
```

---
