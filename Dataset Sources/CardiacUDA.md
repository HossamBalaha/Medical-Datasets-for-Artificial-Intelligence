### ❤️ CardiacUDA

**Study**: Yang, et al. (2023). GraphEcho: Graph-Driven Unsupervised Domain Adaptation for Echocardiogram Video
Segmentation. Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                            |
|-------------------------|----------------------------------------------------|
| **📛 Title**            | CardiacUDA                                         |
| **🔗 Source**           | https://github.com/xmed-lab/GraphEcho              |
| **❤️ Target Organ**     | Heart (Heart)                                      |
| **📅 Last Accessed**    | December 31, 2026                                  |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Echocardiography standard planes) |
| **📐 Image Size**       | ❓ Not specified in the source record              |
| **📁 Data Format**      | NIfTI compressed volumes (.nii.gz)                 |
| **👥 Demographics**     | ❓ Not specified in the source record              |
| **🔄 Train/Test Split** | ❓ Not specified in the source record              |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 992 echocardiography cine loops       |
| **🏥 Imaging Modality** | Ultrasound                            |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of heart.
- **Target Structures**: 5 label(s) in the source record (Heart)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2023.
- ✅ Carries voxel-level annotations for heart, assembled for segmentation research.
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
@InProceedings{Yang_2023_ICCV,
author    = {Yang, Jiewen and Ding, Xinpeng and Zheng, Ziyang and Xu, Xiaowei and Li, Xiaomeng},
title     = {GraphEcho: Graph-Driven Unsupervised Domain Adaptation for Echocardiogram Video Segmentation},
booktitle = {Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV)},
month     = {October},
year      = {2023},
pages     = {11878-11887}
}
```

---
