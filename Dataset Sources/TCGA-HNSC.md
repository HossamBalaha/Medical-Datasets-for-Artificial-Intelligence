### 🗣️ TCGA-HNSC

**Study**: Zuley, et al. (2016). The Cancer Genome Atlas Head-Neck Squamous Cell Carcinoma Collection (TCGA-HNSC)
(Version 6) [Data set]. .
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                       |
|-------------------------|-----------------------------------------------|
| **📛 Title**            | TCGA-HNSC                                     |
| **🔗 Source**           | https://doi.org/10.7937/K9/TCIA.2016.LXKQ47MS |
| **🗣️ Target Organ**     | Head and Neck Region                          |
| **📅 Last Accessed**    | December 18, 2026                             |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Head-neck cancer)            |
| **📐 Image Size**       | ❓ Not specified in the source record         |
| **📁 Data Format**      | ❓ Not specified in the source record         |
| **👥 Demographics**     | ❓ Not specified in the source record         |
| **🔄 Train/Test Split** | ❓ Not specified in the source record         |

#### 📊 Dataset Composition

| Category                | Details                  |
|-------------------------|--------------------------|
| **🖼️ Total Images**     | 2561                     |
| **🏥 Imaging Modality** | Computed Tomography (CT) |
| **🔐 License**          | TCIA Restricted          |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of head-neck cancer.
- **Target Structures**: 1 label(s) in the source record (Head-neck cancer).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for head-neck cancer, built for segmentation research.
- 📅 The source record dates the collection to 2023.
- 🔐 License: TCIA Restricted.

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
@misc{zuley2016hnsc,
title={The Cancer Genome Atlas Head-Neck Squamous Cell Carcinoma Collection (TCGA-HNSC) (Version 6) [Data set]},
DOI={10.7937/K9/TCIA.2016.LXKQ47MS},
url={https://doi.org/10.7937/K9/TCIA.2016.LXKQ47MS},
author={Zuley, M. L. and Jarosz, R. and Kirk, S. and Lee, Y. and Colen, R. and Garcia, K. and Delbeke, D. and Pham, M. and Nagy, P. and Sevinc, G. and Goldsmith, M. and Khan, S. and Net, J. M. and Lucchesi, F. R. and Aredes, N. D.},
publisher={The Cancer Imaging Archive},
year={2016}
}
```

---
