### 🫘 KiTS23

**Study**: Heller, et al. (2021). The state of the art in kidney and kidney tumor segmentation in contrast-enhanced CT
imaging: Results of the KiTS19 challenge. Medical Image Analysis.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                               |
|-------------------------|---------------------------------------|
| **📛 Title**            | KiTS23                                |
| **🔗 Source**           | https://kits-challenge.org/kits23/    |
| **🫘 Target Organ**     | Renal System (Kidneys)                |
| **📅 Last Accessed**    | December 18, 2026                     |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Kidney Lesion)       |
| **📐 Image Size**       | ❓ Not specified in the source record |
| **📁 Data Format**      | ❓ Not specified in the source record |
| **👥 Demographics**     | ❓ Not specified in the source record |
| **🔄 Train/Test Split** | ❓ Not specified in the source record |

#### 📊 Dataset Composition

| Category                | Details                  |
|-------------------------|--------------------------|
| **🖼️ Total Images**     | 489                      |
| **🏥 Imaging Modality** | Computed Tomography (CT) |
| **🔐 License**          | CC BY-NC-SA              |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of kidney lesion.
- **Target Structures**: 3 label(s) in the source record (Kidney Lesion).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for kidney lesion, built for segmentation research.
- 📅 The source record dates the collection to 2021.
- 🔐 License: CC BY-NC-SA.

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
@article{heller2021state,
title={The state of the art in kidney and kidney tumor segmentation in contrast-enhanced CT imaging: Results of the KiTS19 challenge},
author={Heller, Nicholas and Isensee, Fabian and Maier-Hein, Klaus H and Hou, Xiaoshuai and Xie, Chunmei and Li, Fengyi and Nan, Yang and Mu, Guangrui and Lin, Zhiyong and Han, Miofei and others},
journal={Medical Image Analysis},
volume={67},
pages={101821},
year={2021}
}
```

---
