### 🩺 Surgical Scene Segmentation (SISVSE)

**Study**: Yoon, et al. (2022). Surgical Scene Segmentation in Robotic Surgery Using Synthetic Data and Zero-Shot Domain
Transfer. arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                       |
|-------------------------|---------------------------------------------------------------|
| **📛 Title**            | Surgical Scene Segmentation (SISVSE)                          |
| **🔗 Source**           | https://sisvse.github.io/                                     |
| **🩺 Target Organ**     | Gastrointestinal                                              |
| **📅 Last Accessed**    | December 31, 2026                                             |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Surgical scenes), 📍 Detection (Instruments) |
| **📐 Image Size**       | ❓ Not specified in the source record                         |
| **📁 Data Format**      | JPEG images                                                   |
| **👥 Demographics**     | ❓ Not specified in the source record                         |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                         |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 4,510+1,246+3,400                     |
| **🏥 Imaging Modality** | Endoscopy                             |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of the recorded target structures.
- **Target Structures**: As defined in the source record

#### 🏷️ Detection Task Details

- **Task Type**: Detection of the recorded targets.

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2022.
- ✅ Carries voxel-level annotations for gastrointestinal, assembled for segmentation research.
- 🔐 License: ❓ Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect                     | Recommendation                                                                                                                                                                      |
|----------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Structure Balance**      | The target structures differ in size and prevalence; report per-structure Dice and surface distances, not only the case-level mean.                                                 |
| **Annotation Granularity** | Detection labels mark the lesion, not its extent; match the evaluation metric (box IoU versus mask Dice) to the annotation type before comparing methods.                           |
| **Split Discipline**       | Follow the publisher's official train/validation/test split when one ships with the data; for challenge collections, keep the held-out set untouched for leaderboard comparability. |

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
@misc{jihun_yoon_min-kook_choi_2022,
title={Surgical Scene Segmentation in Robotic Gastrectomy},
url={https://www.kaggle.com/ds/2744937},
DOI={10.34740/KAGGLE/DS/2744937},
publisher={Kaggle},
author={Jihun Yoon and Min-kook Choi},
year={2022}
}
```

---
