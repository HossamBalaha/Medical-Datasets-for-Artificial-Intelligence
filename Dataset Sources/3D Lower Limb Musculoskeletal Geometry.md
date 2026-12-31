### 🦴 3D Lower Limb Musculoskeletal Geometry

**Study**: Andreassen, et al. (2023). Three-Dimensional Lower Extremity Musculoskeletal Geometry from MRI. Scientific
Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                            |
|-------------------------|----------------------------------------------------|
| **📛 Title**            | 3D Lower Limb Musculoskeletal Geometry             |
| **🔗 Source**           | https://www.nature.com/articles/s41597-022-01905-2 |
| **🦴 Target Organ**     | Bone (Muscles, Bones, Cartilage, etc.)             |
| **📅 Last Accessed**    | December 31, 2026                                  |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Musculoskeletal structures)       |
| **📐 Image Size**       | ❓ Not specified in the source record              |
| **📁 Data Format**      | DICOM (.dcm)                                       |
| **👥 Demographics**     | ❓ Not specified in the source record              |
| **🔄 Train/Test Split** | ❓ Not specified in the source record              |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 2                                     |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI)      |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of muscles, bones, cartilage, etc.
- **Target Structures**: 130 label(s) in the source record (Muscles, Bones, Cartilage, etc)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2023.
- ✅ Carries voxel-level annotations for muscles, bones, cartilage, etc, assembled for segmentation research.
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
@article{andreassen2023three,
title={Three dimensional lower extremity musculoskeletal geometry of the visible human female and male},
author={Andreassen, Thor E and Hume, Donald R and Hamilton, Landon D and Walker, Karen E and Higinbotham, Sean E and Shelburne, Kevin B},
journal={Scientific Data},
volume={10},
number={1},
pages={34},
year={2023},
publisher={Nature Publishing Group UK London}
}
```

---
