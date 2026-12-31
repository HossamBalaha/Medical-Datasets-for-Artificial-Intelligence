### 🗣️ SegThy

**Study**: Kr\"onke, et al. (2022). Tracked 3D ultrasound and deep neural network-based thyroid segmentation reduce
interobserver variability in thyroid volumetry. Plos one.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                     |
|-------------------------|-------------------------------------------------------------|
| **📛 Title**            | SegThy                                                      |
| **🔗 Source**           | https://www.cs.cit.tum.de/camp/publications/segthy-dataset/ |
| **🗣️ Target Organ**     | Head and Neck Region                                        |
| **📅 Last Accessed**    | December 18, 2026                                           |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Thyroid / Carotid / Jugular Vein)          |
| **📐 Image Size**       | ❓ Not specified in the source record                       |
| **📁 Data Format**      | ❓ Not specified in the source record                       |
| **👥 Demographics**     | ❓ Not specified in the source record                       |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                       |

#### 📊 Dataset Composition

| Category                | Details                                                      |
|-------------------------|--------------------------------------------------------------|
| **🖼️ Total Images**     | 32 and 14 (the source list records these across its entries) |
| **🏥 Imaging Modality** | MRI and Ultrasound (Intraoperative Navigation)               |
| **🔐 License**          | CC BY license                                                |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of thyroid, carotid, jugular vein.
- **Target Structures**: 3 label(s) in the source record (Thyroid, Carotid, Jugular Vein).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for thyroid, carotid, jugular vein, built for segmentation research.
- 📅 The source record dates the collection to 2022.
- 🔐 License: CC BY license.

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
@article{kronke2022tracked,
title={Tracked 3D ultrasound and deep neural network-based thyroid segmentation reduce interobserver variability in thyroid volumetry},
author={Kr{\"o}nke, Markus and Eilers, Christine and Dimova, Desislava and K{\"o}hler, Melanie and Buschner, Gabriel and Schweiger, Lilit and Konstantinidou, Lemonia and Makowski, Marcus and Nagarajah, James and Navab, Nassir and others},
journal={Plos one},
volume={17},
number={7},
pages={e0268550},
year={2022},
publisher={Public Library of Science San Francisco, CA USA}
}
```

---
