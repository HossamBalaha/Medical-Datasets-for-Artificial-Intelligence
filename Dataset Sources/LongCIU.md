### 🫁 LongCIU

**Study**: Carmo, et al. (2025). Manual segmentation of opacities and consolidations on CT of long COVID patients from
multiple annotators. Scientific data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                         |
|-------------------------|-----------------------------------------------------------------|
| **📛 Title**            | LongCIU                                                         |
| **🔗 Source**           | https://iro.uiowa.edu/esploro/outputs/dataset/9984632558202771  |
| **🫁 Target Organ**     | Respiratory System (Lungs / Chest)                              |
| **📅 Last Accessed**    | December 18, 2026                                               |
| **🎯 Supported Tasks**  | ✂️ Segmentation (ground glass opacities (GGO) / consolidations) |
| **📐 Image Size**       | ❓ Not specified in the source record                           |
| **📁 Data Format**      | ❓ Not specified in the source record                           |
| **👥 Demographics**     | ❓ Not specified in the source record                           |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                           |

#### 📊 Dataset Composition

| Category                | Details                  |
|-------------------------|--------------------------|
| **🖼️ Total Images**     | 90 slices                |
| **🏥 Imaging Modality** | Computed Tomography (CT) |
| **🔐 License**          | CC BY 4.0                |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of ground glass opacities (ggo), consolidations.
- **Target Structures**: 1 label(s) in the source record (ground glass opacities (GGO), consolidations).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for ground glass opacities (ggo), consolidations, built for segmentation research.
- 📅 The source record dates the collection to 2025.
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
@article{carmo2025manual,
title={Manual segmentation of opacities and consolidations on CT of long COVID patients from multiple annotators},
author={Carmo, Diedre S and Pezzulo, Alejandro A and Villacreses, Raul A and Eisenbeisz, McKenna L and Anderson, Rachel L and Dorin, Sarah E Van and Rittner, Let{\'\i}cia and Lotufo, Roberto A and Gerard, Sarah E and Reinhardt, Joseph M and others},
journal={Scientific data},
volume={12},
number={1},
pages={402},
year={2025},
publisher={Nature Publishing Group UK London}
}
```

---
