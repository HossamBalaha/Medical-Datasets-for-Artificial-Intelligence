### 🧠 Brain TR: Tumor Recurrence after Gamma Knife Radiotherapy

**Study**: Wang, et al. (2023). A brain MRI dataset and baseline evaluations for tumor recurrence prediction after Gamma
Knife radiotherapy. Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                   |
|-------------------------|-----------------------------------------------------------|
| **📛 Title**            | Brain TR: Tumor Recurrence after Gamma Knife Radiotherapy |
| **🔗 Source**           | https://doi.org/10.7937/xb6d-py67                         |
| **🧠 Target Organ**     | Central Nervous System (Brain)                            |
| **📅 Last Accessed**    | December 18, 2026                                         |
| **🎯 Supported Tasks**  | ✂️ Segmentation (brain lesion)                            |
| **📐 Image Size**       | ❓ Not specified in the source record                     |
| **📁 Data Format**      | ❓ Not specified in the source record                     |
| **👥 Demographics**     | ❓ Not specified in the source record                     |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                     |

#### 📊 Dataset Composition

| Category                | Details                          |
|-------------------------|----------------------------------|
| **🖼️ Total Images**     | 228                              |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI) |
| **🔐 License**          | TCIA Restricted                  |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of brain lesion.
- **Target Structures**: 1 label(s) in the source record (brain lesion).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for brain lesion, built for segmentation research.
- 📅 The source record dates the collection to 2022.
- 🔐 License: TCIA Restricted.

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
@article{wang2023brain,
title={A brain MRI dataset and baseline evaluations for tumor recurrence prediction after Gamma Knife radiotherapy},
author={Wang, Yibin and Duggar, William Neil and Caballero, David Michael and Thomas, Toms Vengaloor and Adari, Neha and Mundra, Eswara Kumar and Wang, Haifeng},
journal={Scientific Data},
volume={10},
number={1},
pages={785},
year={2023}
}
```

---
