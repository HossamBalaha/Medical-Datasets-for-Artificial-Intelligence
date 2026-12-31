### 🩺 GlaS: Gland Segmentation in Colon Histology Images (MICCAI 2015)

**Study**: Sirinukunwattana, et al. (2017). Gland segmentation in colon histology images: The glas challenge contest.
Medical image analysis.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                  |
|-------------------------|--------------------------------------------------------------------------|
| **📛 Title**            | GlaS: Gland Segmentation in Colon Histology Images (MICCAI 2015)         |
| **🔗 Source**           | https://www.kaggle.com/datasets/sani84/glasmiccai2015-gland-segmentation |
| **🩺 Target Organ**     | Gastrointestinal Tract (Colon)                                           |
| **📅 Last Accessed**    | December 18, 2026                                                        |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Gland)                                                  |
| **📐 Image Size**       | ❓ Not specified in the source record                                    |
| **📁 Data Format**      | ❓ Not specified in the source record                                    |
| **👥 Demographics**     | ❓ Not specified in the source record                                    |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                    |

#### 📊 Dataset Composition

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 165                                   |
| **🏥 Imaging Modality** | Histopathology (H&E Stained Slides)   |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of gland.
- **Target Structures**: 1 label(s) in the source record (Gland).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for gland, built for segmentation research.
- 📅 The source record dates the collection to 2015.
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
@article{sirinukunwattana2017gland,
title={Gland segmentation in colon histology images: The glas challenge contest},
author={Sirinukunwattana, Korsuk and Pluim, Josien PW and Chen, Hao and Qi, Xiaojuan and Heng, Pheng-Ann and Guo, Yun Bo and Wang, Li Yang and Matuszewski, Bogdan J and Bruni, Elia and Sanchez, Urko and others},
journal={Medical image analysis},
volume={35},
pages={489--502},
year={2017}
}
```

---
