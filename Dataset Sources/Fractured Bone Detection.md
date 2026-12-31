### 🦴 Fractured Bone Detection

**Study**: The challenge's official record on the Kaggle platform (2023).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                         |
|-------------------------|---------------------------------------------------------------------------------|
| **📛 Title**            | Fractured Bone Detection                                                        |
| **🔗 Source**           | https://www.kaggle.com/competitions/fractured-bone-detection-challenge/overview |
| **🦴 Target Organ**     | Bone (Upper limbs, Lower limbs)                                                 |
| **📅 Last Accessed**    | December 31, 2026                                                               |
| **🎯 Supported Tasks**  | 🏷️ Binary Classification (Fracture detection)                                   |
| **📐 Image Size**       | ❓ Not specified in the source record                                           |
| **📁 Data Format**      | DICOM (.dcm)                                                                    |
| **👥 Demographics**     | ❓ Not specified in the source record                                           |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                           |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 24 CT studies (5,567 axial slices)    |
| **🏥 Imaging Modality** | Computed Tomography (CT)              |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of upper limbs, lower limbs.
- **Number of Classes**: Binary (fractured vs. normal)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2023.
- ✅ Carries diagnostic labels for upper limbs, lower limbs classification.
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
