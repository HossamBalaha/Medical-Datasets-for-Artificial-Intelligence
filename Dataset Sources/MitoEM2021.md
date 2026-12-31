### 🧫 MitoEM2021

**Study**: Wei, et al. (2020). MitoEM Dataset: Large-Scale 3D Mitochondria Segmentation Dataset. arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                      |
|-------------------------|----------------------------------------------|
| **📛 Title**            | MitoEM2021                                   |
| **🔗 Source**           | https://mitoem.grand-challenge.org/          |
| **🧫 Target Organ**     | Cells (Mitochondria)                         |
| **📅 Last Accessed**    | December 31, 2026                            |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Mitochondria in EM volumes) |
| **📐 Image Size**       | ❓ Not specified in the source record        |
| **📁 Data Format**      | NIfTI compressed volumes (.nii.gz)           |
| **👥 Demographics**     | ❓ Not specified in the source record        |
| **🔄 Train/Test Split** | ❓ Not specified in the source record        |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 2                                     |
| **🏥 Imaging Modality** | Histopathology                        |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of mitochondria.
- **Target Structures**: 1 label(s) in the source record (Mitochondria)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2021.
- ✅ Carries voxel-level annotations for mitochondria, assembled for segmentation research.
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
@inproceedings{wei2020mitoem,
title={MitoEM Dataset: Large-scale 3D Mitochondria Instance Segmentation from EM Images},
author={D. Wei, Z. Lin, D. Franco-Barranco, N. Wendt, X. Liu, W. Yin, X. Huang, A. Gupta,
W. Jang, X. Wang,  I. Arganda-Carreras, J. Lichtman, H. Pfister},
booktitle={International Conference on Medical Image Computing and Computer Assisted Intervention},
year={2020}
}
```

---
