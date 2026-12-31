### 🗣️ TG3K

**Study**: Gong, et al. (2023). Thyroid region prior guided attention for ultrasound segmentation of thyroid nodules.
Computers in Biology and Medicine.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                |
|-------------------------|------------------------------------------------------------------------|
| **📛 Title**            | TG3K                                                                   |
| **🔗 Source**           | https://github.com/haifangong/TRFE-Net-for-thyroid-nodule-segmentation |
| **🗣️ Target Organ**     | Head and Neck (Thyroid Nodule)                                         |
| **📅 Last Accessed**    | December 31, 2026                                                      |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Thyroid nodules)                                      |
| **📐 Image Size**       | Variable (min 234 × 178 to max 325 × 193 pixels)                       |
| **📁 Data Format**      | JPEG images                                                            |
| **👥 Demographics**     | ❓ Not specified in the source record                                  |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                  |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 3,585                                 |
| **🏥 Imaging Modality** | Ultrasound                            |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of thyroid nodule.
- **Target Structures**: 1 label(s) in the source record (Thyroid Nodule)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2022.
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
@article{gong2023thyroid,
title={Thyroid region prior guided attention for ultrasound segmentation of thyroid nodules},
author={Gong, Haifan and Chen, Jiaxin and Chen, Guanqi and Li, Haofeng and Li, Guanbin and Chen, Fei},
journal={Computers in Biology and Medicine},
volume={155},
pages={106389},
year={2023},
publisher={Elsevier}
}
```

---
