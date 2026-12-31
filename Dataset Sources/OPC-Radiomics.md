### 🗣️ OPC-Radiomics

**Study**: Kwan, et al. (2018). Radiomic biomarkers to refine risk models for distant metastasis in HPV-related
oropharyngeal carcinoma. International Journal of Radiation Oncology Biology Physics.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                    |
|-------------------------|--------------------------------------------|
| **📛 Title**            | OPC-Radiomics                              |
| **🔗 Source**           | https://doi.org/10.7937/tcia.2019.8dho2gls |
| **🗣️ Target Organ**     | Head and Neck Region                       |
| **📅 Last Accessed**    | December 18, 2026                          |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Oropharynx tumor)         |
| **📐 Image Size**       | ❓ Not specified in the source record      |
| **📁 Data Format**      | ❓ Not specified in the source record      |
| **👥 Demographics**     | ❓ Not specified in the source record      |
| **🔄 Train/Test Split** | ❓ Not specified in the source record      |

#### 📊 Dataset Composition

| Category                | Details                  |
|-------------------------|--------------------------|
| **🖼️ Total Images**     | 606                      |
| **🏥 Imaging Modality** | Computed Tomography (CT) |
| **🔐 License**          | TCIA Restricted          |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of oropharynx tumor.
- **Target Structures**: 1 label(s) in the source record (Oropharynx tumor).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for oropharynx tumor, built for segmentation research.
- 📅 The source record dates the collection to 2020.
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
@article{OPC-Radiomics,
title={Radiomic biomarkers to refine risk models for distant metastasis in HPV-related oropharyngeal carcinoma},
author={Kwan, Jennifer Yin Yee and Su, Jie and Huang, Shao Hui and Ghoraie, Laleh S and Xu, Wei and Chan, Biu and Yip, Kenneth W and Giuliani, Meredith and Bayley, Andrew and Kim, John and others},
journal={International Journal of Radiation Oncology Biology Physics},
volume={102},
number={4},
pages={1107--1116},
year={2018}
}
```

---
