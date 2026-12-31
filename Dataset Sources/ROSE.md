### 👁️ ROSE

**Study**: Ma, et al. (2021). ROSE: A Retinal OCT-Angiography Vessel Segmentation Dataset and Unified Model. Medical
Image Analysis.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                   |
|-------------------------|-------------------------------------------|
| **📛 Title**            | ROSE                                      |
| **🔗 Source**           | https://imed.nimte.ac.cn/dataofrose.html  |
| **👁️ Target Organ**     | Retina (Fundus Vessel)                    |
| **📅 Last Accessed**    | December 31, 2026                         |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Retinal vessels on OCTA) |
| **📐 Image Size**       | ❓ Not specified in the source record     |
| **📁 Data Format**      | TIFF images (.tif)                        |
| **👥 Demographics**     | ❓ Not specified in the source record     |
| **🔄 Train/Test Split** | ❓ Not specified in the source record     |

| Category                | Details                                         |
|-------------------------|-------------------------------------------------|
| **🖼️ Total Images**     | 229                                             |
| **🏥 Imaging Modality** | Optical Coherence Tomography Angiography (OCTA) |
| **🔐 License**          | ❓ Not specified in the source record           |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of fundus vessel.
- **Target Structures**: 1 label(s) in the source record (Fundus Vessel)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2020.
- ✅ Carries voxel-level annotations for fundus vessel, assembled for segmentation research.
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
article{ma2021rose:,
title={ROSE: a retinal OCT-angiography vessel segmentation dataset and new model},
author={Ma, Yuhui and Hao, Huaying and Xie, Jianyang and Fu, Huazhu and Zhang, Jiong and Yang, Jianlong and Wang, Zhen and Liu, Jiang and Zheng, Yalin and Zhao, Yitian},
journal={IEEE Transactions on Medical Imaging},
year={2021},
volume={40},
number={3},
pages={928--939},
doi={10.1109/TMI.2020.3042802},
publisher={IEEE}
}
```

---
