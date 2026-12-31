### 🔬 LungHist700

**Study**: Diosdado, et al. (2024). LungHist700: A Dataset of Histopathological Images of Lung Tissue. Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                        |
|-------------------------|----------------------------------------------------------------|
| **📛 Title**            | LungHist700                                                    |
| **🔗 Source**           | https://www.nature.com/articles/s41597-024-03944-3             |
| **🫁 Target Organ**     | Lungs (Adenocarcinoma, Squamous Cell Carcinoma, Normal Tissue) |
| **📅 Last Accessed**    | December 31, 2026                                              |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification (Lung histopathology)             |
| **📐 Image Size**       | 1200 × 1600 pixels                                             |
| **📁 Data Format**      | JPEG images                                                    |
| **👥 Demographics**     | ❓ Not specified in the source record                          |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                          |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 691                                   |
| **🏥 Imaging Modality** | Histopathology                        |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of adenocarcinoma, squamous cell carcinoma, normal tissue.
- **Number of Classes**: Multiclass (7 differentiation categories)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2024.
- ✅ Carries diagnostic labels for adenocarcinoma, squamous cell carcinoma, normal tissue classification.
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
@ARTICLE{Diosdado2024-zg,
title    = "{LungHist700}: A dataset of histological images for deep learning in pulmonary pathology",
author   = "Diosdado, Jorge and Gilabert, Pere and Segu{\'\i}, Santi and Borrego, Henar",
journal  = "Scientific Data",
volume   =  11,
number   =  1,
pages    = "1088",
month    =  oct,
year     =  2024
}
```

---
