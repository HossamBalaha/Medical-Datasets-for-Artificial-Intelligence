### 🫁 SIIM-FISABIO-RSNA COVID-19

**Study**: Lakhani, et al. (2023). The 2021 SIIM-FISABIO-RSNA Machine Learning Challenge on COVID-19 Prognosis.
Radiology: Artificial Intelligence.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                         |
|-------------------------|-----------------------------------------------------------------|
| **📛 Title**            | SIIM-FISABIO-RSNA COVID-19                                      |
| **🔗 Source**           | https://www.kaggle.com/competitions/siim-covid19-detection/data |
| **🫁 Target Organ**     | Lungs (Lung)                                                    |
| **📅 Last Accessed**    | December 31, 2026                                               |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification (COVID-19 severity), 📍 Detection  |
| **📐 Image Size**       | ❓ Not specified in the source record                           |
| **📁 Data Format**      | JPEG images                                                     |
| **👥 Demographics**     | ❓ Not specified in the source record                           |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                           |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 7,597                                 |
| **🏥 Imaging Modality** | X-ray                                 |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of lung.
- **Number of Classes**: Ordinal (4 opacity study levels)

#### 🏷️ Detection Task Details

- **Task Type**: Detection of the recorded targets.

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2021.
- ✅ Carries target annotations for lung, assembled for detection research.
- 🔐 License: ❓ Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect                     | Recommendation                                                                                                                                                                      |
|----------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Class Balance**          | The class frequencies are uneven; report per-class precision, recall, and F1 alongside the overall accuracy, and consider class weighting or resampling.                            |
| **External Validation**    | A single-center or single-scanner collection transfers poorly; validate any trained model on an external cohort before drawing clinical conclusions.                                |
| **Annotation Granularity** | Detection labels mark the lesion, not its extent; match the evaluation metric (box IoU versus mask Dice) to the annotation type before comparing methods.                           |
| **Split Discipline**       | Follow the publisher's official train/validation/test split when one ships with the data; for challenge collections, keep the held-out set untouched for leaderboard comparability. |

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
@article{lakhani20232021,
title={The 2021 SIIM-FISABIO-RSNA machine learning COVID-19 challenge: Annotation and standard exam classification of COVID-19 chest radiographs},
author={Lakhani, Paras and Mongan, John and Singhal, Chinmay and Zhou, Quan and Andriole, Katherine P and Auffermann, William F and Prasanna, PM and Pham, Theresa X and Peterson, Michael and Bergquist, Peter J and others},
journal={Journal of Digital Imaging},
volume={36},
number={1},
pages={365--372},
year={2023},
publisher={Springer}
}
```

---
