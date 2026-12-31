### 🧫 PCMMD

**Study**: LB Andrade, et al. (2025). PCMMD: A Novel Dataset of Plasma Cells to Support the Diagnosis of Multiple
Myeloma. Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                          |
|-------------------------|--------------------------------------------------|
| **📛 Title**            | PCMMD                                            |
| **🔗 Source**           | https://data.mendeley.com/datasets/3v2nrxpr9s/1  |
| **🧫 Target Organ**     | Cells and Subcellular Structures                 |
| **📅 Last Accessed**    | December 18, 2026                                |
| **🎯 Supported Tasks**  | ✂️ Segmentation (plasma cells / non-plasma cell) |
| **📐 Image Size**       | ❓ Not specified in the source record            |
| **📁 Data Format**      | ❓ Not specified in the source record            |
| **👥 Demographics**     | ❓ Not specified in the source record            |
| **🔄 Train/Test Split** | ❓ Not specified in the source record            |

#### 📊 Dataset Composition

| Category                | Details                                 |
|-------------------------|-----------------------------------------|
| **🖼️ Total Images**     | 5567                                    |
| **🏥 Imaging Modality** | Microscopy (Light-Sheet / Fluorescence) |
| **🔐 License**          | CC BY 4.0                               |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of plasma cells, non-plasma cell.
- **Target Structures**: 2 label(s) in the source record (plasma cells, non-plasma cell).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for plasma cells, non-plasma cell, built for segmentation research.
- 📅 The source record dates the collection to 2025.
- 🔐 License: CC BY 4.0.

#### ⚠️ Usage Considerations

| Aspect                | Recommendation                                                                                                                                                                      |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Structure Balance** | The target structures differ in size and prevalence; report per-structure Dice and surface distances, not only the case-level mean.                                                 |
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
@article{lb2025pcmmd,
title={PCMMD: A Novel Dataset of Plasma Cells to Support the Diagnosis of Multiple Myeloma},
author={LB Andrade, Caio and Ferreira, Marcos V and M. Alencar, Brenno and SB Filho, Jorge L and A. Guimaraes, Matheus and Porto Cruz Moraes, Iarley and S. Lopes, Tiago J and S. dos Santos, Allan and M. dos Santos, Mariane and CS e Silva, Maria I and others},
journal={Scientific Data},
volume={12},
number={1},
pages={161},
year={2025},
publisher={Nature Publishing Group UK London}
}
```

---
