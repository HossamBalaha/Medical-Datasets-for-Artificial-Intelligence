### ❤️ ACDC

**Study**: Bernard, et al. (2018). Deep learning techniques for automatic MRI cardiac multi-structures segmentation and
diagnosis: is the problem solved?. IEEE Transactions on Medical Imaging.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                                       |
|-------------------------|-----------------------------------------------------------------------------------------------|
| **📛 Title**            | ACDC                                                                                          |
| **🔗 Source**           | https://humanheart-project.creatis.insa-lyon.fr/database/#collection/637218c173e9f0047faa00fb |
| **❤️ Target Organ**     | Cardiovascular System (Heart)                                                                 |
| **📅 Last Accessed**    | December 18, 2026                                                                             |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Right Ventricle / Left Ventricle / Myocardium)                               |
| **📐 Image Size**       | ❓ Not specified in the source record                                                         |
| **📁 Data Format**      | ❓ Not specified in the source record                                                         |
| **👥 Demographics**     | ❓ Not specified in the source record                                                         |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                                         |

#### 📊 Dataset Composition

| Category                | Details                          |
|-------------------------|----------------------------------|
| **🖼️ Total Images**     | 150                              |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI) |
| **🔐 License**          | CC BY-NC                         |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of right ventricle, left ventricle, myocardium.
- **Target Structures**: 3 label(s) in the source record (Right Ventricle, Left Ventricle, Myocardium).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for right ventricle, left ventricle, myocardium, built for segmentation research.
- 📅 The source record dates the collection to 2017.
- 🔐 License: CC BY-NC.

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
@article{ACDC,
title={Deep learning techniques for automatic MRI cardiac multi-structures segmentation and diagnosis: is the problem solved?},
author={Bernard, Olivier and Lalande, Alain and Zotti, Clement and Cervenansky, Frederick and Yang, Xin and Heng, Pheng-Ann and Cetin, Irem and Lekadir, Karim and Camara, Oscar and Ballester, Miguel Angel Gonzalez and others},
journal={IEEE Transactions on Medical Imaging},
volume={37},
number={11},
pages={2514--2525},
year={2018}
}
```

---
