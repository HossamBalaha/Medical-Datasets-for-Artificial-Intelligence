### 🫁 QIBA-VolCT-1B

**Study**: McNitt-Gray, et al. (2015). Determining the Variability of Volumetric Measurements in Lung CT. Radiological
Society of North America (RSNA) QIBA.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                             |
|-------------------------|---------------------------------------------------------------------|
| **📛 Title**            | QIBA-VolCT-1B                                                       |
| **🔗 Source**           | https://www.cancerimagingarchive.net/analysis-result/qiba-volct-1b/ |
| **🫁 Target Organ**     | Lungs (Lung)                                                        |
| **📅 Last Accessed**    | December 31, 2026                                                   |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Lung nodules)                                      |
| **📐 Image Size**       | ❓ Not specified in the source record                               |
| **📁 Data Format**      | DICOM (.dcm)                                                        |
| **👥 Demographics**     | ❓ Not specified in the source record                               |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                               |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 323                                   |
| **🏥 Imaging Modality** | Computed Tomography (CT)              |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of lung.
- **Target Structures**: 104 label(s) in the source record (Lung)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2015.
- ✅ Carries voxel-level annotations for lung, assembled for segmentation research.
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
@article{mcnitt2015determining,
title={Determining the variability of lesion size measurements from CT patient data sets acquired under “no change” conditions},
author={McNitt-Gray, Michael F and Kim, Grace Hyun and Zhao, Binsheng and Schwartz, Lawrence H and Clunie, David and Cohen, Kristin and Petrick, Nicholas and Fenimore, Charles and Lu, ZQ John and Buckler, Andrew J},
journal={Translational oncology},
volume={8},
number={1},
pages={55--64},
year={2015},
publisher={Elsevier}
}
```

---
