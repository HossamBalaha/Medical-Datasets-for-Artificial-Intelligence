### 👁️ iChallenge-ADAM

**Study**: Fang, et al. (2022). ADAM Challenge: Detecting Age-Related Macular Degeneration from Fundus Images. IEEE
Transactions on Medical Imaging.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                   |
|-------------------------|-----------------------------------------------------------|
| **📛 Title**            | iChallenge-ADAM                                           |
| **🔗 Source**           | https://amd.grand-challenge.org/Home/                     |
| **👁️ Target Organ**     | Eye (Eye)                                                 |
| **📅 Last Accessed**    | December 31, 2026                                         |
| **🎯 Supported Tasks**  | 🏷️ Binary Classification (AMD), ✂️ Segmentation (Lesions) |
| **📐 Image Size**       | ❓ Not specified in the source record                     |
| **📁 Data Format**      | JPEG images                                               |
| **👥 Demographics**     | ❓ Not specified in the source record                     |
| **🔄 Train/Test Split** | ✅ Yes (as recorded in the source: train/test:400/400)    |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | train/test:400/400                    |
| **🏥 Imaging Modality** | Fundus photography                    |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of eye.
- **Target Structures**: 2 label(s) in the source record (Eye)

#### 🏷️ Classification Task Details

- **Task Type**: Classification of eye.
- **Number of Classes**: Multiclass (lesion categories)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2022.
- ✅ Carries voxel-level annotations for eye, assembled for segmentation research.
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
@article{fang2022adam,
title={Adam challenge: Detecting age-related macular degeneration from fundus images},
author={Fang, Huihui and Li, Fei and Fu, Huazhu and Sun, Xu and Cao, Xingxing and Lin, Fengbin and Son, Jaemin and Kim, Sunho and Quellec, Gwenole and Matta, Sarah and others},
journal={IEEE transactions on medical imaging},
volume={41},
number={10},
pages={2828--2847},
year={2022},
publisher={IEEE}
}
```

---
