### 🦴 VERSE20

**Study**: Sekuboyina, et al. (2021). VerSe: a vertebrae labelling and segmentation benchmark for multi-detector CT
images. Medical image analysis.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                               |
|-------------------------|---------------------------------------|
| **📛 Title**            | VERSE20                               |
| **🔗 Source**           | https://github.com/anjany/verse       |
| **🦴 Target Organ**     | Skeletal System (Bone and Spine)      |
| **📅 Last Accessed**    | December 18, 2026                     |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Vertebrae)           |
| **📐 Image Size**       | ❓ Not specified in the source record |
| **📁 Data Format**      | ❓ Not specified in the source record |
| **👥 Demographics**     | ❓ Not specified in the source record |
| **🔄 Train/Test Split** | ❓ Not specified in the source record |

#### 📊 Dataset Composition

| Category                | Details                  |
|-------------------------|--------------------------|
| **🖼️ Total Images**     | 2568                     |
| **🏥 Imaging Modality** | Computed Tomography (CT) |
| **🔐 License**          | CC BY-SA 4.0             |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of vertebrae.
- **Target Structures**: 26 label(s) in the source record (Vertebrae).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for vertebrae, built for segmentation research.
- 📅 The source record dates the collection to 2020.
- 🔐 License: CC BY-SA 4.0.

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
@article{sekuboyina2021verse,
title={VerSe: a vertebrae labelling and segmentation benchmark for multi-detector CT images},
author={Sekuboyina, Anjany and Husseini, Malek E and Bayat, Amirhossein and L{\"o}ffler, Maximilian and Liebl, Hans and Li, Hongwei and Tetteh, Giles and Kuka{\v{c}}ka, Jan and Payer, Christian and {\v{S}}tern, Darko and others},
journal={Medical image analysis},
volume={73},
pages={102166},
year={2021}
}
```

---
