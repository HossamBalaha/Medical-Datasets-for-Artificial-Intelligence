### 🧠 BONBID-HIE

**Study**: Bao, et al. (2025). BOston Neonatal Brain Injury Data for Hypoxic Ischemic Encephalopathy (BONBID-HIE): I.
MRI and Lesion Labeling. Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                   |
|-------------------------|-----------------------------------------------------------|
| **📛 Title**            | BONBID-HIE                                                |
| **🔗 Source**           | https://zenodo.org/records/10602767                       |
| **🧠 Target Organ**     | Central Nervous System (Brain)                            |
| **📅 Last Accessed**    | December 18, 2026                                         |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Hypoxic ischemic encephalopathy lesions) |
| **📐 Image Size**       | ❓ Not specified in the source record                     |
| **📁 Data Format**      | ❓ Not specified in the source record                     |
| **👥 Demographics**     | ❓ Not specified in the source record                     |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                     |

#### 📊 Dataset Composition

| Category                | Details                          |
|-------------------------|----------------------------------|
| **🖼️ Total Images**     | 133                              |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI) |
| **🔐 License**          | CC BY-NC-ND 2.5                  |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of hypoxic ischemic encephalopathy lesions.
- **Target Structures**: 1 label(s) in the source record (Hypoxic ischemic encephalopathy lesions).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for hypoxic ischemic encephalopathy lesions, built for segmentation research.
- 📅 The source record dates the collection to 2025.
- 🔐 License: CC BY-NC-ND 2.5.

#### ⚠️ Usage Considerations

| Aspect                | Recommendation                                                                                                                                                                      |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Sparse Foreground** | A single target structure makes the mask sparse; track Dice alongside boundary or Hausdorff metrics, and consider boundary-weighted or topology-aware losses.                       |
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
@article{bao2025boston,
title={BOston Neonatal Brain Injury Data for Hypoxic Ischemic Encephalopathy (BONBID-HIE): I. MRI and Lesion Labeling},
author={Bao, Rina and Song, Ya’nan and Bates, Sara V and Weiss, Rebecca J and Foster, Anna N and Jaimes, Camilo and Sotardi, Susan and Zhang, Yue and Hirschtick, Randy L and Grant, P Ellen and others},
journal={Scientific Data},
volume={12},
number={1},
pages={53},
year={2025},
publisher={Nature Publishing Group UK London}
}
```

---
