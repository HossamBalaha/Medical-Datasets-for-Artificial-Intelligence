### 🩺 PENGWIN

**Study**: Liu, et al. (2025). Preoperative fracture reduction planning for image-guided pelvic trauma surgery: A
comprehensive pipeline with learning. Medical Image Analysis.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                              |
|-------------------------|------------------------------------------------------|
| **📛 Title**            | PENGWIN                                              |
| **🔗 Source**           | https://doi.org/10.5281/zenodo.10927452              |
| **🩺 Target Organ**     | Pelvic Region (Prostate, Bladder, Cervix, Symphysis) |
| **📅 Last Accessed**    | December 18, 2026                                    |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Pelvic fracture)                    |
| **📐 Image Size**       | ❓ Not specified in the source record                |
| **📁 Data Format**      | ❓ Not specified in the source record                |
| **👥 Demographics**     | ❓ Not specified in the source record                |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                |

#### 📊 Dataset Composition

| Category                | Details                                                          |
|-------------------------|------------------------------------------------------------------|
| **🖼️ Total Images**     | 100 and 50000 (the source list records these across its entries) |
| **🏥 Imaging Modality** | Computed Tomography (CT) and Radiography                         |
| **🔐 License**          | CC 4.0                                                           |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of pelvic fracture.
- **Target Structures**: 30 label(s) in the source record (Pelvic fracture).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for pelvic fracture, built for segmentation research.
- 📅 The source record dates the collection to 2024.
- 🔐 License: CC 4.0.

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
@article{PENGWIN-1,
title = {Preoperative fracture reduction planning for image-guided pelvic trauma surgery: A comprehensive pipeline with learning},
journal = {Medical Image Analysis},
volume = {102},
pages = {103506},
year = {2025},
author = {Yanzhen Liu and Sutuke Yibulayimu and Yudi Sang and Gang Zhu and Chao Shi and Chendi Liang and Qiyong Cao and Chunpeng Zhao and Xinbao Wu and Yu Wang},
}
```

---
