### 🧫 NucMM-Z

**Study**: Lin, et al. (2021). NucMM Dataset: 3D Neuronal Nuclei Instance Segmentation at Sub-Cubic Millimeter Scale.
International Conference on Medical Image Computing and Computer-Assisted Intervention.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                               |
|-------------------------|---------------------------------------|
| **📛 Title**            | NucMM-Z                               |
| **🔗 Source**           | https://nucmm.grand-challenge.org/    |
| **🧫 Target Organ**     | Cells and Subcellular Structures      |
| **📅 Last Accessed**    | December 18, 2026                     |
| **🎯 Supported Tasks**  | ✂️ Instance Segmentation (nuclei)     |
| **📐 Image Size**       | ❓ Not specified in the source record |
| **📁 Data Format**      | ❓ Not specified in the source record |
| **👥 Demographics**     | ❓ Not specified in the source record |
| **🔄 Train/Test Split** | ❓ Not specified in the source record |

#### 📊 Dataset Composition

| Category                | Details                             |
|-------------------------|-------------------------------------|
| **🖼️ Total Images**     | 54                                  |
| **🏥 Imaging Modality** | Electron Microscopy (Volumetric EM) |
| **🔐 License**          | MIT                                 |

#### 🏷️ Segmentation Task Details

- **Task Type**: instance segmentation of nuclei.
- **Target Structures**: 1 label(s) in the source record (nuclei).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for nuclei, built for instance segmentation research.
- 📅 The source record dates the collection to 2021.
- 🔐 License: MIT.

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
@inproceedings{lin2021nucmm,
title={NucMM Dataset: 3D Neuronal Nuclei Instance Segmentation at Sub-Cubic Millimeter Scale},
author={Lin, Zudi and Wei, Donglai and Petkova, Mariela D and Wu, Yuelong and Ahmed, Zergham and Zou, Silin and Wendt, Nils and Boulanger-Weill, Jonathan and Wang, Xueying and Dhanyasi, Nagaraju and others},
booktitle={International Conference on Medical Image Computing and Computer-Assisted Intervention},
pages={164--174},
year={2021},
organization={Springer}
}
```

---
