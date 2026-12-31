### 🤰 BTCV Cervix

**Study**: Landman, et al. (2015). Miccai multi-atlas labeling beyond the cranial vault--workshop and challenge. Proc.
MICCAI Multi-Atlas Labeling Beyond Cranial Vault—Workshop Challenge.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                |
|-------------------------|--------------------------------------------------------|
| **📛 Title**            | BTCV Cervix                                            |
| **🔗 Source**           | https://www.synapse.org/Synapse:syn3193805/wiki/217790 |
| **🤰 Target Organ**     | Uterus (Bladder, uterus, rectum, small intestine.)     |
| **📅 Last Accessed**    | December 31, 2026                                      |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Cervical organs at risk)              |
| **📐 Image Size**       | ❓ Not specified in the source record                  |
| **📁 Data Format**      | NIfTI compressed volumes (.nii.gz)                     |
| **👥 Demographics**     | ❓ Not specified in the source record                  |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                  |

| Category                | Details                                    |
|-------------------------|--------------------------------------------|
| **🖼️ Total Images**     | 1,204 CT volumes with 104-structure labels |
| **🏥 Imaging Modality** | Computed Tomography (CT)                   |
| **🔐 License**          | ❓ Not specified in the source record      |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of bladder, uterus, rectum, small intestine.
- **Target Structures**: 104 label(s) in the source record (Bladder, uterus, rectum, small intestine)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2015.
- ✅ Carries voxel-level annotations for bladder, uterus, rectum, small intestine, assembled for segmentation research.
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
@inproceedings{landman2015miccai,
title={Miccai multi-atlas labeling beyond the cranial vault--workshop and challenge},
author={Landman, Bennett and Xu, Zhoubing and Igelsias, J and Styner, Martin and Langerak, T and Klein, Arno},
booktitle={Proc. MICCAI Multi-Atlas Labeling Beyond Cranial Vault—Workshop Challenge},
volume={5},
pages={12},
year={2015}
}
```

---
