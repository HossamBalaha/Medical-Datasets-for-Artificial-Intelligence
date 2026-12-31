### 🗣️ Pituitary Neuroendocrine Tumor MRI Dataset

**Study**: Pandit, et al. (2025). Mapping Pituitary Neuroendocrine Tumors: An Annotated MRI Dataset Profiling Tumor and
Carotid Characteristics. Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                                                                                                                    |
|-------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **📛 Title**            | Pituitary Neuroendocrine Tumor MRI Dataset                                                                                                                                 |
| **🔗 Source**           | https://springernature.figshare.com/articles/dataset/Mapping_pituitary_neuroendocrine_tumors_an_annotated_MRI_dataset_profiling_tumor_and_carotid_characteristics/27894084 |
| **🗣️ Target Organ**     | Head and Neck Region                                                                                                                                                       |
| **📅 Last Accessed**    | December 18, 2026                                                                                                                                                          |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Pituitary Neuroendocrine Tumor / carotid)                                                                                                                 |
| **📐 Image Size**       | ❓ Not specified in the source record                                                                                                                                      |
| **📁 Data Format**      | ❓ Not specified in the source record                                                                                                                                      |
| **👥 Demographics**     | ❓ Not specified in the source record                                                                                                                                      |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                                                                                                                      |

#### 📊 Dataset Composition

| Category                | Details                          |
|-------------------------|----------------------------------|
| **🖼️ Total Images**     | 136                              |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI) |
| **🔐 License**          | CC BY 4.0                        |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of pituitary neuroendocrine tumor, carotid.
- **Target Structures**: 2 label(s) in the source record (Pituitary Neuroendocrine Tumor, carotid).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for pituitary neuroendocrine tumor, carotid, built for segmentation research.
- 📅 The source record dates the collection to 2025.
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
@article{pandit2025mapping,
title={Mapping Pituitary Neuroendocrine Tumors: An Annotated MRI Dataset Profiling Tumor and Carotid Characteristics},
author={Pandit, AS and Keenlyside, A and Khan, DZ and Reischer, G and Kamal, MA and Yoh, N and Jaunmuktane, Z and Borg, A and Dorward, NL and Baldeweg, SE and others},
journal={Scientific Data},
volume={12},
number={1},
pages={80},
year={2025},
publisher={Nature Publishing Group UK London}
}
```

---
