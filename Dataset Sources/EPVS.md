### 🧠 EPVS

**Study**: The challenge's official record on the Synapse portal (2024).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                         |
|-------------------------|-----------------------------------------------------------------|
| **📛 Title**            | EPVS                                                            |
| **🔗 Source**           | https://www.synapse.org/Synapse:syn54100278/wiki/626542         |
| **🧠 Target Organ**     | Brain (Enlarged Perivascular Spaces (EPVS))                     |
| **📅 Last Accessed**    | December 31, 2026                                               |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Enlarged perivascular spaces)                  |
| **📐 Image Size**       | ❓ Not specified in the source record                           |
| **📁 Data Format**      | NIfTI compressed volumes (.nii.gz)                              |
| **👥 Demographics**     | ❓ Not specified in the source record                           |
| **🔄 Train/Test Split** | ✅ Yes (as recorded in the source: 100(train)+50(val)+70(test)) |

| Category                | Details                                              |
|-------------------------|------------------------------------------------------|
| **🖼️ Total Images**     | 220 MRI cases (100 training, 50 validation, 70 test) |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI)                     |
| **🔐 License**          | ❓ Not specified in the source record                |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of enlarged perivascular spaces (epvs).
- **Target Structures**: 1 label(s) in the source record (Enlarged Perivascular Spaces (EPVS))

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2024.
- ✅ Carries voxel-level annotations for enlarged perivascular spaces (epvs), assembled for segmentation research.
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
