### 🩺 I2CVB

**Study**: Lema\^\itre, et al. (2015). Computer-aided detection and diagnosis for prostate cancer based on mono and
multi-parametric MRI: a review. Computers in biology and medicine.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                  |
|-------------------------|--------------------------------------------------------------------------|
| **📛 Title**            | I2CVB                                                                    |
| **🔗 Source**           | https://www.sciencedirect.com/science/article/pii/S001048251500058X      |
| **🩺 Target Organ**     | Gastrointestinal Tract (Colon)                                           |
| **📅 Last Accessed**    | December 18, 2026                                                        |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Prostate Gland / Peripheral Zone / Central Gland / CaP) |
| **📐 Image Size**       | ❓ Not specified in the source record                                    |
| **📁 Data Format**      | ❓ Not specified in the source record                                    |
| **👥 Demographics**     | ❓ Not specified in the source record                                    |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                    |

#### 📊 Dataset Composition

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 19                                    |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI)      |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of prostate gland, peripheral zone, central gland, cap.
- **Target Structures**: 4 label(s) in the source record (Prostate Gland, Peripheral Zone, Central Gland, CaP).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for prostate gland, peripheral zone, central gland, cap, built for segmentation
  research.
- 📅 The source record dates the collection to 2015.
- 🔐 License: ❓ Not specified in the source record.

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
@article{lemaitre2015computer,
title={Computer-aided detection and diagnosis for prostate cancer based on mono and multi-parametric MRI: a review},
author={Lema{\^\i}tre, Guillaume and Mart{\'\i}, Robert and Freixenet, Jordi and Vilanova, Joan C and Walker, Paul M and Meriaudeau, Fabrice},
journal={Computers in biology and medicine},
volume={60},
pages={8--31},
year={2015}
}
```

---
