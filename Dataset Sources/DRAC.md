### 👁️ DRAC

**Study**: Qian, et al. (2023). Drac: diabetic retinopathy analysis challenge with ultra-wide optical coherence
tomography angiography images. arXiv preprint arXiv:2304.02389.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                      |
|-------------------------|------------------------------------------------------------------------------|
| **📛 Title**            | DRAC                                                                         |
| **🔗 Source**           | https://drac22.grand-challenge.org                                           |
| **👁️ Target Organ**     | Retina (Retinopathy)                                                         |
| **📅 Last Accessed**    | December 31, 2026                                                            |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Diabetic retinopathy lesions), 🏷️ Multiclass Classification |
| **📐 Image Size**       | ❓ Not specified in the source record                                        |
| **📁 Data Format**      | ❓ Not specified in the source record                                        |
| **👥 Demographics**     | ❓ Not specified in the source record                                        |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                        |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 174                                   |
| **🏥 Imaging Modality** | Fundus photography                    |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of retinopathy.
- **Target Structures**: 1 label(s) in the source record (Retinopathy)

#### 🏷️ Classification Task Details

- **Task Type**: Classification of retinopathy.
- **Number of Classes**: Multiclass (lesion and grade categories)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2022.
- ✅ Carries voxel-level annotations for retinopathy, assembled for segmentation research.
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
@article{qian2023drac,
title={Drac: diabetic retinopathy analysis challenge with ultra-wide optical coherence tomography angiography images},
author={Qian, Bo and Chen, Hao and Wang, Xiangning and Che, Haoxuan and Kwon, Gitaek and Kim, Jaeyoung and Choi, Sungjin and Shin, Seoyoung and Krause, Felix and Unterdechler, Markus and others},
journal={arXiv preprint arXiv:2304.02389},
year={2023}
}
```

---
