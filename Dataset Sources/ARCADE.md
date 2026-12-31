### 🩸 ARCADE

**Study**: Popov, et al. (2024). Dataset for Automatic Region-based Coronary Artery Disease Diagnostics Using X-Ray
Angiography Images. Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                 |
|-------------------------|-----------------------------------------|
| **📛 Title**            | ARCADE                                  |
| **🔗 Source**           | https://doi.org/10.5281/zenodo.10390295 |
| **🩸 Target Organ**     | Vascular System (Arteries and Veins)    |
| **📅 Last Accessed**    | December 18, 2026                       |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Vessel)                |
| **📐 Image Size**       | ❓ Not specified in the source record   |
| **📁 Data Format**      | ❓ Not specified in the source record   |
| **👥 Demographics**     | ❓ Not specified in the source record   |
| **🔄 Train/Test Split** | ❓ Not specified in the source record   |

#### 📊 Dataset Composition

| Category                | Details                    |
|-------------------------|----------------------------|
| **🖼️ Total Images**     | 1500                       |
| **🏥 Imaging Modality** | Radiographic X-ray Imaging |
| **🔐 License**          | CC Zero v1.0 Universal     |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of vessel.
- **Target Structures**: 26 label(s) in the source record (Vessel).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for vessel, built for segmentation research.
- 📅 The source record dates the collection to 2023.
- 🔐 License: CC Zero v1.0 Universal.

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
@article{popov2024dataset,
title={Dataset for Automatic Region-based Coronary Artery Disease Diagnostics Using X-Ray Angiography Images},
author={Popov, Maxim and Amanturdieva, Akmaral and Zhaksylyk, Nuren and Alkanov, Alsabir and Saniyazbekov, Adilbek and Aimyshev, Temirgali and Ismailov, Eldar and Bulegenov, Ablay and Kuzhukeyev, Arystan and Kulanbayeva, Aizhan and others},
journal={Scientific Data},
volume={11},
number={1},
pages={20},
year={2024}
}
```

---
