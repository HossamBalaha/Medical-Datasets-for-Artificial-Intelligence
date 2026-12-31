### 🧫 NIS3D

**Study**: Zheng, et al. (2023). Nis3d: A completely annotated benchmark for dense 3d nuclei image segmentation.
Advances in Neural Information Processing Systems.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                               |
|-------------------------|---------------------------------------|
| **📛 Title**            | NIS3D                                 |
| **🔗 Source**           | https://zenodo.org/records/11456029   |
| **🧫 Target Organ**     | Cells and Subcellular Structures      |
| **📅 Last Accessed**    | December 18, 2026                     |
| **🎯 Supported Tasks**  | ✂️ Segmentation (nuclei)              |
| **📐 Image Size**       | ❓ Not specified in the source record |
| **📁 Data Format**      | ❓ Not specified in the source record |
| **👥 Demographics**     | ❓ Not specified in the source record |
| **🔄 Train/Test Split** | ❓ Not specified in the source record |

#### 📊 Dataset Composition

| Category                | Details                                 |
|-------------------------|-----------------------------------------|
| **🖼️ Total Images**     | 22000                                   |
| **🏥 Imaging Modality** | Microscopy (Light-Sheet / Fluorescence) |
| **🔐 License**          | CC BY 4.0                               |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of nuclei.
- **Target Structures**: 1 label(s) in the source record (nuclei).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for nuclei, built for segmentation research.
- 📅 The source record dates the collection to 2023.
- 🔐 License: CC BY 4.0.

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
@article{zheng2023nis3d,
title={Nis3d: A completely annotated benchmark for dense 3d nuclei image segmentation},
author={Zheng, Wei and Peng, Cheng and Hou, Zeyuan and Lyu, Boyu and Wang, Mengfan and Mi, Xuelong and Qiao, Shuoxuan and Wan, Yinan and Yu, Guoqiang},
journal={Advances in Neural Information Processing Systems},
volume={36},
pages={4741--4752},
year={2023}
}
```

---
