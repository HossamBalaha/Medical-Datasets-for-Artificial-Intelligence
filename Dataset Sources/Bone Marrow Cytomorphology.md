### 🧫 Bone Marrow Cytomorphology

**Study**: Matek, et al. (2021). Highly accurate differentiation of bone marrow cell morphologies using deep neural
networks on a large image data set. Blood, The Journal of the American Society of Hematology.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                      |
|-------------------------|------------------------------------------------------------------------------|
| **📛 Title**            | Bone Marrow Cytomorphology                                                   |
| **🔗 Source**           | https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=101941770 |
| **🧫 Target Organ**     | Cells (Blood Cells)                                                          |
| **📅 Last Accessed**    | December 31, 2026                                                            |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification                                                 |
| **📐 Image Size**       | ❓ Not specified in the source record                                        |
| **📁 Data Format**      | JPEG images                                                                  |
| **👥 Demographics**     | ❓ Not specified in the source record                                        |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                        |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 171,375 annotated bone-marrow cells   |
| **🏥 Imaging Modality** | Histopathology                        |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of blood cells.
- **Number of Classes**: Multiclass (21 hematopoietic cell classes)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2021.
- ✅ Carries diagnostic labels for blood cells classification.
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
@article{matek2021highly,
title={Highly accurate differentiation of bone marrow cell morphologies using deep neural networks on a large image data set},
author={Matek, Christian and Krappe, Sebastian and M{\"u}nzenmayer, Christian and Haferlach, Torsten and Marr, Carsten},
journal={Blood, The Journal of the American Society of Hematology},
volume={138},
number={20},
pages={1917--1927},
year={2021},
publisher={American Society of Hematology Washington, DC}
}
```

---
