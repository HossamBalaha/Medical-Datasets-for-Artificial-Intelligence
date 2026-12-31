### 🩺 SegPANDA200

**Study**: Kawai, et al. (2023). Large-Scale Pretraining on Pathological Images for Prostate Cancer Segmentation.
Medical Image Computing and Computer-Assisted Intervention (MICCAI).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                  |
|-------------------------|--------------------------------------------------------------------------|
| **📛 Title**            | SegPANDA200                                                              |
| **🔗 Source**           | https://drive.google.com/drive/folders/1kPWiFxL5HxVRM4antSPq9FzjBIbmkGWA |
| **🩺 Target Organ**     | Pelvis (Prostate)                                                        |
| **📅 Last Accessed**    | December 31, 2026                                                        |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Prostatic glands)                                       |
| **📐 Image Size**       | 1024 × 1024 pixels                                                       |
| **📁 Data Format**      | JPEG images                                                              |
| **👥 Demographics**     | ❓ Not specified in the source record                                    |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                    |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 100,960                               |
| **🏥 Imaging Modality** | Histopathology                        |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of prostate.
- **Target Structures**: 6 label(s) in the source record (Prostate)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2023.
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

#### 📚 Citation

```bibtex
@inproceedings{kawai2023large,
title={Large-scale pretraining on pathological images for fine-tuning of small pathological benchmarks},
author={Kawai, Masakata and Ota, Noriaki and Yamaoka, Shinsuke},
booktitle={Workshop on Medical Image Learning with Limited and Noisy Data},
pages={257--267},
year={2023},
organization={Springer}
}
```

---
