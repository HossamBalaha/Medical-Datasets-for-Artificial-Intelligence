### 🎀 ISPY1 Tumor Segmentation and Radiomics

**Study**: Chitalia, et al. (2022). Expert Tumor Annotations and Radiomic Features for 186 Patients from the ISPY1/ACRIN
6698 Breast MRI Trial. Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                         |
|-------------------------|---------------------------------------------------------------------------------|
| **📛 Title**            | ISPY1 Tumor Segmentation and Radiomics                                          |
| **🔗 Source**           | https://www.cancerimagingarchive.net/analysis-result/ispy1-tumor-seg-radiomics/ |
| **🎀 Target Organ**     | Breast (Breast tumors)                                                          |
| **📅 Last Accessed**    | December 31, 2026                                                               |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Breast tumors), 🔄 Radiomics Feature Extraction                |
| **📐 Image Size**       | ❓ Not specified in the source record                                           |
| **📁 Data Format**      | NIfTI compressed volumes (.nii.gz)                                              |
| **👥 Demographics**     | ❓ Not specified in the source record                                           |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                           |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 483                                   |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI)      |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of breast tumors.
- **Target Structures**: 1 label(s) in the source record (Breast tumors)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2022.
- ✅ Carries voxel-level annotations for breast tumors, assembled for segmentation research.
- 🔐 License: ❓ Not specified in the source record.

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
@article{chitalia2022expert,
title={Expert tumor annotations and radiomic features for the ispy1/acrin 6657 trial data collection},
author={Chitalia, R and Pati, S and Bhalerao, M and Thakur, S and Jahani, N and Belenky, JV and McDonald, ES and Gibbs, J and Newitt, D and Hylton, N},
journal={The Cancer Imaging Archive},
year={2022}
}
```

---
