### 🧬 BTCV

**Study**: Landman, et al. (2015). Miccai multi-atlas labeling beyond the cranial vault--workshop and challenge. Proc.
MICCAI Multi-Atlas Labeling Beyond Cranial Vault—Workshop Challenge.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                          |
|-------------------------|--------------------------------------------------|
| **📛 Title**            | BTCV                                             |
| **🔗 Source**           | https://www.synapse.org/Synapse:syn3193805/wiki/ |
| **🩺 Target Organ**     | Abdomen                                          |
| **📅 Last Accessed**    | December 31, 2026                                |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Abdominal organs)               |
| **📐 Image Size**       | ❓ Not specified in the source record            |
| **📁 Data Format**      | NIfTI compressed volumes (.nii.gz)               |
| **👥 Demographics**     | ❓ Not specified in the source record            |
| **🔄 Train/Test Split** | ✅ Yes (30 training / 20 test)                   |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 50 CT volumes (30 training, 20 test)  |
| **🏥 Imaging Modality** | Computed Tomography (CT)              |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of spleen, right kidney, left kidney, gallbladder, esophagus, liver, stomach, aorta,
  inferior vena cava, portal and splenic veins, pancreas, right adrenal gland, left adrenal gland.
- **Target Structures**: 13 label(s) in the source record (Spleen, right kidney, left kidney, gallbladder, esophagus,
  liver, stomach, aorta, inferior vena cava, portal and splenic veins, pancreas, right adrenal gland, left adrenal
  gland)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2015.
- ✅ Carries voxel-level annotations for spleen, right kidney, left kidney, gallbladder, esophagus, liver, stomach,
  aorta, inferior vena cava, portal and splenic veins, pancreas, right adrenal gland, left adrenal gland, assembled for
  segmentation research.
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
