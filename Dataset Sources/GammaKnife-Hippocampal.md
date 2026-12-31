### 🧠 GammaKnife-Hippocampal

**Study**: Porter, et al. (2020). Hippocampus segmentation on noncontrast CT using deep learning. Medical physics.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                               |
|-------------------------|---------------------------------------|
| **📛 Title**            | GammaKnife-Hippocampal                |
| **🔗 Source**           | https://doi.org/10.7937/Q967-X166     |
| **🧠 Target Organ**     | Central Nervous System (Brain)        |
| **📅 Last Accessed**    | December 18, 2026                     |
| **🎯 Supported Tasks**  | ✂️ Segmentation (brain organ)         |
| **📐 Image Size**       | ❓ Not specified in the source record |
| **📁 Data Format**      | ❓ Not specified in the source record |
| **👥 Demographics**     | ❓ Not specified in the source record |
| **🔄 Train/Test Split** | ❓ Not specified in the source record |

#### 📊 Dataset Composition

| Category                | Details                                                         |
|-------------------------|-----------------------------------------------------------------|
| **🖼️ Total Images**     | 390 and 3868 (the source list records these across its entries) |
| **🏥 Imaging Modality** | Computed Tomography (CT) and Magnetic Resonance Imaging (MRI)   |
| **🔐 License**          | TCIA Restricted                                                 |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of brain organ.
- **Target Structures**: 1 label(s) in the source record (brain organ).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for brain organ, built for segmentation research.
- 📅 The source record dates the collection to 2020.
- 🔐 License: TCIA Restricted.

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
@article{porter2020hippocampus,
title={Hippocampus segmentation on noncontrast CT using deep learning},
author={Porter, Evan and Fuentes, Patricia and Siddiqui, Zaid and Thompson, Andrew and Levitin, Ronald and Solis, David and Myziuk, Nick and Guerrero, Thomas},
journal={Medical physics},
volume={47},
number={7},
pages={2950--2961},
year={2020}
}
```

---
