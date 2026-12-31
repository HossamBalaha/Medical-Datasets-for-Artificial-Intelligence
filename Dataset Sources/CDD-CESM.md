### 🫀 CDD-CESM

**Study**: Khaled, et al. (2022). Categorized contrast enhanced mammography dataset for diagnostic and artificial
intelligence research. Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                               |
|-------------------------|---------------------------------------|
| **📛 Title**            | CDD-CESM                              |
| **🔗 Source**           | https://doi.org/10.7937/29kw-ae92     |
| **🎀 Target Organ**     | Mammary Gland / Breast Tissue         |
| **📅 Last Accessed**    | December 18, 2026                     |
| **🎯 Supported Tasks**  | ✂️ Segmentation (lesion)              |
| **📐 Image Size**       | ❓ Not specified in the source record |
| **📁 Data Format**      | ❓ Not specified in the source record |
| **👥 Demographics**     | ❓ Not specified in the source record |
| **🔄 Train/Test Split** | ❓ Not specified in the source record |

#### 📊 Dataset Composition

| Category                | Details                     |
|-------------------------|-----------------------------|
| **🖼️ Total Images**     | 1233                        |
| **🏥 Imaging Modality** | Digital Mammography (X-ray) |
| **🔐 License**          | CC BY 4.0                   |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of lesion.
- **Target Structures**: 1 label(s) in the source record (lesion).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for lesion, built for segmentation research.
- 📅 The source record dates the collection to 2021.
- 🔐 License: CC BY 4.0.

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
@article{khaled2022categorized,
title={Categorized contrast enhanced mammography dataset for diagnostic and artificial intelligence research},
author={Khaled, Rana and Helal, Maha and Alfarghaly, Omar and Mokhtar, Omnia and Elkorany, Abeer and El Kassas, Hebatalla and Fahmy, Aly},
journal={Scientific Data},
volume={9},
number={1},
pages={122},
year={2022}
}
```

---
