### 🫁 QIN-LungCT-Seg

**Study**: Kalpathy-Cramer, et al. (2016). A Comparison of Lung Nodule Segmentation Algorithms. SPIE Medical Imaging.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                              |
|-------------------------|----------------------------------------------------------------------|
| **📛 Title**            | QIN-LungCT-Seg                                                       |
| **🔗 Source**           | https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/ |
| **🫁 Target Organ**     | Lungs (Lung Cancer)                                                  |
| **📅 Last Accessed**    | December 31, 2026                                                    |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Lung nodules)                                       |
| **📐 Image Size**       | ❓ Not specified in the source record                                |
| **📁 Data Format**      | DICOM (.dcm)                                                         |
| **👥 Demographics**     | ❓ Not specified in the source record                                |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                |

| Category                | Details                                                  |
|-------------------------|----------------------------------------------------------|
| **🖼️ Total Images**     | 31 LIDC-IDRI CT studies with expert nodule segmentations |
| **🏥 Imaging Modality** | Computed Tomography (CT)                                 |
| **🔐 License**          | ❓ Not specified in the source record                    |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of lung cancer.
- **Target Structures**: 1 label(s) in the source record (Lung Cancer)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2018.
- ✅ Carries voxel-level annotations for lung cancer, assembled for segmentation research.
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
@article{kalpathy2016comparison,
title={A comparison of lung nodule segmentation algorithms: methods and results from a multi-institutional study},
author={Kalpathy-Cramer, Jayashree and Zhao, Binsheng and Goldgof, Dmitry and Gu, Yuhua and Wang, Xingwei and Yang, Hao and Tan, Yongqiang and Gillies, Robert and Napel, Sandy},
journal={Journal of digital imaging},
volume={29},
pages={476--487},
year={2016},
publisher={Springer}
}
```

---
