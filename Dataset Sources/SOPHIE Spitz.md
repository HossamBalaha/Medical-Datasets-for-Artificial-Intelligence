### 🩹 SOPHIE Spitz

**Study**: Mosquera-Zamudio, et al. (2023). A Spitzoid Tumor Dataset for Digital Pathology. Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                            |
|-------------------------|----------------------------------------------------|
| **📛 Title**            | SOPHIE Spitz                                       |
| **🔗 Source**           | https://www.nature.com/articles/s41597-023-02585-2 |
| **🩹 Target Organ**     | Skin                                               |
| **📅 Last Accessed**    | December 31, 2026                                  |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification (Spitzoid tumors)     |
| **📐 Image Size**       | ❓ Not specified in the source record              |
| **📁 Data Format**      | TIFF images (.tif)                                 |
| **👥 Demographics**     | ❓ Not specified in the source record              |
| **🔄 Train/Test Split** | ❓ Not specified in the source record              |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | ❓ Not specified in the source record |
| **🏥 Imaging Modality** | Histopathology                        |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of spitzoid tumors.
- **Number of Classes**: Unspecified

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2023.
- ✅ Carries diagnostic labels for skin classification.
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
@article{mosquera2023spitzoid,
title={A Spitzoid Tumor dataset with clinical metadata and Whole Slide Images for Deep Learning models},
author={Mosquera-Zamudio, Andr{\'e}s and Launet, La{\"e}titia and Del Amor, Roc{\'\i}o and Moscard{\'o}, Ana{\"\i}s and Colomer, Adri{\'a}n and Naranjo, Valery and Monteagudo, Carlos},
journal={Scientific Data},
volume={10},
number={1},
pages={704},
year={2023},
publisher={Nature Publishing Group UK London}
}
```

---
