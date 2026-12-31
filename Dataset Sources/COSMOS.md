### 🩸 COSMOS

**Study**: The challenge's official record on the Grand Challenge portal (2022).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                    |
|-------------------------|------------------------------------------------------------|
| **📛 Title**            | COSMOS                                                     |
| **🔗 Source**           | https://vessel-wall-segmentation-2022.grand-challenge.org/ |
| **🩸 Target Organ**     | Vessels (Blood vessel wall)                                |
| **📅 Last Accessed**    | December 31, 2026                                          |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Carotid vessel wall)                      |
| **📐 Image Size**       | ❓ Not specified in the source record                      |
| **📁 Data Format**      | DICOM (.dcm)                                               |
| **👥 Demographics**     | ❓ Not specified in the source record                      |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                      |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 75 carotid black-blood MRI cases      |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI)      |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of blood vessel wall.
- **Target Structures**: 1 label(s) in the source record (Blood vessel wall)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2022.
- ✅ Carries voxel-level annotations for blood vessel wall, assembled for segmentation research.
- 🔐 License: ❓ Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect                | Recommendation                                                                                                                                                                      |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Sparse Foreground** | A single target structure makes the mask sparse; track Dice alongside boundary or Hausdorff metrics, and consider boundary-weighted or topology-aware losses.                       |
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

---
