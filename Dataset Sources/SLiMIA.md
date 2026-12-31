### 🧫 SLiMIA

**Study**: Blondeel, et al. (2025). The Spheroid Light Microscopy Image Atlas for morphometrical analysis of
three-dimensional cell cultures. Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                                                                                                  |
|-------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|
| **📛 Title**            | SLiMIA                                                                                                                                                   |
| **🔗 Source**           | https://figshare.com/collections/The_Spheroid_Light_Microscopy_Image_Atlas_SLiMIA_for_morphometrical_analysis_of_three_dimensional_cell_cultures/7486311 |
| **🧫 Target Organ**     | Cells and Subcellular Structures                                                                                                                         |
| **📅 Last Accessed**    | December 18, 2026                                                                                                                                        |
| **🎯 Supported Tasks**  | ✂️ Segmentation (spheroid)                                                                                                                               |
| **📐 Image Size**       | ❓ Not specified in the source record                                                                                                                    |
| **📁 Data Format**      | ❓ Not specified in the source record                                                                                                                    |
| **👥 Demographics**     | ❓ Not specified in the source record                                                                                                                    |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                                                                                                    |

#### 📊 Dataset Composition

| Category                | Details                                 |
|-------------------------|-----------------------------------------|
| **🖼️ Total Images**     | 8000                                    |
| **🏥 Imaging Modality** | Microscopy (Light-Sheet / Fluorescence) |
| **🔐 License**          | CC BY-NC-ND 4.0                         |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of spheroid.
- **Target Structures**: 1 label(s) in the source record (spheroid).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for spheroid, built for segmentation research.
- 📅 The source record dates the collection to 2025.
- 🔐 License: CC BY-NC-ND 4.0.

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
@article{blondeel2025spheroid,
title={The Spheroid Light Microscopy Image Atlas for morphometrical analysis of three-dimensional cell cultures},
author={Blondeel, Eva and Peirsman, Arne and Vermeulen, Stephanie and Piccinini, Filippo and De Vuyst, Felix and Est{\^e}v{\~a}o, Diogo and Al-Jamei, Sayida and Bedeschi, Martina and Castellani, Gastone and Cruz, T{\^a}nia and others},
journal={Scientific Data},
volume={12},
number={1},
pages={283},
year={2025},
publisher={Nature Publishing Group UK London}
}
```

---
