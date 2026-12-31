### 🧫 Leukemia (C-NMC)

**Study**: Gupta, et al. (2019). ISBI 2019 C-NMC Challenge: Classification in Cancer Cell Lines versus Normal Blood
Cells. IEEE International Symposium on Biomedical Imaging (ISBI).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                           |
|-------------------------|-------------------------------------------------------------------|
| **📛 Title**            | Leukemia (C-NMC)                                                  |
| **🔗 Source**           | https://www.kaggle.com/datasets/andrewmvd/leukemia-classification |
| **🧫 Target Organ**     | Cells (Cell)                                                      |
| **📅 Last Accessed**    | December 31, 2026                                                 |
| **🎯 Supported Tasks**  | 🏷️ Binary Classification (Leukemia blasts)                        |
| **📐 Image Size**       | 450 × 450 pixels                                                  |
| **📁 Data Format**      | ❓ Not specified in the source record                             |
| **👥 Demographics**     | ❓ Not specified in the source record                             |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                             |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 1,867                                 |
| **🏥 Imaging Modality** | Microscopy                            |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of cell.
- **Number of Classes**: Binary (blast vs. non-blast)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2019.
- ✅ Carries diagnostic labels for cell classification.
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
@article{gupta2019isbi,
title={ISBI 2019 C-NMC challenge: Classification in cancer cell imaging},
author={Gupta, Anubha and Gupta, Ritu},
journal={Select Proceedings},
year={2019},
publisher={Springer}
}
```

---
