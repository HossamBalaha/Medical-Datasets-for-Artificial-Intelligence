### 🧬 CT-ORG

**Study**: Rister, et al. (2020). CT-ORG, a new dataset for multiple organ segmentation in computed tomography.
Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                 |
|-------------------------|---------------------------------------------------------|
| **📛 Title**            | CT-ORG                                                  |
| **🔗 Source**           | https://github.com/bbrister/ctOrganSegmentation         |
| **🧬 Target Organ**     | Multi-organ (Lung, Bone, Liver, Kidney, Bladder, Brain) |
| **📅 Last Accessed**    | December 31, 2026                                       |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Whole body organs)                     |
| **📐 Image Size**       | ❓ Not specified in the source record                   |
| **📁 Data Format**      | NIfTI compressed volumes (.nii.gz)                      |
| **👥 Demographics**     | ❓ Not specified in the source record                   |
| **🔄 Train/Test Split** | ✅ Yes (119 training / 21 test)                         |

| Category                | Details                                |
|-------------------------|----------------------------------------|
| **🖼️ Total Images**     | 140 CT volumes (119 training, 21 test) |
| **🏥 Imaging Modality** | Computed Tomography (CT)               |
| **🔐 License**          | ❓ Not specified in the source record  |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of lung, bone, liver, kidney, bladder, brain.
- **Target Structures**: 6 label(s) in the source record (Lung, Bone, Liver, Kidney, Bladder, Brain)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2020.
- ✅ Carries voxel-level annotations for lung, bone, liver, kidney, bladder, brain, assembled for segmentation research.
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
@article{rister2020ct,
title={CT-ORG, a new dataset for multiple organ segmentation in computed tomography},
author={Rister, Blaine and Yi, Darvin and Shivakumar, Kaushik and Nobashi, Tomomi and Rubin, Daniel L},
journal={Scientific Data},
volume={7},
number={1},
pages={381},
year={2020},
publisher={Nature Publishing Group UK London}
}
```

---
