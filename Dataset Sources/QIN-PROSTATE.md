### 🩺 QIN-PROSTATE

**Study**: Fedorov, et al. (2017). Multiparametric magnetic resonance imaging of the prostate: repeatability of volume
and apparent diffusion coefficient quantification. Investigative Radiology.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                       |
|-------------------------|-----------------------------------------------|
| **📛 Title**            | QIN-PROSTATE                                  |
| **🔗 Source**           | https://doi.org/10.7937/K9/TCIA.2018.MR1CKGND |
| **🩺 Target Organ**     | Pelvic Region (Prostate, Bladder, Rectum)     |
| **📅 Last Accessed**    | December 18, 2026                             |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Prostate and lesion)         |
| **📐 Image Size**       | ❓ Not specified in the source record         |
| **📁 Data Format**      | ❓ Not specified in the source record         |
| **👥 Demographics**     | ❓ Not specified in the source record         |
| **🔄 Train/Test Split** | ❓ Not specified in the source record         |

#### 📊 Dataset Composition

| Category                | Details                          |
|-------------------------|----------------------------------|
| **🖼️ Total Images**     | 66                               |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI) |
| **🔐 License**          | CC BY 4.0                        |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of prostate and lesion.
- **Target Structures**: 2 label(s) in the source record (Prostate and lesion).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for prostate and lesion, built for segmentation research.
- 📅 The source record dates the collection to 2020.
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
@article{fedorov2017multiparametric,
title={Multiparametric magnetic resonance imaging of the prostate: repeatability of volume and apparent diffusion coefficient quantification},
author={Fedorov, Andriy and Vangel, Mark G and Tempany, Clare M and Fennessy, Fiona M},
journal={Investigative Radiology},
volume={52},
number={9},
pages={538},
year={2017}
}
```

---
