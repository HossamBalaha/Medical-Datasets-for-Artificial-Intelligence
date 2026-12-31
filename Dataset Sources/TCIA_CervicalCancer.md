### 🩺 TCIA_CervicalCancer

**Study**: Bowen, et al. (2018). Tumor radiomic heterogeneity: multiparametric functional imaging to characterize
variability and predict response following cervical cancer radiation therapy. Journal of Magnetic Resonance Imaging.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                              |
|-------------------------|------------------------------------------------------|
| **📛 Title**            | TCIA_CervicalCancer                                  |
| **🔗 Source**           | https://doi.org/10.7937/ERZ5-QZ59                    |
| **🩺 Target Organ**     | Pelvic Region (Prostate, Bladder, Cervix, Symphysis) |
| **📅 Last Accessed**    | December 18, 2026                                    |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Tumor)                              |
| **📐 Image Size**       | ❓ Not specified in the source record                |
| **📁 Data Format**      | ❓ Not specified in the source record                |
| **👥 Demographics**     | ❓ Not specified in the source record                |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                |

#### 📊 Dataset Composition

| Category                | Details                          |
|-------------------------|----------------------------------|
| **🖼️ Total Images**     | 7                                |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI) |
| **🔐 License**          | CC BY 4.0                        |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of tumor.
- **Target Structures**: 1 label(s) in the source record (Tumor).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for tumor, built for segmentation research.
- 📅 The source record dates the collection to 2023.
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
@article{bowen2018tumor,
title={Tumor radiomic heterogeneity: multiparametric functional imaging to characterize variability and predict response following cervical cancer radiation therapy},
author={Bowen, Stephen R and Yuh, William TC and Hippe, Daniel S and Wu, Wei and Partridge, Savannah C and Elias, Saba and Jia, Guang and Huang, Zhibin and Sandison, George A and Nelson, Dennis and others},
journal={Journal of Magnetic Resonance Imaging},
volume={47},
number={5},
pages={1388--1396},
year={2018}
}
```

---
