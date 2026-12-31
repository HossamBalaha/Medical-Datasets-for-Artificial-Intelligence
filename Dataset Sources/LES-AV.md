### 👁️ LES-AV

**Study**: Orlando, et al. (2018). Towards a Glaucoma Risk Index Based on Simulated Hemodynamics from Fundus Images.
IEEE International Symposium on Biomedical Imaging (ISBI).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                              |
|-------------------------|------------------------------------------------------|
| **📛 Title**            | LES-AV                                               |
| **🔗 Source**           | https://ignaciorlando.github.io/                     |
| **👁️ Target Organ**     | Eye (Vessel)                                         |
| **📅 Last Accessed**    | December 31, 2026                                    |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Arterioles and venules)             |
| **📐 Image Size**       | Variable (min 1444 × 1620 to max 1958 × 2196 pixels) |
| **📁 Data Format**      | ❓ Not specified in the source record                |
| **👥 Demographics**     | ❓ Not specified in the source record                |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 22                                    |
| **🏥 Imaging Modality** | Fundus photography                    |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of vessel.
- **Target Structures**: 1 label(s) in the source record (Vessel)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2018.
- ✅ Carries voxel-level annotations for vessel, assembled for segmentation research.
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
@inproceedings{orlando2018towards,
title={Towards a glaucoma risk index based on simulated hemodynamics from fundus images},
author={Orlando, Jos{\'e} Ignacio and Barbosa Breda, Jo{\~a}o and Van Keer, Karel and Blaschko, Matthew B and Blanco, Pablo J and Bulant, Carlos A},
booktitle={Medical Image Computing and Computer Assisted Intervention--MICCAI 2018: 21st International Conference, Granada, Spain, September 16-20, 2018, Proceedings, Part II 11},
pages={65--73},
year={2018},
organization={Springer}
}
```

---
