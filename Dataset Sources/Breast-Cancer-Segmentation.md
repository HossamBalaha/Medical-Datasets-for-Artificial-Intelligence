### 🫀 Breast Cancer Segmentation

**Study**: Amgad, et al. (2019). Structured crowdsourcing enables convolutional segmentation of histology images.
Bioinformatics.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                      |
|-------------------------|----------------------------------------------|
| **📛 Title**            | Breast Cancer Segmentation                   |
| **🔗 Source**           | https://github.com/PathologyDataScience/BCSS |
| **🎀 Target Organ**     | Mammary Gland / Breast Tissue                |
| **📅 Last Accessed**    | December 18, 2026                            |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Breast cancer)              |
| **📐 Image Size**       | ❓ Not specified in the source record        |
| **📁 Data Format**      | ❓ Not specified in the source record        |
| **👥 Demographics**     | ❓ Not specified in the source record        |
| **🔄 Train/Test Split** | ❓ Not specified in the source record        |

#### 📊 Dataset Composition

| Category                | Details                             |
|-------------------------|-------------------------------------|
| **🖼️ Total Images**     | 151                                 |
| **🏥 Imaging Modality** | Histopathology (H&E Stained Slides) |
| **🔐 License**          | CC0 1.0 Universal (CC0 1.0) license |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of breast cancer.
- **Target Structures**: 1 label(s) in the source record (Breast cancer).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for breast cancer, built for segmentation research.
- 📅 The source record dates the collection to 2022.
- 🔐 License: CC0 1.0 Universal (CC0 1.0) license.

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
@article{amgad2019structured,
title={Structured crowdsourcing enables convolutional segmentation of histology images},
author={Amgad, Mohamed and Elfandy, Habiba and Hussein, Hagar and Atteya, Lamees A and Elsebaie, Mai AT and Abo Elnasr, Lamia S and Sakr, Rokia A and Salem, Hazem SE and Ismail, Ahmed F and Saad, Anas M and others},
journal={Bioinformatics},
volume={35},
number={18},
pages={3461--3467},
year={2019}
}
```

---
