### 🩺 CholecSeg8k

**Study**: Hong, et al. (2020). Cholecseg8k: a semantic segmentation dataset for laparoscopic cholecystectomy based on
cholec80. arXiv preprint arXiv:2012.12453.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                             |
|-------------------------|-----------------------------------------------------|
| **📛 Title**            | CholecSeg8k                                         |
| **🔗 Source**           | https://www.kaggle.com/datasets/newslab/cholecseg8k |
| **🧬 Target Organ**     | Abdominal Region (Multi-organ)                      |
| **📅 Last Accessed**    | December 18, 2026                                   |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Tissues and instruments)           |
| **📐 Image Size**       | ❓ Not specified in the source record               |
| **📁 Data Format**      | ❓ Not specified in the source record               |
| **👥 Demographics**     | ❓ Not specified in the source record               |
| **🔄 Train/Test Split** | ❓ Not specified in the source record               |

#### 📊 Dataset Composition

| Category                | Details               |
|-------------------------|-----------------------|
| **🖼️ Total Images**     | 8000                  |
| **🏥 Imaging Modality** | White-Light Endoscopy |
| **🔐 License**          | CC BY-NC-SA 4.0       |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of tissues and instruments.
- **Target Structures**: 12 label(s) in the source record (Tissues and instruments).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for tissues and instruments, built for segmentation research.
- 📅 The source record dates the collection to 2020.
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
@article{hong2020cholecseg8k,
title={Cholecseg8k: a semantic segmentation dataset for laparoscopic cholecystectomy based on cholec80},
author={Hong, W-Y and Kao, C-L and Kuo, Y-H and Wang, J-R and Chang, W-L and Shih, C-S},
journal={arXiv preprint arXiv:2012.12453},
year={2020}
}
```

---
