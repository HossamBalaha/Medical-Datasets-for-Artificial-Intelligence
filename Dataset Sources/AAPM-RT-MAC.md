### 🗣️ AAPM-RT-MAC

**Study**: Cardenas, et al. (2020). Head and neck cancer patient images for determining auto-segmentation accuracy in
T2-weighted magnetic resonance imaging through expert manual segmentations. Medical physics.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                      |
|-------------------------|--------------------------------------------------------------|
| **📛 Title**            | AAPM-RT-MAC                                                  |
| **🔗 Source**           | https://www.cancerimagingarchive.net/collection/aapm-rt-mac/ |
| **🗣️ Target Organ**     | Head and Neck (Salivary glands, Lymph Nodes)                 |
| **📅 Last Accessed**    | December 31, 2026                                            |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Head and neck organs at risk)               |
| **📐 Image Size**       | ❓ Not specified in the source record                        |
| **📁 Data Format**      | DICOM (.dcm)                                                 |
| **👥 Demographics**     | ❓ Not specified in the source record                        |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                        |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 55 MRI cases (8 structures contoured) |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI)      |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of salivary glands, lymph nodes.
- **Target Structures**: 8 label(s) in the source record (Salivary glands, Lymph Nodes)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2020.
- ✅ Carries voxel-level annotations for salivary glands, lymph nodes, assembled for segmentation research.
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
@article{cardenas2020head,
title={Head and neck cancer patient images for determining auto-segmentation accuracy in T2-weighted magnetic resonance imaging through expert manual segmentations},
author={Cardenas, Carlos E and Mohamed, Abdallah SR and Yang, Jinzhong and Gooding, Mark and Veeraraghavan, Harini and Kalpathy-Cramer, Jayashree and Ng, Sweet Ping and Ding, Yao and Wang, Jihong and Lai, Stephen Y and others},
journal={Medical physics},
volume={47},
number={5},
pages={2317--2322},
year={2020},
publisher={Wiley Online Library}
}
```

---
