### 🧫 PanNuke

**Study**: Gamper, et al. (2019). Pannuke: an open pan-cancer histology dataset for nuclei instance segmentation and
classification. Digital Pathology: 15th European Congress, ECDP 2019, Warwick, UK, April 10--13, 2019, Proceedings 15.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                               |
|-------------------------|---------------------------------------------------------------------------------------|
| **📛 Title**            | PanNuke                                                                               |
| **🔗 Source**           | https://www.kaggle.com/datasets/andrewmvd/cancer-inst-segmentation-and-classification |
| **🧫 Target Organ**     | Cells and Subcellular Structures                                                      |
| **📅 Last Accessed**    | December 18, 2026                                                                     |
| **🎯 Supported Tasks**  | ✂️ Instance Segmentation (nuclei)                                                     |
| **📐 Image Size**       | ❓ Not specified in the source record                                                 |
| **📁 Data Format**      | ❓ Not specified in the source record                                                 |
| **👥 Demographics**     | ❓ Not specified in the source record                                                 |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                                 |

#### 📊 Dataset Composition

| Category                | Details                             |
|-------------------------|-------------------------------------|
| **🖼️ Total Images**     | 20000                               |
| **🏥 Imaging Modality** | Histopathology (H&E Stained Slides) |
| **🔐 License**          | CC BY-NC-SA 4.0                     |

#### 🏷️ Segmentation Task Details

- **Task Type**: instance segmentation of nuclei.
- **Target Structures**: 1 label(s) in the source record (nuclei).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for nuclei, built for instance segmentation research.
- 📅 The source record dates the collection to 2021.
- 🔐 License: CC BY-NC-SA 4.0.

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
@inproceedings{gamper2019pannuke,
title={Pannuke: an open pan-cancer histology dataset for nuclei instance segmentation and classification},
author={Gamper, Jevgenij and Alemi Koohbanani, Navid and Benet, Ksenija and Khuram, Ali and Rajpoot, Nasir},
booktitle={Digital Pathology: 15th European Congress, ECDP 2019, Warwick, UK, April 10--13, 2019, Proceedings 15},
pages={11--19},
year={2019}
}
```

---
