### 🫁 COVID-19-20

**Study**: Roth, et al. (2022). Rapid artificial intelligence solutions in a pandemic—The COVID-19-20 Lung CT Lesion
Segmentation Challenge. Medical Image Analysis.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                              |
|-------------------------|------------------------------------------------------|
| **📛 Title**            | COVID-19-20                                          |
| **🔗 Source**           | https://covid-segmentation.grand-challenge.org/Data/ |
| **🫁 Target Organ**     | Respiratory System (Lungs / Chest)                   |
| **📅 Last Accessed**    | December 18, 2026                                    |
| **🎯 Supported Tasks**  | ✂️ Segmentation (COVID-19 lesions)                   |
| **📐 Image Size**       | ❓ Not specified in the source record                |
| **📁 Data Format**      | ❓ Not specified in the source record                |
| **👥 Demographics**     | ❓ Not specified in the source record                |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                |

#### 📊 Dataset Composition

| Category                | Details                  |
|-------------------------|--------------------------|
| **🖼️ Total Images**     | 199                      |
| **🏥 Imaging Modality** | Computed Tomography (CT) |
| **🔐 License**          | CC BY                    |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of covid-19 lesions.
- **Target Structures**: 1 label(s) in the source record (COVID-19 lesions).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for covid-19 lesions, built for segmentation research.
- 📅 The source record dates the collection to 2020.
- 🔐 License: CC BY.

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
@article{roth2022rapid,
title={Rapid artificial intelligence solutions in a pandemic—The COVID-19-20 Lung CT Lesion Segmentation Challenge},
author={Roth, Holger R and Xu, Ziyue and Tor-D{\'\i}ez, Carlos and Jacob, Ramon Sanchez and Zember, Jonathan and Molto, Jose and Li, Wenqi and Xu, Sheng and Turkbey, Baris and Turkbey, Evrim and others},
journal={Medical Image Analysis},
volume={82},
pages={102605},
year={2022}
}
```

---
