### 🧫 MonuSeg

**Study**: Dinh, et al. (2021). Breast tumor cell nuclei segmentation in histopathology images using efficientunet++ and
multi-organ transfer learning. Journal of Korea Multimedia Society.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                               |
|-------------------------|---------------------------------------|
| **📛 Title**            | MonuSeg                               |
| **🔗 Source**           | https://monuseg.grand-challenge.org/  |
| **🧫 Target Organ**     | Cells and Subcellular Structures      |
| **📅 Last Accessed**    | December 18, 2026                     |
| **🎯 Supported Tasks**  | ✂️ Segmentation (tumor cell nuclei)   |
| **📐 Image Size**       | ❓ Not specified in the source record |
| **📁 Data Format**      | ❓ Not specified in the source record |
| **👥 Demographics**     | ❓ Not specified in the source record |
| **🔄 Train/Test Split** | ❓ Not specified in the source record |

#### 📊 Dataset Composition

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | Unknown                               |
| **🏥 Imaging Modality** | Histopathology (H&E Stained Slides)   |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of tumor cell nuclei.
- **Target Structures**: 1 label(s) in the source record (tumor cell nuclei).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for tumor cell nuclei, built for segmentation research.
- 📅 The source record dates the collection to 2018.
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
@article{dinh2021breast,
title={Breast tumor cell nuclei segmentation in histopathology images using efficientunet++ and multi-organ transfer learning},
author={Dinh, Tuan Le and Kwon, Seong-Geun and Lee, Suk-Hwan and Kwon, Ki-Ryong},
journal={Journal of Korea Multimedia Society},
volume={24},
number={8},
pages={1000--1011},
year={2021}
}
```

---
