### 🩺 SurgVU 2024

**Study**: The challenge's official record on the Grand Challenge portal (2024).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                         |
|-------------------------|-------------------------------------------------|
| **📛 Title**            | SurgVU 2024                                     |
| **🔗 Source**           | https://surgvu24.grand-challenge.org/           |
| **🩺 Target Organ**     | Gastrointestinal                                |
| **📅 Last Accessed**    | December 31, 2026                               |
| **🎯 Supported Tasks**  | 🎬 Surgical Phase Recognition (Long-form video) |
| **📐 Image Size**       | ❓ Not specified in the source record           |
| **📁 Data Format**      | Video files (MP4/MOV) and CSV tables            |
| **👥 Demographics**     | ❓ Not specified in the source record           |
| **🔄 Train/Test Split** | ❓ Not specified in the source record           |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 280 long-form surgical videos         |
| **🏥 Imaging Modality** | Laparoscopic video                    |
| **🔐 License**          | ❓ Not specified in the source record |

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2024.
- ✅ Carries diagnostic labels for gastrointestinal classification.
- 🔐 License: ❓ Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect               | Recommendation                                                                                                                                                                      |
|----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Task Fit**         | Confirm the task's evaluation protocol against the publisher's definition before comparing results with published baselines.                                                        |
| **Split Discipline** | Follow the publisher's official train/validation/test split when one ships with the data; for challenge collections, keep the held-out set untouched for leaderboard comparability. |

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
