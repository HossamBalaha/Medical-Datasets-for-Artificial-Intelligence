### 🩺 FDG-PET-CT-Lesions (autoPET)

**Study**: Gatidis, et al. (2022). A whole-body FDG-PET/CT Dataset with manually annotated Tumor Lesions. Scientific
Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                        |
|-------------------------|----------------------------------------------------------------|
| **📛 Title**            | FDG-PET-CT-Lesions (autoPET)                                   |
| **🔗 Source**           | https://it-portal.med.uni-muenchen.de/autopet/Autopet_v1.1.tgz |
| **🩺 Target Organ**     | Multi-region (Chest, Abdomen, Pelvis) / Whole Body             |
| **📅 Last Accessed**    | December 18, 2026                                              |
| **🎯 Supported Tasks**  | ✂️ Segmentation (tumor)                                        |
| **📐 Image Size**       | ❓ Not specified in the source record                          |
| **📁 Data Format**      | ❓ Not specified in the source record                          |
| **👥 Demographics**     | ❓ Not specified in the source record                          |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                          |

#### 📊 Dataset Composition

| Category                | Details                                           |
|-------------------------|---------------------------------------------------|
| **🖼️ Total Images**     | 1611                                              |
| **🏥 Imaging Modality** | FDG-PET/CT (Positron Emission Tomography with CT) |
| **🔐 License**          | CC-BY-NC                                          |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of tumor.
- **Target Structures**: 1 label(s) in the source record (tumor).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for tumor, built for segmentation research.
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
@article{autoPET-data,
title={A whole-body FDG-PET/CT Dataset with manually annotated Tumor Lesions},
author={Gatidis, Sergios and Hepp, Tobias and Fr{\"u}h, Marcel and La Foug{\`e}re, Christian and Nikolaou, Konstantin and Pfannenberg, Christina and Sch{\"o}lkopf, Bernhard and K{\"u}stner, Thomas and Cyran, Clemens and Rubin, Daniel},
journal={Scientific Data},
volume={9},
number={1},
pages={601},
year={2022}
}
```

---
