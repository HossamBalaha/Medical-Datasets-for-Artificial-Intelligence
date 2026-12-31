### 🩺 Endoscapes2023

**Study**: Mascagni, et al. (2025). Endoscapes, a critical view of safety and surgical scene segmentation dataset for
laparoscopic cholecystectomy. Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                                                                    |
|-------------------------|----------------------------------------------------------------------------------------------------------------------------|
| **📛 Title**            | Endoscapes2023                                                                                                             |
| **🔗 Source**           | https://github.com/CAMMA-public/Endoscapes                                                                                 |
| **🧬 Target Organ**     | Abdominal Region (Multi-organ)                                                                                             |
| **📅 Last Accessed**    | December 18, 2026                                                                                                          |
| **🎯 Supported Tasks**  | ✂️ Segmentation (semantic segmentation (4 anatomical structures / 1 descriptor of surgical dissection / and 1 tool class)) |
| **📐 Image Size**       | ❓ Not specified in the source record                                                                                      |
| **📁 Data Format**      | ❓ Not specified in the source record                                                                                      |
| **👥 Demographics**     | ❓ Not specified in the source record                                                                                      |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                                                                      |

#### 📊 Dataset Composition

| Category                | Details               |
|-------------------------|-----------------------|
| **🖼️ Total Images**     | 201                   |
| **🏥 Imaging Modality** | White-Light Endoscopy |
| **🔐 License**          | CC BY-NC-SA 4.0       |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of semantic segmentation (4 anatomical structures, 1 descriptor of surgical dissection,
  and 1 tool class).
- **Target Structures**: 6 label(s) in the source record (semantic segmentation (4 anatomical structures, 1 descriptor
  of surgical dissection, and 1 tool class)).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for semantic segmentation (4 anatomical structures, 1 descriptor of surgical
  dissection, and 1 tool class), built for segmentation research.
- 📅 The source record dates the collection to 2025.
- 🔐 License: CC BY-NC-SA 4.0.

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
@article{mascagni2025endoscapes,
title={Endoscapes, a critical view of safety and surgical scene segmentation dataset for laparoscopic cholecystectomy},
author={Mascagni, Pietro and Alapatt, Deepak and Murali, Aditya and Vardazaryan, Armine and Garcia, Alain and Okamoto, Nariaki and Costamagna, Guido and Mutter, Didier and Marescaux, Jacques and Dallemagne, Bernard and others},
journal={Scientific Data},
volume={12},
number={1},
pages={331},
year={2025},
publisher={Nature Publishing Group UK London}
}
```

---
