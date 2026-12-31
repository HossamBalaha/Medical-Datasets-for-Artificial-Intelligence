### 🗣️ TN3K

**Study**: Gong, et al. (2021). Multi-Task Learning for Thyroid Nodule Segmentation with Thyroid Region Prior. IEEE
International Symposium on Biomedical Imaging (ISBI).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                |
|-------------------------|------------------------------------------------------------------------|
| **📛 Title**            | TN3K                                                                   |
| **🔗 Source**           | https://github.com/haifangong/TRFE-Net-for-thyroid-nodule-segmentation |
| **🗣️ Target Organ**     | Head and Neck (Thyroid Nodule)                                         |
| **📅 Last Accessed**    | December 31, 2026                                                      |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Thyroid nodules)                                      |
| **📐 Image Size**       | Variable (min 216 × 217 to max 1463 × 771 pixels)                      |
| **📁 Data Format**      | JPEG images                                                            |
| **👥 Demographics**     | ❓ Not specified in the source record                                  |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                  |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 3,493                                 |
| **🏥 Imaging Modality** | Ultrasound                            |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of thyroid nodule.
- **Target Structures**: 1 label(s) in the source record (Thyroid Nodule)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2021.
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
@inproceedings{gong2021multi,
title={Multi-task learning for thyroid nodule segmentation with thyroid region prior},
author={Gong, Haifan and Chen, Guanqi and Wang, Ranran and Xie, Xiang and Mao, Mingzhi and Yu, Yizhou and Chen, Fei and Li, Guanbin},
booktitle={2021 IEEE 18th international symposium on biomedical imaging (ISBI)},
pages={257--261},
year={2021},
organization={IEEE}
}
```

---
