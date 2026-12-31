### 🩺 m2caiSeg

**Study**: Maqbool, et al. (2020). m2caiSeg: Semantic Segmentation of Laparoscopic Images using Convolutional Neural
Networks. arXiv preprint arXiv:2008.10134.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                            |
|-------------------------|----------------------------------------------------|
| **📛 Title**            | m2caiSeg                                           |
| **🔗 Source**           | https://www.kaggle.com/datasets/salmanmaq/m2caiseg |
| **🧬 Target Organ**     | Abdominal Region (Multi-organ)                     |
| **📅 Last Accessed**    | December 18, 2026                                  |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Tissues)                          |
| **📐 Image Size**       | ❓ Not specified in the source record              |
| **📁 Data Format**      | ❓ Not specified in the source record              |
| **👥 Demographics**     | ❓ Not specified in the source record              |
| **🔄 Train/Test Split** | ❓ Not specified in the source record              |

#### 📊 Dataset Composition

| Category                | Details               |
|-------------------------|-----------------------|
| **🖼️ Total Images**     | 307                   |
| **🏥 Imaging Modality** | White-Light Endoscopy |
| **🔐 License**          | CC BY-NC 4.0          |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of tissues.
- **Target Structures**: 53 label(s) in the source record (Tissues).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for tissues, built for segmentation research.
- 📅 The source record dates the collection to 2020.
- 🔐 License: CC BY-NC 4.0.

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
@article{maqbool2020m2caiseg,
title={m2caiSeg: Semantic Segmentation of Laparoscopic Images using Convolutional Neural Networks},
author={Maqbool, Salman and Riaz, Aqsa and Sajid, Hasan and Hasan, Osman},
journal={arXiv preprint arXiv:2008.10134},
year={2020}
}
```

---
