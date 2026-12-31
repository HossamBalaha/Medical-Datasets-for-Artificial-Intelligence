### 🧠 BrainPTM

**Study**: Avital, et al. (2019). Neural segmentation of seeding ROIs (sROIs) for pre-surgical brain tractography. IEEE
Transactions on Medical Imaging.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                   |
|-------------------------|-------------------------------------------|
| **📛 Title**            | BrainPTM                                  |
| **🔗 Source**           | https://brainptm-2021.grand-challenge.org |
| **🧠 Target Organ**     | Central Nervous System (Brain)            |
| **📅 Last Accessed**    | December 18, 2026                         |
| **🎯 Supported Tasks**  | ✂️ Segmentation (White matter tracts)     |
| **📐 Image Size**       | ❓ Not specified in the source record     |
| **📁 Data Format**      | ❓ Not specified in the source record     |
| **👥 Demographics**     | ❓ Not specified in the source record     |
| **🔄 Train/Test Split** | ❓ Not specified in the source record     |

#### 📊 Dataset Composition

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 75                                    |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI)      |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of white matter tracts.
- **Target Structures**: 1 label(s) in the source record (White matter tracts).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for white matter tracts, built for segmentation research.
- 📅 The source record dates the collection to 2021.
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

#### 📚 Citation

```bibtex
@article{avital2019neural,
title={Neural segmentation of seeding ROIs (sROIs) for pre-surgical brain tractography},
author={Avital, Itzik and Nelkenbaum, Ilya and Tsarfaty, Galia and Konen, Eli and Kiryati, Nahum and Mayer, Arnaldo},
journal={IEEE Transactions on Medical Imaging},
volume={39},
number={5},
pages={1655--1667},
year={2019}
}
```

---
