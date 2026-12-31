### 🩹 PH²

**Study**: Mendonça, et al. (2015). PH²: A Public Database for the Analysis of Dermoscopic Images. IEEE International
Symposium on Biomedical Imaging (ISBI).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                    |
|-------------------------|----------------------------------------------------------------------------|
| **📛 Title**            | PH²                                                                        |
| **🔗 Source**           | https://www.dropbox.com/s/k88qukc20ljnbuo/PH2Dataset.rar                   |
| **🩹 Target Organ**     | Skin (Melanoma)                                                            |
| **📅 Last Accessed**    | December 31, 2026                                                          |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Melanocytic lesions), 🏷️ Binary Classification (Melanoma) |
| **📐 Image Size**       | 560 × 768 pixels                                                           |
| **📁 Data Format**      | ❓ Not specified in the source record                                      |
| **👥 Demographics**     | ❓ Not specified in the source record                                      |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                      |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 200                                   |
| **🏥 Imaging Modality** | Dermoscopy                            |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of melanoma.
- **Target Structures**: 1 label(s) in the source record (Melanoma)

#### 🏷️ Classification Task Details

- **Task Type**: Classification of melanoma.
- **Number of Classes**: Multiclass (3 diagnosis groups)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2015.
- ✅ Carries voxel-level annotations for melanoma, assembled for segmentation research.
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
@article{mendoncca2015ph2,
title={Ph2: A public database for the analysis of dermoscopic images},
author={Mendon{\c{c}}a, Teresa and Celebi, M and Mendonca, T and Marques, J},
journal={Dermoscopy image analysis},
year={2015},
publisher={CRC Press Boca Raton, FL, USA}
}
```

---
