### 🗣️ StructSeg 2019

**Study**: Shi (2023). StructSeg2019 GTV Segmentation. IEEE DataPort.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                         |
|-------------------------|-----------------------------------------------------------------|
| **📛 Title**            | StructSeg 2019                                                  |
| **🔗 Source**           | https://structseg2019.grand-challenge.org/                      |
| **🗣️ Target Organ**     | Head and Neck (Head and Neck)                                   |
| **📅 Last Accessed**    | December 31, 2026                                               |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Head and neck structures and thoracic targets) |
| **📐 Image Size**       | ❓ Not specified in the source record                           |
| **📁 Data Format**      | NIfTI compressed volumes (.nii.gz)                              |
| **👥 Demographics**     | ❓ Not specified in the source record                           |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                           |

| Category                | Details                                                                                                                                        |
|-------------------------|------------------------------------------------------------------------------------------------------------------------------------------------|
| **🖼️ Total Images**     | 200 CT volumes across four tasks (50 each for head-and-neck organs, nasopharyngeal carcinoma GTV, thoracic organs at risk, and lung tumor GTV) |
| **🏥 Imaging Modality** | Computed Tomography (CT)                                                                                                                       |
| **🔐 License**          | ❓ Not specified in the source record                                                                                                          |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of head and neck.
- **Target Structures**: 22 label(s) in the source record (Head and Neck)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2019.
- ✅ Carries voxel-level annotations for head and neck, assembled for segmentation research.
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
@data{h75x-gt46-23,
doi = {10.21227/h75x-gt46},
url = {https://dx.doi.org/10.21227/h75x-gt46},
author = {Shi, Jun},
publisher = {IEEE Dataport},
title = {StructSeg2019 GTV Segmentation},
year = {2023} }
```

---
