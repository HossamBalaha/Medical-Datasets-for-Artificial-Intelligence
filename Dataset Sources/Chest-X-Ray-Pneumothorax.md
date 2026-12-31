### 🫁 Chest X-Ray Pneumothorax

**Study**: vbookshelf, et al. (2020). Chest X-Ray Images with Pneumothorax Masks. .
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                             |
|-------------------------|-------------------------------------------------------------------------------------|
| **📛 Title**            | Chest X-Ray Pneumothorax                                                            |
| **🔗 Source**           | https://www.kaggle.com/datasets/vbookshelf/pneumothorax-chest-xray-images-and-masks |
| **🫁 Target Organ**     | Respiratory System (Lungs / Chest)                                                  |
| **📅 Last Accessed**    | December 18, 2026                                                                   |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Pneumothorax)                                                      |
| **📐 Image Size**       | ❓ Not specified in the source record                                               |
| **📁 Data Format**      | ❓ Not specified in the source record                                               |
| **👥 Demographics**     | ❓ Not specified in the source record                                               |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                               |

#### 📊 Dataset Composition

| Category                | Details                 |
|-------------------------|-------------------------|
| **🖼️ Total Images**     | 12047                   |
| **🏥 Imaging Modality** | Chest Radiography (CXR) |
| **🔐 License**          | CC BY 4.0               |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of pneumothorax.
- **Target Structures**: 1 label(s) in the source record (Pneumothorax).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for pneumothorax, built for segmentation research.
- 📅 The source record dates the collection to 2019.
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
@misc{kagglePneumothorax,
title = {Chest X-Ray Images with Pneumothorax Masks},
author = {{vbookshelf}},
year = {2020},
howpublished = {\url{https://www.kaggle.com/datasets/vbookshelf/pneumothorax-chest-xray-images-and-masks}}
}
```

---
