### 👁️ REFUGE

**Study**: Orlando, et al. (2020). REFUGE Challenge: A Unified Framework for Evaluating Automated Glaucoma Diagnosis
from Fundus Photographs. Medical Image Analysis.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                   |
|-------------------------|---------------------------------------------------------------------------|
| **📛 Title**            | REFUGE                                                                    |
| **🔗 Source**           | https://refuge.grand-challenge.org/                                       |
| **👁️ Target Organ**     | Eye (Eye)                                                                 |
| **📅 Last Accessed**    | December 31, 2026                                                         |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Optic disc and cup), 🏷️ Binary Classification (Glaucoma) |
| **📐 Image Size**       | ❓ Not specified in the source record                                     |
| **📁 Data Format**      | ❓ Not specified in the source record                                     |
| **👥 Demographics**     | ❓ Not specified in the source record                                     |
| **🔄 Train/Test Split** | ✅ Yes (as recorded in the source: train: 400, val: 400, test: 400)       |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | train: 400, val: 400, test: 400       |
| **🏥 Imaging Modality** | Fundus photography                    |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of eye.
- **Target Structures**: 2 label(s) in the source record (Eye)

#### 🏷️ Classification Task Details

- **Task Type**: Classification of eye.
- **Number of Classes**: Multiclass (2 target structures)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2018.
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
@article{orlando2020refuge,
title={Refuge challenge: A unified framework for evaluating automated methods for glaucoma assessment from fundus photographs},
author={Orlando, Jos{\'e} Ignacio and Fu, Huazhu and Breda, Jo{\~a}o Barbosa and Van Keer, Karel and Bathula, Deepti R and Diaz-Pinto, Andr{\'e}s and Fang, Ruogu and Heng, Pheng-Ann and Kim, Jeyoung and Lee, JoonHo and others},
journal={Medical image analysis},
volume={59},
pages={101570},
year={2020},
publisher={Elsevier}
}
```

---
