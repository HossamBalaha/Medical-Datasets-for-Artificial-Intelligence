### 🩺 QIN-PROSTATE-Repeatability

**Study**: The collection's official record in The Cancer Imaging Archive (2016).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                     |
|-------------------------|-----------------------------------------------------------------------------|
| **📛 Title**            | QIN-PROSTATE-Repeatability                                                  |
| **🔗 Source**           | https://www.cancerimagingarchive.net/collection/qin-prostate-repeatability/ |
| **🩺 Target Organ**     | Pelvis (Prostate)                                                           |
| **📅 Last Accessed**    | December 31, 2026                                                           |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Prostate repeatability scans)                              |
| **📐 Image Size**       | ❓ Not specified in the source record                                       |
| **📁 Data Format**      | DICOM (.dcm)                                                                |
| **👥 Demographics**     | ❓ Not specified in the source record                                       |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                       |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 30                                    |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI)      |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of prostate.
- **Target Structures**: 3 label(s) in the source record (Prostate)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2020.
- ✅ Carries voxel-level annotations for prostate, assembled for segmentation research.
- 🔐 License: ❓ Not specified in the source record.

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

---
