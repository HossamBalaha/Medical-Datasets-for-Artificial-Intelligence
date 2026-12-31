### 🧫 MUCIC_Colon Tissue

**Study**: Svoboda, et al. (2011). Generation of 3D digital phantoms of colon tissue. Image Analysis and Recognition:
8th International Conference, ICIAR 2011, Burnaby, BC, Canada, June 22-24, 2011. Proceedings, Part II 8.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                               |
|-------------------------|---------------------------------------|
| **📛 Title**            | MUCIC_Colon Tissue                    |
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
| **🖼️ Total Images**     | 30                                      |
| **🏥 Imaging Modality** | Microscopy (Light-Sheet / Fluorescence) |
| **🔐 License**          | ❓ Not specified in the source record   |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of cells.
- **Target Structures**: 1 label(s) in the source record (Cells).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for cells, built for segmentation research.
- 📅 The source record dates the collection to 2011.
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
@inproceedings{svoboda2011generation,
title={Generation of 3D digital phantoms of colon tissue},
author={Svoboda, David and Homola, Ond{\v{r}}ej and Stejskal, Stanislav},
booktitle={Image Analysis and Recognition: 8th International Conference, ICIAR 2011, Burnaby, BC, Canada, June 22-24, 2011. Proceedings, Part II 8},
pages={31--39},
year={2011},
organization={Springer}
}
```

---
