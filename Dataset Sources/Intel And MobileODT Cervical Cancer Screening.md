### 🤰 Intel & MobileODT Cervical Cancer Screening

**Study**: The competition's official record on the Kaggle platform (2017).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                   |
|-------------------------|---------------------------------------------------------------------------|
| **📛 Title**            | Intel & MobileODT Cervical Cancer Screening                               |
| **🔗 Source**           | https://kaggle.com/competitions/intel-mobileodt-cervical-cancer-screening |
| **🤰 Target Organ**     | Uterus (Cervix)                                                           |
| **📅 Last Accessed**    | December 31, 2026                                                         |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification (Cervical screening)                         |
| **📐 Image Size**       | ❓ Not specified in the source record                                     |
| **📁 Data Format**      | JPEG images                                                               |
| **👥 Demographics**     | ❓ Not specified in the source record                                     |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                     |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 6,733                                 |
| **🏥 Imaging Modality** | Clinical photography                  |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of cervix.
- **Number of Classes**: Multiclass (3 cervix types)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2017.
- ✅ Carries diagnostic labels for cervix classification.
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

---
