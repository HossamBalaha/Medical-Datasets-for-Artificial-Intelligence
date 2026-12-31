### 🩺 C3VD

**Study**: Bobrow, et al. (2023). Colonoscopy 3D video dataset with paired depth from 2D-3D registration. Medical Image
Analysis.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                   |
|-------------------------|-----------------------------------------------------------|
| **📛 Title**            | C3VD                                                      |
| **🔗 Source**           | https://durrlab.github.io/C3VD/                           |
| **🩺 Target Organ**     | Gastrointestinal (Colon)                                  |
| **📅 Last Accessed**    | December 31, 2026                                         |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Colorectal polyps), 🔍 3D Reconstruction |
| **📐 Image Size**       | ❓ Not specified in the source record                     |
| **📁 Data Format**      | ❓ Not specified in the source record                     |
| **👥 Demographics**     | ❓ Not specified in the source record                     |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                     |

| Category                | Details                                        |
|-------------------------|------------------------------------------------|
| **🖼️ Total Images**     | 10,015 colonoscopy frames with 3D ground truth |
| **🏥 Imaging Modality** | Endoscopy                                      |
| **🔐 License**          | ❓ Not specified in the source record          |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of colon.
- **Target Structures**: 22 label(s) in the source record (Colon)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2023.
- ✅ Carries voxel-level annotations for colon, assembled for segmentation research.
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
@article{bobrow2023,
title={Colonoscopy 3D video dataset with paired depth from 2D-3D registration},
author={Bobrow, Taylor L and Golhar, Mayank and Vijayan, Rohan and Akshintala, Venkata S and Garcia, Juan R and Durr, Nicholas J},
journal={Medical Image Analysis},
pages={102956},
year={2023},
publisher={Elsevier},
}
```

---
