### 🦴 CRASS12

**Study**: Hogeweg, et al. (2012). Clavicle segmentation in chest radiographs. Medical image analysis.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                              |
|-------------------------|------------------------------------------------------|
| **📛 Title**            | CRASS12                                              |
| **🔗 Source**           | https://crass.grand-challenge.org/Details/           |
| **🦴 Target Organ**     | Bone (Neck)                                          |
| **📅 Last Accessed**    | December 31, 2026                                    |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Clavicles)                          |
| **📐 Image Size**       | Variable (min 1560 × 1520 to max 1768 × 1812 pixels) |
| **📁 Data Format**      | ❓ Not specified in the source record                |
| **👥 Demographics**     | ❓ Not specified in the source record                |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 284 chest radiographs                 |
| **🏥 Imaging Modality** | X-ray                                 |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of neck.
- **Target Structures**: 1 label(s) in the source record (Neck)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2012.
- ✅ Carries voxel-level annotations for neck, assembled for segmentation research.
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
@article{hogeweg2012clavicle,
title={Clavicle segmentation in chest radiographs},
author={Hogeweg, Laurens and S{\'a}nchez, Clara I and de Jong, Pim A and Maduskar, Pragnya and van Ginneken, Bram},
journal={Medical image analysis},
volume={16},
number={8},
pages={1490--1502},
year={2012},
publisher={Elsevier}
}
```

---
