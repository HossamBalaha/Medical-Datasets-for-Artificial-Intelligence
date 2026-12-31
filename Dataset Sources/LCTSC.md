### 🫁 LCTSC

**Study**: Yang, et al. (2018). Autosegmentation for thoracic radiation treatment planning: a grand challenge at
AAPM 2017. Medical physics.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                   |
|-------------------------|-----------------------------------------------------------|
| **📛 Title**            | LCTSC                                                     |
| **🔗 Source**           | https://doi.org/10.7937/K9/TCIA.2017.3R3FVZ08             |
| **🫁 Target Organ**     | Respiratory System (Lungs / Chest)                        |
| **📅 Last Accessed**    | December 18, 2026                                         |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Esophagus / Heart / Lungs / Spinal cord) |
| **📐 Image Size**       | ❓ Not specified in the source record                     |
| **📁 Data Format**      | ❓ Not specified in the source record                     |
| **👥 Demographics**     | ❓ Not specified in the source record                     |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                     |

#### 📊 Dataset Composition

| Category                | Details                  |
|-------------------------|--------------------------|
| **🖼️ Total Images**     | 60                       |
| **🏥 Imaging Modality** | Computed Tomography (CT) |
| **🔐 License**          | CC BY 3.0                |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of esophagus, heart, lungs, spinal cord.
- **Target Structures**: 4 label(s) in the source record (Esophagus, Heart, Lungs, Spinal cord).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for esophagus, heart, lungs, spinal cord, built for segmentation research.
- 📅 The source record dates the collection to 2020.
- 🔐 License: CC BY 3.0.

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
@article{LCTSC,
title={Autosegmentation for thoracic radiation treatment planning: a grand challenge at AAPM 2017},
author={Yang, Jinzhong and Veeraraghavan, Harini and Armato III, Samuel G and Farahani, Keyvan and Kirby, Justin S and Kalpathy-Kramer, Jayashree and van Elmpt, Wouter and Dekker, Andre and Han, Xiao and Feng, Xue and others},
journal={Medical physics},
volume={45},
number={10},
pages={4568--4581},
year={2018}
}
```

---
