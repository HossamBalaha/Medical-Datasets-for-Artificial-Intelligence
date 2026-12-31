### 🩺 PANORAMA

**Study**: PANORAMA (2024). The source record lists no formal citation entry for this dataset.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                       |
|-------------------------|---------------------------------------------------------------|
| **📛 Title**            | PANORAMA                                                      |
| **🔗 Source**           | https://panorama.grand-challenge.org/datasets-imaging-labels/ |
| **🩺 Target Organ**     | Gastrointestinal Tract (Pancreas)                             |
| **📅 Last Accessed**    | December 18, 2026                                             |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Pancreas)                                    |
| **📐 Image Size**       | ❓ Not specified in the source record                         |
| **📁 Data Format**      | ❓ Not specified in the source record                         |
| **👥 Demographics**     | ❓ Not specified in the source record                         |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                         |

#### 📊 Dataset Composition

| Category                | Details                  |
|-------------------------|--------------------------|
| **🖼️ Total Images**     | 2238                     |
| **🏥 Imaging Modality** | Computed Tomography (CT) |
| **🔐 License**          | CC BY-NC                 |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of pancreas.
- **Target Structures**: 6 label(s) in the source record (Pancreas).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for pancreas, built for segmentation research.
- 📅 The source record dates the collection to 2024.
- 🔐 License: CC BY-NC.

#### ⚠️ Usage Considerations

| Aspect                | Recommendation                                                                                                                                                                      |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Structure Balance** | The target structures differ in size and prevalence; report per-structure Dice and surface distances, not only the case-level mean.                                                 |
| **Split Discipline**  | Follow the publisher's official train/validation/test split when one ships with the data; for challenge collections, keep the held-out set untouched for leaderboard comparability. |

#### 💡 Suggested Preprocessing Pipeline

1. **Preserve the Metadata**: Load the images with the publisher's reference reader and keep the original spacing,
   orientation, and label definitions.
2. **Normalize per Modality**: Apply the modality's standard intensity scheme (windowing for CT, per-volume z-scoring
   for MRI, stain normalization for histology).
3. **Resample and Patch**: Resample to the model's working resolution, pad or crop to a coherent patch grid, and keep
   the original resolution for final metric computation.
4. **Validate the Labels**: Reconcile the label set against the source record before training; unexpected label values
   usually indicate a silent reader or encoding mismatch.

#### 📚 Citation

The source record lists no formal citation entry; cite the dataset by its source page and release year until the
publisher assigns one.

---
