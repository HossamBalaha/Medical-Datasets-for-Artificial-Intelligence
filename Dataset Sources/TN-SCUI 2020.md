### 🗣️ TN-SCUI 2020

**Study**: Zhou, et al. (2020). Thyroid Nodule Segmentation and Classification in Ultrasound Images. IEEE International
Ultrasonics Symposium (IUS).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                          |
|-------------------------|--------------------------------------------------|
| **📛 Title**            | TN-SCUI 2020                                     |
| **🔗 Source**           | https://tn-scui2020.grand-challenge.org/Home/    |
| **🗣️ Target Organ**     | Head and Neck (Thyroid Nodule)                   |
| **📅 Last Accessed**    | December 31, 2026                                |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Thyroid nodules)                |
| **📐 Image Size**       | Variable (min 335 × 504 to max 719 × 863 pixels) |
| **📁 Data Format**      | ❓ Not specified in the source record            |
| **👥 Demographics**     | ❓ Not specified in the source record            |
| **🔄 Train/Test Split** | ❓ Not specified in the source record            |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 4,554                                 |
| **🏥 Imaging Modality** | Ultrasound                            |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of thyroid nodule.
- **Target Structures**: 1 label(s) in the source record (Thyroid Nodule)

#### 💡 Usage Notes

- 📅 The source record dates the collection to May 2020.
- ✅ Carries voxel-level annotations for thyroid nodule, assembled for segmentation research.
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
@misc{zhou2020thyroid,
title        = {Thyroid Nodule Segmentation and Classification in Ultrasound Images},
author       = {Zhou, Jianqiao and Jia, Xiaohong and Ni, Dong and Noble, Alison and Huang, Ruobing and Tan, Tao and Van, Manh The},
year         = 2020,
month        = mar,
publisher    = {Zenodo},
doi          = {10.5281/zenodo.3715942},
url          = {https://doi.org/10.5281/zenodo.3715942}
}
```

---
