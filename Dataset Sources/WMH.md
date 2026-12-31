### 🧠 WMH

**Study**: Kuijf, et al. (2019). Standardized assessment of automatic segmentation of white matter hyperintensities and
results of the WMH segmentation challenge. IEEE Transactions on Medical Imaging.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                          |
|-------------------------|--------------------------------------------------|
| **📛 Title**            | WMH                                              |
| **🔗 Source**           | https://wmh.isi.uu.nl/                           |
| **🧠 Target Organ**     | Central Nervous System (Brain)                   |
| **📅 Last Accessed**    | December 18, 2026                                |
| **🎯 Supported Tasks**  | ✂️ Segmentation (White matter hyper-intensities) |
| **📐 Image Size**       | ❓ Not specified in the source record            |
| **📁 Data Format**      | ❓ Not specified in the source record            |
| **👥 Demographics**     | ❓ Not specified in the source record            |
| **🔄 Train/Test Split** | ❓ Not specified in the source record            |

#### 📊 Dataset Composition

| Category                | Details                          |
|-------------------------|----------------------------------|
| **🖼️ Total Images**     | 60                               |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI) |
| **🔐 License**          | CC BY 4.0                        |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of white matter hyper-intensities.
- **Target Structures**: 1 label(s) in the source record (White matter hyper-intensities).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for white matter hyper-intensities, built for segmentation research.
- 📅 The source record dates the collection to 2022.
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
@article{kuijf2019standardized,
title={Standardized assessment of automatic segmentation of white matter hyperintensities and results of the WMH segmentation challenge},
author={Kuijf, Hugo J and Biesbroek, J Matthijs and De Bresser, Jeroen and Heinen, Rutger and Andermatt, Simon and Bento, Mariana and Berseth, Matt and Belyaev, Mikhail and Cardoso, M Jorge and Casamitjana, Adria and others},
journal={IEEE Transactions on Medical Imaging},
volume={38},
number={11},
pages={2556--2568},
year={2019}
}
```

---
