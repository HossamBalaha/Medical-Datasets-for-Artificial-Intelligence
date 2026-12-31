### 👁️ RITE

**Study**: Hu, et al. (2013). Automated Separation of Binary Overlapping Trees in Low-Resolution Color Retinal Images.
GPA in Ophthalmic Image Analysis (OMIA).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                 |
|-------------------------|---------------------------------------------------------|
| **📛 Title**            | RITE                                                    |
| **🔗 Source**           | https://medicine.uiowa.edu/eye/rite-dataset             |
| **👁️ Target Organ**     | Retina (Eye)                                            |
| **📅 Last Accessed**    | December 31, 2026                                       |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Arterioles and venules)                |
| **📐 Image Size**       | 584 × 565 pixels                                        |
| **📁 Data Format**      | ❓ Not specified in the source record                   |
| **👥 Demographics**     | ❓ Not specified in the source record                   |
| **🔄 Train/Test Split** | ✅ Yes (as recorded in the source: train: 20, test: 20) |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | train: 20, test: 20                   |
| **🏥 Imaging Modality** | Fundus photography                    |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of eye.
- **Target Structures**: 1 label(s) in the source record (Eye)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2013.
- ✅ Carries voxel-level annotations for eye, assembled for segmentation research.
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
@inproceedings{hu2013automated,
title={Automated separation of binary overlapping trees in low-contrast color retinal images},
author={Hu, Qiao and Abr{\`a}moff, Michael D and Garvin, Mona K},
booktitle={Medical Image Computing and Computer-Assisted Intervention--MICCAI 2013: 16th International Conference, Nagoya, Japan, September 22-26, 2013, Proceedings, Part II 16},
pages={436--443},
year={2013},
organization={Springer}
}
```

---
