### 🩺 NAFLD

**Study**: Zingman, et al. (2024). Learning Image Representations for Weakly-Supervised Fatty Liver Disease Grading.
arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                            |
|-------------------------|----------------------------------------------------|
| **📛 Title**            | NAFLD                                              |
| **🔗 Source**           | https://osf.io/gqutd/                              |
| **🩺 Target Organ**     | Liver (Entire body)                                |
| **📅 Last Accessed**    | December 31, 2026                                  |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification (Fatty liver grading) |
| **📐 Image Size**       | 256 × 256 pixels                                   |
| **📁 Data Format**      | ❓ Not specified in the source record              |
| **👥 Demographics**     | ❓ Not specified in the source record              |
| **🔄 Train/Test Split** | ❓ Not specified in the source record              |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 119,828                               |
| **🏥 Imaging Modality** | Histopathology                        |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of entire body.
- **Number of Classes**: Ordinal (16 steatosis grades)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2022.
- ✅ Carries diagnostic labels for entire body classification.
- 🔐 License: ❓ Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect                  | Recommendation                                                                                                                                                                      |
|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Class Balance**       | The class frequencies are uneven; report per-class precision, recall, and F1 alongside the overall accuracy, and consider class weighting or resampling.                            |
| **External Validation** | A single-center or single-scanner collection transfers poorly; validate any trained model on an external cohort before drawing clinical conclusions.                                |
| **Split Discipline**    | Follow the publisher's official train/validation/test split when one ships with the data; for challenge collections, keep the held-out set untouched for leaderboard comparability. |

#### 💡 Suggested Preprocessing Pipeline

1. **Preserve the Metadata**: Load the images with the publisher's reference reader and keep the original acquisition
   parameters and label definitions.
2. **Normalize per Modality**: Apply the modality's standard intensity scheme (windowing for CT, per-volume z-scoring
   for MRI, stain normalization for histology).
3. **Standardize the Inputs**: Resize to the model's working resolution while preserving aspect ratio, and keep the
   originals for final metric computation.
4. **Validate the Splits**: Check the class distribution inside every split before training; unexpected skew usually
   indicates a shuffled or corrupted partition.

#### 📚 Citation

```bibtex
@article{zingman2024learning,
title={Learning image representations for anomaly detection: application to discovery of histological alterations in drug development},
author={Zingman, Igor and Stierstorfer, Birgit and Lempp, Charlotte and Heinemann, Fabian},
journal={Medical Image Analysis},
volume={92},
pages={103067},
year={2024},
publisher={Elsevier}
}
```

---
