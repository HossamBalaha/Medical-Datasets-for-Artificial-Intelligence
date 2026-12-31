### 🧫 OCCISC

**Study**: Lu, et al. (2016). Evaluation of Three Algorithms for the Segmentation of Overlapping Cervical Cells. IEEE
Journal of Biomedical and Health Informatics.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                          |
|-------------------------|------------------------------------------------------------------|
| **📛 Title**            | OCCISC                                                           |
| **🔗 Source**           | https://cs.adelaide.edu.au/~carneiro/isbi14_challenge/index.html |
| **🧫 Target Organ**     | Cells (Cell Structure)                                           |
| **📅 Last Accessed**    | December 31, 2026                                                |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Overlapping cervical cells)                     |
| **📐 Image Size**       | ❓ Not specified in the source record                            |
| **📁 Data Format**      | PNG images and MATLAB matrices (.mat)                            |
| **👥 Demographics**     | ❓ Not specified in the source record                            |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                            |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 945                                   |
| **🏥 Imaging Modality** | Microscopy                            |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of cell structure.
- **Target Structures**: 2 label(s) in the source record (Cell Structure)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2014.
- ✅ Carries voxel-level annotations for cell structure, assembled for segmentation research.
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
@article{lu2016evaluation,
title={Evaluation of three algorithms for the segmentation of overlapping cervical cells},
author={Lu, Zhi and Carneiro, Gustavo and Bradley, Andrew P and Ushizima, Daniela and Nosrati, Masoud S and Bianchi, Andrea GC and Carneiro, Claudia M and Hamarneh, Ghassan},
journal={IEEE journal of biomedical and health informatics},
volume={21},
number={2},
pages={441--450},
year={2016},
publisher={IEEE}
},
@article{lu2015improved,
title={An improved joint optimization of multiple level set functions for the segmentation of overlapping cervical cells},
author={Lu, Zhi and Carneiro, Gustavo and Bradley, Andrew P},
journal={IEEE transactions on image processing},
volume={24},
number={4},
pages={1261--1272},
year={2015},
publisher={IEEE}
}
```

---
