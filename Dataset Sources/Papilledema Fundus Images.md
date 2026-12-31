### 👁️ Papilledema Fundus Images

**Study**: The dataset's distribution record on the OSF platform (2022).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                             |
|-------------------------|-----------------------------------------------------|
| **📛 Title**            | Papilledema Fundus Images                           |
| **🔗 Source**           | https://osf.io/2w5ce/                               |
| **👁️ Target Organ**     | Eye (Eye)                                           |
| **📅 Last Accessed**    | December 31, 2026                                   |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification (Papilledema severity) |
| **📐 Image Size**       | Variable (min 208 × 240 to max 240 × 240 pixels)    |
| **📁 Data Format**      | ❓ Not specified in the source record               |
| **👥 Demographics**     | ❓ Not specified in the source record               |
| **🔄 Train/Test Split** | ❓ Not specified in the source record               |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 1,369                                 |
| **🏥 Imaging Modality** | Fundus photography                    |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of eye.
- **Number of Classes**: Ordinal (3 severity grades)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2018.
- ✅ Carries diagnostic labels for eye classification.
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
