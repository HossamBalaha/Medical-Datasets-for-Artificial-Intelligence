### 🧫 NeurIPS CellSeg

**Study**: Ma, et al. (2024). The multimodality cell segmentation challenge: toward universal solutions. Nature Methods.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                        |
|-------------------------|------------------------------------------------|
| **📛 Title**            | NeurIPS CellSeg                                |
| **🔗 Source**           | https://neurips22-cellseg.grand-challenge.org/ |
| **🧫 Target Organ**     | Cells and Subcellular Structures               |
| **📅 Last Accessed**    | December 18, 2026                              |
| **🎯 Supported Tasks**  | ✂️ Segmentation (cells)                        |
| **📐 Image Size**       | ❓ Not specified in the source record          |
| **📁 Data Format**      | ❓ Not specified in the source record          |
| **👥 Demographics**     | ❓ Not specified in the source record          |
| **🔄 Train/Test Split** | ❓ Not specified in the source record          |

#### 📊 Dataset Composition

| Category                | Details                                 |
|-------------------------|-----------------------------------------|
| **🖼️ Total Images**     | 1000                                    |
| **🏥 Imaging Modality** | Microscopy (Light-Sheet / Fluorescence) |
| **🔐 License**          | CC BY-NC-ND                             |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of cells.
- **Target Structures**: 1 label(s) in the source record (cells).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for cells, built for segmentation research.
- 📅 The source record dates the collection to 2024.
- 🔐 License: CC BY-NC-ND.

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
@article{NeurIPS-CellSeg,
title = {The multimodality cell segmentation challenge: toward universal solutions},
volume = {21},
number = {6},
journal = {Nature Methods},
publisher = {Springer Science and Business Media LLC},
author = {Ma, Jun and Xie, Ronald and Ayyadhury, Shamini and Ge, Cheng and Gupta, Anubha and Gupta, Ritu and Gu, Song and Zhang, Yao and Lee, Gihun and Kim, Joonkee and Lou, Wei and Li, Haofeng and Upschulte, Eric and Dickscheid, Timo and de Almeida, José Guilherme and Wang, Yixin and Han, Lin and Yang, Xin and Labagnara, Marco and Gligorovski, Vojislav and Scheder, Maxime and Rahi, Sahand Jamal and Kempster, Carly and Pollitt, Alice and Espinosa, Leon and Mignot, T\^am and Middeke, Jan Moritz and Eckardt, Jan-Niklas and Li, Wangkai and Li, Zhaoyang and Cai, Xiaochen and Bai, Bizhe and Greenwald, Noah F. and Van Valen, David and Weisbart, Erin and Cimini, Beth A. and Cheung, Trevor and Br\"{u}ck, Oscar and Bader, Gary D. and Wang, Bo},
year = {2024},
pages = {1103–1113}
}
```

---
