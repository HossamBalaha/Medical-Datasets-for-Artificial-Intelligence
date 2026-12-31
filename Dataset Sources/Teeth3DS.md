### 🗣️ Teeth3DS

**Study**: Ben-Hamadou, et al. (2022). Teeth3DS: A Benchmark for 3D Teeth Segmentation from Intraoral Scans. arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                  |
|-------------------------|----------------------------------------------------------|
| **📛 Title**            | Teeth3DS                                                 |
| **🔗 Source**           | https://github.com/DCBIA-OrthoLab/3DTeethSeg22_challenge |
| **🗣️ Target Organ**     | Oral Cavity                                              |
| **📅 Last Accessed**    | December 31, 2026                                        |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Teeth on intraoral scans)               |
| **📐 Image Size**       | ❓ Not specified in the source record                    |
| **📁 Data Format**      | ❓ Not specified in the source record                    |
| **👥 Demographics**     | ❓ Not specified in the source record                    |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                    |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | ❓ Not specified in the source record |
| **🏥 Imaging Modality** | Intraoral 3D surface scans            |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of the recorded target structures.
- **Target Structures**: As defined in the source record

#### 💡 Usage Notes

- 📅 The source record dates the collection to October 2022.
- ✅ Carries voxel-level annotations for oral cavity, assembled for segmentation research.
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
@article{ben2022teeth3ds,
title={Teeth3DS: a benchmark for teeth segmentation and labeling from intra-oral 3D scans},
author={Ben-Hamadou, Achraf and Smaoui, Oussama and Chaabouni-Chouayakh, Houda and Rekik, Ahmed and Pujades, Sergi and Boyer, Edmond and Strippoli, Julien and Thollot, Aur{\'e}lien and Setbon, Hugo and Trosset, Cyril and others},
journal={arXiv preprint arXiv:2210.06094},
year={2022}
}
```

---
