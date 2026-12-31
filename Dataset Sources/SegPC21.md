### 🧫 SegPC21

**Study**: Gupta, et al. (2020). GCTI-SN: Geometry-Inspired Chemical and Tissue Invariant Segmentation Network for
Multi-Organ Segmentation. IEEE International Symposium on Biomedical Imaging (ISBI).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                            |
|-------------------------|----------------------------------------------------|
| **📛 Title**            | SegPC21                                            |
| **🔗 Source**           | https://segpc-2021.grand-challenge.org/SegPC-2021/ |
| **🧫 Target Organ**     | Cells (Myeloma)                                    |
| **📅 Last Accessed**    | December 31, 2026                                  |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Multiple myeloma plasma cells)    |
| **📐 Image Size**       | ❓ Not specified in the source record              |
| **📁 Data Format**      | BMP images (.bmp)                                  |
| **👥 Demographics**     | ❓ Not specified in the source record              |
| **🔄 Train/Test Split** | ❓ Not specified in the source record              |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 498                                   |
| **🏥 Imaging Modality** | Microscopy                            |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of myeloma.
- **Target Structures**: 2 label(s) in the source record (Myeloma)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2021.
- ✅ Carries voxel-level annotations for myeloma, assembled for segmentation research.
- 🔐 License: ❓ Not specified in the source record.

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
@article{gupta2020gcti,
title={GCTI-SN: Geometry-inspired chemical and tissue invariant stain normalization of microscopic medical images},
author={Gupta, Anubha and Duggal, Rahul and Gehlot, Shiv and Gupta, Ritu and Mangal, Anvit and Kumar, Lalit and Thakkar, Nisarg and Satpathy, Devprakash},
journal={Medical Image Analysis},
volume={65},
pages={101788},
year={2020},
publisher={Elsevier}
}
```

---
