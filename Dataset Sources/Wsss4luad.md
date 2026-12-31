### 🫁 Wsss4luad

**Study**: Han, et al. (2022). Multi-layer pseudo-supervision for histopathology tissue semantic segmentation using
patch-level classification labels. Medical Image Analysis.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                |
|-------------------------|----------------------------------------|
| **📛 Title**            | Wsss4luad                              |
| **🔗 Source**           | https://wsss4luad.grand-challenge.org/ |
| **🫁 Target Organ**     | Respiratory System (Lungs / Chest)     |
| **📅 Last Accessed**    | December 18, 2026                      |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Lung adenocarcinoma)  |
| **📐 Image Size**       | ❓ Not specified in the source record  |
| **📁 Data Format**      | ❓ Not specified in the source record  |
| **👥 Demographics**     | ❓ Not specified in the source record  |
| **🔄 Train/Test Split** | ❓ Not specified in the source record  |

#### 📊 Dataset Composition

| Category                | Details                             |
|-------------------------|-------------------------------------|
| **🖼️ Total Images**     | 63                                  |
| **🏥 Imaging Modality** | Histopathology (H&E Stained Slides) |
| **🔐 License**          | CC BY 4.0                           |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of lung adenocarcinoma.
- **Target Structures**: 1 label(s) in the source record (Lung adenocarcinoma).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for lung adenocarcinoma, built for segmentation research.
- 📅 The source record dates the collection to 2022.
- 🔐 License: CC BY 4.0.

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
@article{han2022multi,
title={Multi-layer pseudo-supervision for histopathology tissue semantic segmentation using patch-level classification labels},
author={Han, Chu and Lin, Jiatai and Mai, Jinhai and Wang, Yi and Zhang, Qingling and Zhao, Bingchao and Chen, Xin and Pan, Xipeng and Shi, Zhenwei and Xu, Zeyan and others},
journal={Medical Image Analysis},
volume={80},
pages={102487},
year={2022}
}
```

---
