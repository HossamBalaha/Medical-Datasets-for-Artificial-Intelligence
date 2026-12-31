### 🫀 BUS-UCLM

**Study**: Vallez, et al. (2025). BUS-UCLM: Breast ultrasound lesion segmentation dataset. Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                         |
|-------------------------|-------------------------------------------------|
| **📛 Title**            | BUS-UCLM                                        |
| **🔗 Source**           | https://data.mendeley.com/datasets/7fvgj4jsp7/3 |
| **🎀 Target Organ**     | Mammary Gland / Breast Tissue                   |
| **📅 Last Accessed**    | December 18, 2026                               |
| **🎯 Supported Tasks**  | ✂️ Segmentation (breast lesions)                |
| **📐 Image Size**       | ❓ Not specified in the source record           |
| **📁 Data Format**      | ❓ Not specified in the source record           |
| **👥 Demographics**     | ❓ Not specified in the source record           |
| **🔄 Train/Test Split** | ❓ Not specified in the source record           |

#### 📊 Dataset Composition

| Category                | Details                    |
|-------------------------|----------------------------|
| **🖼️ Total Images**     | 683                        |
| **🏥 Imaging Modality** | Medical Ultrasound Imaging |
| **🔐 License**          | CC BY 4.0                  |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of breast lesions.
- **Target Structures**: 3 label(s) in the source record (breast lesions).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for breast lesions, built for segmentation research.
- 📅 The source record dates the collection to 2025.
- 🔐 License: CC BY 4.0.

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
@article{vallez2025bus,
title={BUS-UCLM: Breast ultrasound lesion segmentation dataset},
author={Vallez, Noelia and Bueno, Gloria and Deniz, Oscar and Rienda, Miguel Angel and Pastor, Carlos},
journal={Scientific Data},
volume={12},
number={1},
pages={242},
year={2025},
publisher={Nature Publishing Group UK London}
}
```

---
