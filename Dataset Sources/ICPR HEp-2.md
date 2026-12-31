### 🧫 ICPR HEp-2

**Study**: The dataset's distribution record on the Heywhale platform, mirroring the ICPR 2012 HEp-2 cell classification
contest (2012).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                      |
|-------------------------|--------------------------------------------------------------|
| **📛 Title**            | ICPR HEp-2                                                   |
| **🔗 Source**           | https://www.heywhale.com/mw/dataset/5ec3c6883241a100378d5d4a |
| **🧫 Target Organ**     | Cells (Cell)                                                 |
| **📅 Last Accessed**    | December 31, 2026                                            |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification (HEp-2 cell patterns)           |
| **📐 Image Size**       | Variable (min 78 × 78 to max 78 × 80 pixels)                 |
| **📁 Data Format**      | ❓ Not specified in the source record                        |
| **👥 Demographics**     | ❓ Not specified in the source record                        |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                        |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 14K                                   |
| **🏥 Imaging Modality** | Histopathology                        |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of cell.
- **Number of Classes**: Multiclass (6 staining patterns)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2018.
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

---
