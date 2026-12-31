### 🤰 FetReg 2021

**Study**: Bano, et al. (2021). FetReg: Placental Vessel Segmentation and Registration in Fetoscopy Challenge Dataset.
arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                           |
|-------------------------|-------------------------------------------------------------------|
| **📛 Title**            | FetReg 2021                                                       |
| **🔗 Source**           | https://www.synapse.org/Synapse:syn25313156                       |
| **🤰 Target Organ**     | Uterus (fetus)                                                    |
| **📅 Last Accessed**    | December 31, 2026                                                 |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Fetoscopy anatomy), 🔁 Registration (Mosaicking) |
| **📐 Image Size**       | ❓ Not specified in the source record                             |
| **📁 Data Format**      | PNG images                                                        |
| **👥 Demographics**     | ❓ Not specified in the source record                             |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                             |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 2,178                                 |
| **🏥 Imaging Modality** | Endoscopy                             |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of fetus.
- **Target Structures**: 3 label(s) in the source record (fetus)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2021.
- ✅ Carries voxel-level annotations for fetus, assembled for segmentation research.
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
@article{bano2021fetreg,
title={FetReg: placental vessel segmentation and registration in fetoscopy challenge dataset},
author={Bano, Sophia and Casella, Alessandro and Vasconcelos, Francisco and Moccia, Sara and Attilakos, George and Wimalasundera, Ruwan and David, Anna L and Paladini, Dario and Deprest, Jan and De Momi, Elena and others},
journal={arXiv preprint arXiv:2106.05923},
year={2021}
}
```

---
