### 👁️ AMD-SD

**Study**: Hu, et al. (2024). AMD-SD: An Optical Coherence Tomography Image Dataset for wet AMD Lesions Segmentation.
Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                            |
|-------------------------|----------------------------------------------------|
| **📛 Title**            | AMD-SD                                             |
| **🔗 Source**           | https://www.nature.com/articles/s41597-024-03844-6 |
| **👁️ Target Organ**     | Retina                                             |
| **📅 Last Accessed**    | December 31, 2026                                  |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Drusen)                           |
| **📐 Image Size**       | 1140 × 380 pixels                                  |
| **📁 Data Format**      | ❓ Not specified in the source record              |
| **👥 Demographics**     | ❓ Not specified in the source record              |
| **🔄 Train/Test Split** | ❓ Not specified in the source record              |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 3,049 OCT volumes                     |
| **🏥 Imaging Modality** | Optical Coherence Tomography (OCT)    |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of the recorded target structures.
- **Target Structures**: As defined in the source record

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2024.
- ✅ Carries voxel-level annotations for retina, assembled for segmentation research.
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
@article{hu2024amd,
title={AMD-SD: An Optical Coherence Tomography Image Dataset for wet AMD Lesions Segmentation},
author={Hu, Yunwei and Gao, Yundi and Gao, Weihao and Luo, Wenbin and Yang, Zhongyi and Xiong, Fen and Chen, Zidan and Lin, Yucai and Xia, Xinjing and Yin, Xiaolong and others},
journal={Scientific Data},
volume={11},
number={1},
pages={1014},
year={2024},
publisher={Nature Publishing Group UK London}
}
```

---
