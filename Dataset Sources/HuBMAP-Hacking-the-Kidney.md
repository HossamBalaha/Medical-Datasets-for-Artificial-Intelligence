### 🫘 HuBMAP - Hacking the Kidney

**Study**: InnovationDigi, et al. (2021). HuBMAP - Hacking the Kidney: Identify glomeruli in human kidney tissue
images. .
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                        |
|-------------------------|----------------------------------------------------------------|
| **📛 Title**            | HuBMAP - Hacking the Kidney                                    |
| **🔗 Source**           | https://www.kaggle.com/competitions/hubmap-kidney-segmentation |
| **🫘 Target Organ**     | Renal System (Kidneys)                                         |
| **📅 Last Accessed**    | December 18, 2026                                              |
| **🎯 Supported Tasks**  | ✂️ Segmentation (glomeruli FTU)                                |
| **📐 Image Size**       | ❓ Not specified in the source record                          |
| **📁 Data Format**      | ❓ Not specified in the source record                          |
| **👥 Demographics**     | ❓ Not specified in the source record                          |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                          |

#### 📊 Dataset Composition

| Category                | Details                                     |
|-------------------------|---------------------------------------------|
| **🖼️ Total Images**     | 3773                                        |
| **🏥 Imaging Modality** | Histopathology (PAS and H&E Stained Slides) |
| **🔐 License**          | ❓ Not specified in the source record       |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of glomeruli ftu.
- **Target Structures**: 1 label(s) in the source record (glomeruli FTU).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for glomeruli ftu, built for segmentation research.
- 📅 The source record dates the collection to 2021.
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
@misc{kaggle2021HuBMAPkidney,
title = {{HuBMAP - Hacking the Kidney: Identify glomeruli in human kidney tissue images}},
author = {{InnovationDigi}},
year = {2021},
howpublished = {\url{https://www.kaggle.com/competitions/hubmap-kidney-segmentation/data?select=test}}
}
```

---
