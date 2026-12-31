### 🫘 CT2USforKidneySeg

**Study**: Song, et al. (2022). CT2US: Cross-modal transfer learning for kidney segmentation in ultrasound images with
synthesized data. Ultrasonics.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                             |
|-------------------------|---------------------------------------------------------------------|
| **📛 Title**            | CT2USforKidneySeg                                                   |
| **🔗 Source**           | https://www.sciencedirect.com/science/article/pii/S0041624X22000191 |
| **🫘 Target Organ**     | Renal System (Kidneys)                                              |
| **📅 Last Accessed**    | December 18, 2026                                                   |
| **🎯 Supported Tasks**  | ✂️ Segmentation (kidney)                                            |
| **📐 Image Size**       | ❓ Not specified in the source record                               |
| **📁 Data Format**      | ❓ Not specified in the source record                               |
| **👥 Demographics**     | ❓ Not specified in the source record                               |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                               |

#### 📊 Dataset Composition

| Category                | Details                    |
|-------------------------|----------------------------|
| **🖼️ Total Images**     | 4586                       |
| **🏥 Imaging Modality** | Medical Ultrasound Imaging |
| **🔐 License**          | GPL 2                      |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of kidney.
- **Target Structures**: 1 label(s) in the source record (kidney).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for kidney, built for segmentation research.
- 📅 The source record dates the collection to 2020.
- 🔐 License: GPL 2.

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
@article{song2022ct2us,
title={CT2US: Cross-modal transfer learning for kidney segmentation in ultrasound images with synthesized data},
author={Song, Yuxin and Zheng, Jing and Lei, Long and Ni, Zhipeng and Zhao, Baoliang and Hu, Ying},
journal={Ultrasonics},
volume={122},
pages={106706},
year={2022}
}
```

---
