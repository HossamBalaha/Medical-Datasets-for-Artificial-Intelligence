### 🧠 CrossMoDA

**Study**: Dorent, et al. (2023). CrossMoDA 2021 challenge: Benchmark of cross-modality domain adaptation techniques for
vestibular schwannoma and cochlea segmentation. Medical Image Analysis.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                               |
|-------------------------|---------------------------------------|
| **📛 Title**            | CrossMoDA                             |
| **🔗 Source**           | https://crossmoda-challenge.ml/       |
| **🧠 Target Organ**     | Central Nervous System (Brain)        |
| **📅 Last Accessed**    | December 18, 2026                     |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Tumor / Cochlea)     |
| **📐 Image Size**       | ❓ Not specified in the source record |
| **📁 Data Format**      | ❓ Not specified in the source record |
| **👥 Demographics**     | ❓ Not specified in the source record |
| **🔄 Train/Test Split** | ❓ Not specified in the source record |

#### 📊 Dataset Composition

| Category                | Details                          |
|-------------------------|----------------------------------|
| **🖼️ Total Images**     | 227                              |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI) |
| **🔐 License**          | CC BY-NC                         |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of tumor, cochlea.
- **Target Structures**: 2 label(s) in the source record (Tumor, Cochlea).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for tumor, cochlea, built for segmentation research.
- 📅 The source record dates the collection to 2023.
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

```bibtex
@article{CrossMoDA,
title={CrossMoDA 2021 challenge: Benchmark of cross-modality domain adaptation techniques for vestibular schwannoma and cochlea segmentation},
author={Dorent, Reuben and Kujawa, Aaron and Ivory, Marina and Bakas, Spyridon and Rieke, Nicola and Joutard, Samuel and Glocker, Ben and Cardoso, Jorge and Modat, Marc and Batmanghelich, Kayhan and others},
journal={Medical Image Analysis},
volume={83},
pages={102628},
year={2023}
}
```

---
