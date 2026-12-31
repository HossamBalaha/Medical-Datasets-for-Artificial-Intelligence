### 🎀 BACH

**Study**: Aresta, et al. (2019). BACH: Grand Challenge on Breast Cancer Histology Images. Medical Image Analysis.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                                    |
|-------------------------|--------------------------------------------------------------------------------------------|
| **📛 Title**            | BACH                                                                                       |
| **🔗 Source**           | https://iciar2018-challenge.grand-challenge.org/Dataset/                                   |
| **🎀 Target Organ**     | Breast (Cell)                                                                              |
| **📅 Last Accessed**    | December 31, 2026                                                                          |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification (Breast histology), ✂️ Segmentation (Histological structures) |
| **📐 Image Size**       | ❓ Not specified in the source record                                                      |
| **📁 Data Format**      | TIFF images (.tif)                                                                         |
| **👥 Demographics**     | ❓ Not specified in the source record                                                      |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                                      |

| Category                | Details                                        |
|-------------------------|------------------------------------------------|
| **🖼️ Total Images**     | 400 microscopy tiles and 30 whole-slide images |
| **🏥 Imaging Modality** | Microscopy                                     |
| **🔐 License**          | ❓ Not specified in the source record          |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of cell.
- **Target Structures**: 4 label(s) in the source record (Cell)

#### 🏷️ Classification Task Details

- **Task Type**: Classification of cell.
- **Number of Classes**: Multiclass (4 breast tissue classes)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2018.
- ✅ Carries voxel-level annotations for cell, assembled for segmentation research.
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
@article{aresta2019bach,
title={Bach: Grand challenge on breast cancer histology images},
author={Aresta, Guilherme and Ara{\'u}jo, Teresa and Kwok, Scotty and Chennamsetty, Sai Saketh and Safwan, Mohammed and Alex, Varghese and Marami, Bahram and Prastawa, Marcel and Chan, Monica and Donovan, Michael and others},
journal={Medical image analysis},
volume={56},
pages={122--139},
year={2019},
publisher={Elsevier}
}
```

---
