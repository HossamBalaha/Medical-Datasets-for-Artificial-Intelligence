### 🩺 LapEx

**Study**: Derath\'e, et al. (2025). LapEx: A new multimodal dataset for context recognition and practice assessment in
laparoscopic surgery. Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                         |
|-------------------------|-----------------------------------------------------------------|
| **📛 Title**            | LapEx                                                           |
| **🔗 Source**           | https://doi.org/10.57745/1F0UBU                                 |
| **🧬 Target Organ**     | Abdominal Region (Multi-organ)                                  |
| **📅 Last Accessed**    | December 18, 2026                                               |
| **🎯 Supported Tasks**  | ✂️ Segmentation (semantic segmentation (11 instruments/organs)) |
| **📐 Image Size**       | ❓ Not specified in the source record                           |
| **📁 Data Format**      | ❓ Not specified in the source record                           |
| **👥 Demographics**     | ❓ Not specified in the source record                           |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                           |

#### 📊 Dataset Composition

| Category                | Details                           |
|-------------------------|-----------------------------------|
| **🖼️ Total Images**     | 30                                |
| **🏥 Imaging Modality** | White-Light Endoscopy             |
| **🔐 License**          | Custom Dataset Terms (restricted) |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of semantic segmentation (11 instruments/organs).
- **Target Structures**: 11 label(s) in the source record (semantic segmentation (11 instruments/organs)).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for semantic segmentation (11 instruments/organs), built for segmentation research.
- 📅 The source record dates the collection to 2025.
- 🔐 License: Custom Dataset Terms (restricted).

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
@article{derathe2025lapex,
title={LapEx: A new multimodal dataset for context recognition and practice assessment in laparoscopic surgery},
author={Derath{\'e}, Arthur and Reche, Fabian and Guy, Sylvain and Charri{\`e}re, Katia and Trilling, Bertrand and Jannin, Pierre and Moreau-Gaudry, Alexandre and Gibaud, Bernard and Voros, Sandrine},
journal={Scientific Data},
volume={12},
number={1},
pages={342},
year={2025},
publisher={Nature Publishing Group UK London}
}
```

---
