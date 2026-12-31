### 🫁 CoronaHack

**Study**: The dataset's distribution record on the Kaggle platform (2020); its principal image source is Cohen, et al.
(2020), COVID-19 Image Data Collection. arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                       |
|-------------------------|-------------------------------------------------------------------------------|
| **📛 Title**            | CoronaHack                                                                    |
| **🔗 Source**           | https://www.kaggle.com/datasets/praveengovi/coronahack-chest-xraydataset/data |
| **🫁 Target Organ**     | Lungs (Lung)                                                                  |
| **📅 Last Accessed**    | December 31, 2026                                                             |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification, 🏷️ Binary Classification                        |
| **📐 Image Size**       | Variable (min 384 × 127 to max 4248 × 3480 pixels)                            |
| **📁 Data Format**      | ❓ Not specified in the source record                                         |
| **👥 Demographics**     | ❓ Not specified in the source record                                         |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                         |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 5,910                                 |
| **🏥 Imaging Modality** | X-ray                                 |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of lung.
- **Number of Classes**: Multiclass (COVID-19, pneumonia types, normal)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2020.
- ✅ Carries diagnostic labels for lung classification.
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
@article{cohen2020covidProspective,
title={COVID-19 Image Data Collection: Prospective Predictions Are the Future},
author={Joseph Paul Cohen and Paul Morrison and Lan Dao and Karsten Roth and Tim Q Duong and Marzyeh Ghassemi},
journal={arXiv 2006.11988},
url={https://github.com/ieee8023/covid-chestxray-dataset},
year={2020}
}
```

---
