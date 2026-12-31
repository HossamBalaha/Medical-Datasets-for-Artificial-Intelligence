### 🫁 SegTHOR

**Study**: Lambert, et al. (2020). SegTHOR: Segmentation of Thoracic Organs at Risk in CT Images. MDPI Technologies.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                             |
|-------------------------|-----------------------------------------------------|
| **📛 Title**            | SegTHOR                                             |
| **🔗 Source**           | https://competitions.codalab.org/competitions/21145 |
| **🫁 Target Organ**     | Lungs (Heart, Trachea, Aorta, Esophagus.)           |
| **📅 Last Accessed**    | December 31, 2026                                   |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Thoracic organs at risk)           |
| **📐 Image Size**       | ❓ Not specified in the source record               |
| **📁 Data Format**      | NIfTI compressed volumes (.nii.gz)                  |
| **👥 Demographics**     | ❓ Not specified in the source record               |
| **🔄 Train/Test Split** | ✅ Yes (40 training / 20 test)                      |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 40 for training, 20 for test.         |
| **🏥 Imaging Modality** | Computed Tomography (CT)              |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of heart, trachea, aorta, esophagus.
- **Target Structures**: 4 label(s) in the source record (Heart, Trachea, Aorta, Esophagus)

#### 💡 Usage Notes

- 📅 The source record dates the collection to January 2019.
- ✅ Carries voxel-level annotations for heart, trachea, aorta, esophagus, assembled for segmentation research.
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
@INPROCEEDINGS{9286453,
author={Lambert, Zoé and Petitjean, Caroline and Dubray, Bernard and Kuan, Su},
booktitle={2020 Tenth International Conference on Image Processing Theory, Tools and Applications (IPTA)},
title={SegTHOR: Segmentation of Thoracic Organs at Risk in CT images},
year={2020},
volume={},
number={},
pages={1-6},
doi={10.1109/IPTA50016.2020.9286453}}
```

---
