### 🩺 Prostate Anatomical Edge Cases

**Study**: Kanwar, et al. (2023). Stress-testing pelvic autosegmentation algorithms using anatomical edge cases. Physics
and Imaging in Radiation Oncology.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                         |
|-------------------------|---------------------------------------------------------------------------------|
| **📛 Title**            | Prostate Anatomical Edge Cases                                                  |
| **🔗 Source**           | https://www.cancerimagingarchive.net/collection/prostate-anatomical-edge-cases/ |
| **🩺 Target Organ**     | Pelvic Region (Prostate, Bladder, Rectum)                                       |
| **📅 Last Accessed**    | December 18, 2026                                                               |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Prostate / rectum / bladder / and bilateral femoral heads)     |
| **📐 Image Size**       | ❓ Not specified in the source record                                           |
| **📁 Data Format**      | ❓ Not specified in the source record                                           |
| **👥 Demographics**     | ❓ Not specified in the source record                                           |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                           |

#### 📊 Dataset Composition

| Category                | Details                  |
|-------------------------|--------------------------|
| **🖼️ Total Images**     | 131                      |
| **🏥 Imaging Modality** | Computed Tomography (CT) |
| **🔐 License**          | CC BY 4.0                |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of prostate, rectum, bladder, and bilateral femoral heads.
- **Target Structures**: 4 label(s) in the source record (Prostate, rectum, bladder, and bilateral femoral heads).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for prostate, rectum, bladder, and bilateral femoral heads, built for segmentation
  research.
- 📅 The source record dates the collection to 2023.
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
@article{kanwar2023stress,
title={Stress-testing pelvic autosegmentation algorithms using anatomical edge cases},
author={Kanwar, Aasheesh and Merz, Brandon and Claunch, Cheryl and Rana, Shushan and Hung, Arthur and Thompson, Reid F},
journal={Physics and Imaging in Radiation Oncology},
volume={25},
pages={100413},
year={2023}
}
```

---
