### 🧠 SELMA3D

**Study**: Kaltenecker, et al. (2024). Virtual reality-empowered deep-learning analysis of brain cells. Nature Methods.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                               |
|-------------------------|---------------------------------------|
| **📛 Title**            | SELMA3D                               |
| **🔗 Source**           | https://selma3d.grand-challenge.org/  |
| **🧠 Target Organ**     | Central Nervous System (Brain)        |
| **📅 Last Accessed**    | December 18, 2026                     |
| **🎯 Supported Tasks**  | ✂️ Segmentation (neural activity)     |
| **📐 Image Size**       | ❓ Not specified in the source record |
| **📁 Data Format**      | ❓ Not specified in the source record |
| **👥 Demographics**     | ❓ Not specified in the source record |
| **🔄 Train/Test Split** | ❓ Not specified in the source record |

#### 📊 Dataset Composition

| Category                | Details                                 |
|-------------------------|-----------------------------------------|
| **🖼️ Total Images**     | 92                                      |
| **🏥 Imaging Modality** | Microscopy (Light-Sheet / Fluorescence) |
| **🔐 License**          | CC-BY-NC                                |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of neural activity.
- **Target Structures**: 1 label(s) in the source record (neural activity).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for neural activity, built for segmentation research.
- 📅 The source record dates the collection to 2024.
- 🔐 License: CC-BY-NC.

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

#### 📚 Citation

```bibtex
@article{SELMA3D-1,
title={Virtual reality-empowered deep-learning analysis of brain cells},
author={Kaltenecker, Doris and Al-Maskari, Rami and Negwer, Moritz and Hoeher, Luciano and Kofler, Florian and Zhao, Shan and Todorov, Mihail and Rong, Zhouyi and Paetzold, Johannes Christian and Wiestler, Benedikt and others},
journal={Nature Methods},
volume={21},
number={7},
pages={1306--1315},
year={2024}
}
```

---
