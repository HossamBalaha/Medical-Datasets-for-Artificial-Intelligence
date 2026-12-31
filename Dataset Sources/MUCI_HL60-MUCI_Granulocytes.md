### 🧫 MUCI_HL60 MUCI_Granulocytes

**Study**: Svoboda, et al. (2009). Generation of digital phantoms of cell nuclei and simulation of image formation in 3D
image cytometry. Cytometry Part A: The Journal of the International Society for Advancement of Cytometry.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                               |
|-------------------------|---------------------------------------|
| **📛 Title**            | MUCI_HL60 MUCI_Granulocytes           |
| **🔗 Source**           | https://cbia.fi.muni.cz/datasets/     |
| **🧫 Target Organ**     | Cells and Subcellular Structures      |
| **📅 Last Accessed**    | December 18, 2026                     |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Cells)               |
| **📐 Image Size**       | ❓ Not specified in the source record |
| **📁 Data Format**      | ❓ Not specified in the source record |
| **👥 Demographics**     | ❓ Not specified in the source record |
| **🔄 Train/Test Split** | ❓ Not specified in the source record |

#### 📊 Dataset Composition

| Category                | Details                                 |
|-------------------------|-----------------------------------------|
| **🖼️ Total Images**     | 30+30                                   |
| **🏥 Imaging Modality** | Microscopy (Light-Sheet / Fluorescence) |
| **🔐 License**          | ❓ Not specified in the source record   |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of cells.
- **Target Structures**: 1 label(s) in the source record (Cells).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for cells, built for segmentation research.
- 📅 The source record dates the collection to 2009.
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
@article{svoboda2009generation,
title={Generation of digital phantoms of cell nuclei and simulation of image formation in 3D image cytometry},
author={Svoboda, David and Kozubek, Michal and Stejskal, Stanislav},
journal={Cytometry Part A: The Journal of the International Society for Advancement of Cytometry},
volume={75},
number={6},
pages={494--509},
year={2009},
publisher={Wiley Online Library}
}
```

---
