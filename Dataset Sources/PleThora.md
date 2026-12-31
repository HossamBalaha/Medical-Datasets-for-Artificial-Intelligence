### 🫁 PleThora

**Study**: Kiser, et al. (2020). PleThora: Pleural Effusion and Thoracic Anatomy Segmentation. SPIE Medical Imaging.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                       |
|-------------------------|---------------------------------------------------------------|
| **📛 Title**            | PleThora                                                      |
| **🔗 Source**           | https://www.cancerimagingarchive.net/analysis-result/plethora |
| **🫁 Target Organ**     | Lungs (Pleural effusion, chest cavity)                        |
| **📅 Last Accessed**    | December 31, 2026                                             |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Pleural effusion and thoracic structures)    |
| **📐 Image Size**       | ❓ Not specified in the source record                         |
| **📁 Data Format**      | DICOM (.dcm) and NIfTI compressed volumes (.nii.gz)           |
| **👥 Demographics**     | ❓ Not specified in the source record                         |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                         |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 402                                   |
| **🏥 Imaging Modality** | Computed Tomography (CT)              |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of pleural effusion, chest cavity.
- **Target Structures**: 2 label(s) in the source record (Pleural effusion, chest cavity)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2020.
- ✅ Carries voxel-level annotations for pleural effusion, chest cavity, assembled for segmentation research.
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
@article{kiser2020plethora,
title={PleThora: Pleural effusion and thoracic cavity segmentations in diseased lungs for benchmarking chest CT processing pipelines},
author={Kiser, Kendall J and Ahmed, Sara and Stieb, Sonja and Mohamed, Abdallah SR and Elhalawani, Hesham and Park, Peter YS and Doyle, Nathan S and Wang, Brandon J and Barman, Arko and Li, Zhao and others},
journal={Medical physics},
volume={47},
number={11},
pages={5941--5952},
year={2020},
publisher={Wiley Online Library}
}
```

---
