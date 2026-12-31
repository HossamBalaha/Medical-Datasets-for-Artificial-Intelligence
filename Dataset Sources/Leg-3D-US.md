### 🩺 Leg-3D-US

**Study**: Duque, et al. (2024). Ultrasound segmentation analysis via distinct and completed anatomical borders.
International Journal of Computer Assisted Radiology and Surgery.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                     |
|-------------------------|-----------------------------------------------------------------------------|
| **📛 Title**            | Leg-3D-US                                                                   |
| **🔗 Source**           | https://www.cs.cit.tum.de/camp/publications/leg-3d-us-dataset/              |
| **🩺 Target Organ**     | Multi-region (Chest, Abdomen, Pelvis) / Whole Body                          |
| **📅 Last Accessed**    | December 18, 2026                                                           |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Soleus / Gastrocnemius Medialis / Gastrocnemius Lateralis) |
| **📐 Image Size**       | ❓ Not specified in the source record                                       |
| **📁 Data Format**      | ❓ Not specified in the source record                                       |
| **👥 Demographics**     | ❓ Not specified in the source record                                       |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                       |

#### 📊 Dataset Composition

| Category                | Details                          |
|-------------------------|----------------------------------|
| **🖼️ Total Images**     | 42                               |
| **🏥 Imaging Modality** | Medical Ultrasound Imaging       |
| **🔐 License**          | GNU General Public License (GPL) |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of soleus, gastrocnemius medialis, gastrocnemius lateralis.
- **Target Structures**: 3 label(s) in the source record (Soleus, Gastrocnemius Medialis, Gastrocnemius Lateralis).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for soleus, gastrocnemius medialis, gastrocnemius lateralis, built for segmentation
  research.
- 📅 The source record dates the collection to 2022.
- 🔐 License: GNU General Public License (GPL).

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
@article{duque2024ultrasound,
title={Ultrasound segmentation analysis via distinct and completed anatomical borders},
author={Duque, Vanessa Gonzalez and Marquardt, Alexandra and Velikova, Yordanka and Lacourpaille, Lilian and Nordez, Antoine and Crouzier, Marion and Lee, Hong Joo and Mateus, Diana and Navab, Nassir},
journal={International Journal of Computer Assisted Radiology and Surgery},
volume={19},
number={7},
pages={1419--1427},
year={2024},
publisher={Springer}
}
```

---
