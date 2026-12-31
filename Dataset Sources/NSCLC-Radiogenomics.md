### 🫁 NSCLC Radiogenomics

**Study**: Bakr, et al. (2018). A radiogenomic dataset of non-small cell lung cancer. Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                       |
|-------------------------|-----------------------------------------------|
| **📛 Title**            | NSCLC Radiogenomics                           |
| **🔗 Source**           | https://doi.org/10.7937/K9/TCIA.2017.7hs46erv |
| **🫁 Target Organ**     | Respiratory System (Lungs / Chest)            |
| **📅 Last Accessed**    | December 18, 2026                             |
| **🎯 Supported Tasks**  | ✂️ Segmentation (tumor)                       |
| **📐 Image Size**       | ❓ Not specified in the source record         |
| **📁 Data Format**      | ❓ Not specified in the source record         |
| **👥 Demographics**     | ❓ Not specified in the source record         |
| **🔄 Train/Test Split** | ❓ Not specified in the source record         |

#### 📊 Dataset Composition

| Category                | Details                  |
|-------------------------|--------------------------|
| **🖼️ Total Images**     | 88                       |
| **🏥 Imaging Modality** | Computed Tomography (CT) |
| **🔐 License**          | CC BY 3.0                |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of tumor.
- **Target Structures**: 1 label(s) in the source record (tumor).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for tumor, built for segmentation research.
- 📅 The source record dates the collection to 2018.
- 🔐 License: CC BY 3.0.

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
@article{bakr2018radiogenomic,
title={A radiogenomic dataset of non-small cell lung cancer},
author={Bakr, Shaimaa and Gevaert, Olivier and Echegaray, Sebastian and Ayers, Kelsey and Zhou, Mu and Shafiq, Majid and Zheng, Hong and Benson, Jalen Anthony and Zhang, Weiruo and Leung, Ann NC and others},
journal={Scientific Data},
volume={5},
number={1},
pages={1--9},
year={2018}
}
```

---
