### ❤️ CMRxMotion

**Study**: Wang, et al. (2022). The Extreme Cardiac MRI Analysis Challenge under Respiratory Motion (CMRxMotion).
Radiology: Artificial Intelligence.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                           |
|-------------------------|-----------------------------------------------------------------------------------|
| **📛 Title**            | CMRxMotion                                                                        |
| **🔗 Source**           | https://cmr.miccai.cloud/                                                         |
| **❤️ Target Organ**     | Heart (Left and right ventricles, myocardium)                                     |
| **📅 Last Accessed**    | December 31, 2026                                                                 |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Cardiac structures), 🏷️ Classification (Motion artifact grading) |
| **📐 Image Size**       | ❓ Not specified in the source record                                             |
| **📁 Data Format**      | NIfTI compressed volumes (.nii.gz)                                                |
| **👥 Demographics**     | ❓ Not specified in the source record                                             |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                             |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 360                                   |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI)      |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of left and right ventricles, myocardium.
- **Target Structures**: 3 label(s) in the source record (Left and right ventricles, myocardium)

#### 🏷️ Classification Task Details

- **Task Type**: Classification of left and right ventricles, myocardium.
- **Number of Classes**: Multiclass (3 target structures)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2022.
- ✅ Carries voxel-level annotations for left and right ventricles, myocardium, assembled for segmentation research.
- 🔐 License: ❓ Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect                  | Recommendation                                                                                                                                                                      |
|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Structure Balance**   | The target structures differ in size and prevalence; report per-structure Dice and surface distances, not only the case-level mean.                                                 |
| **Class Balance**       | The class frequencies are uneven; report per-class precision, recall, and F1 alongside the overall accuracy, and consider class weighting or resampling.                            |
| **External Validation** | A single-center or single-scanner collection transfers poorly; validate any trained model on an external cohort before drawing clinical conclusions.                                |
| **Split Discipline**    | Follow the publisher's official train/validation/test split when one ships with the data; for challenge collections, keep the held-out set untouched for leaderboard comparability. |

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
@misc{wang2022extreme,
title={The Extreme Cardiac MRI Analysis Challenge under Respiratory Motion (CMRxMotion)},
author={Shuo Wang and Chen Qin and Chengyan Wang and Kang Wang and Haoran Wang and Chen Chen and Cheng Ouyang and Xutong Kuang and Chengliang Dai and Yuanhan Mo and Zhang Shi and Chenchen Dai and Xinrong Chen and He Wang and Wenjia Bai},
year={2022},
eprint={2210.06385},
archivePrefix={arXiv},
primaryClass={eess.IV}
}
```

---
