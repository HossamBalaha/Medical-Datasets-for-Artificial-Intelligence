### 🩺 CRAG

**Study**: Graham, et al. (2019). MILD-Net: Minimal information loss dilated network for gland instance segmentation in
colon histology images. Medical image analysis.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                              |
|-------------------------|------------------------------------------------------|
| **📛 Title**            | CRAG                                                 |
| **🔗 Source**           | https://github.com/XiaoyuZHK/CRAG-Dataset_Aug_ToCOCO |
| **🩺 Target Organ**     | Colorectal (Colorectal adenocarcinoma)               |
| **📅 Last Accessed**    | December 31, 2026                                    |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Colorectal adenoma glands)          |
| **📐 Image Size**       | ❓ Not specified in the source record                |
| **📁 Data Format**      | ❓ Not specified in the source record                |
| **👥 Demographics**     | ❓ Not specified in the source record                |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 213 histopathology images             |
| **🏥 Imaging Modality** | Histopathology                        |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of colorectal adenocarcinoma.
- **Target Structures**: 1 label(s) in the source record (Colorectal adenocarcinoma)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2019.
- ✅ Carries voxel-level annotations for colorectal adenocarcinoma, assembled for segmentation research.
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
@article{graham2019mild,
title={MILD-Net: Minimal information loss dilated network for gland instance segmentation in colon histology images},
author={Graham, Simon and Chen, Hao and Gamper, Jevgenij and Dou, Qi and Heng, Pheng-Ann and Snead, David and Tsang, Yee Wah and Rajpoot, Nasir},
journal={Medical image analysis},
volume={52},
pages={199--211},
year={2019},
publisher={Elsevier}
}
```

---
