### 👁️ PAPILA

**Study**: Kovalyk, et al. (2022). PAPILA: Dataset with fundus images and clinical data of both eyes of the same patient
for glaucoma assessment. Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                 |
|-------------------------|---------------------------------------------------------|
| **📛 Title**            | PAPILA                                                  |
| **🔗 Source**           | https://figshare.com/articles/dataset/PAPILA/14798004/1 |
| **👁️ Target Organ**     | Eye (Retina / Fundus)                                   |
| **📅 Last Accessed**    | December 18, 2026                                       |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Optic Disc (OD) Optic Cup (OC))        |
| **📐 Image Size**       | ❓ Not specified in the source record                   |
| **📁 Data Format**      | ❓ Not specified in the source record                   |
| **👥 Demographics**     | ❓ Not specified in the source record                   |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                   |

#### 📊 Dataset Composition

| Category                | Details                  |
|-------------------------|--------------------------|
| **🖼️ Total Images**     | 488                      |
| **🏥 Imaging Modality** | Color Fundus Photography |
| **🔐 License**          | CC BY 4.0                |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of optic disc (od) optic cup (oc).
- **Target Structures**: 2 label(s) in the source record (Optic Disc (OD) Optic Cup (OC)).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for optic disc (od) optic cup (oc), built for segmentation research.
- 📅 The source record dates the collection to 2022.
- 🔐 License: CC BY 4.0.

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
@article{kovalyk2022papila,
title={PAPILA: Dataset with fundus images and clinical data of both eyes of the same patient for glaucoma assessment},
author={Kovalyk, Oleksandr and Morales-S{\'a}nchez, Juan and Verd{\'u}-Monedero, Rafael and Sell{\'e}s-Navarro, Inmaculada and Palaz{\'o}n-Cabanes, Ana and Sancho-G{\'o}mez, Jos{\'e}-Luis},
journal={Scientific Data},
volume={9},
number={1},
pages={291},
year={2022}
}
```

---
