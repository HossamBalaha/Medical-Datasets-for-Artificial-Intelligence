### ❤️ M&Ms: Multi-Centre, Multi-Vendor and Multi-Disease Cardiac Segmentation

**Study**: Campello, et al. (2021). Multi-centre, multi-vendor and multi-disease cardiac segmentation: the M\&Ms
challenge. IEEE Transactions on Medical Imaging.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                 |
|-------------------------|-------------------------------------------------------------------------|
| **📛 Title**            | M&Ms: Multi-Centre, Multi-Vendor and Multi-Disease Cardiac Segmentation |
| **🔗 Source**           | https://www.ub.edu/mnms/                                                |
| **❤️ Target Organ**     | Cardiovascular System (Heart)                                           |
| **📅 Last Accessed**    | December 18, 2026                                                       |
| **🎯 Supported Tasks**  | ✂️ Segmentation (LV / Myocardium / RV)                                  |
| **📐 Image Size**       | ❓ Not specified in the source record                                   |
| **📁 Data Format**      | ❓ Not specified in the source record                                   |
| **👥 Demographics**     | ❓ Not specified in the source record                                   |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                   |

#### 📊 Dataset Composition

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 150                                   |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI)      |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of lv, myocardium, rv.
- **Target Structures**: 3 label(s) in the source record (LV, Myocardium, RV).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for lv, myocardium, rv, built for segmentation research.
- 📅 The source record dates the collection to 2021.
- 🔐 License: ❓ Not specified in the source record.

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
@article{campello2021multi,
title={Multi-centre, multi-vendor and multi-disease cardiac segmentation: the M\&Ms challenge},
author={Campello, Victor M and Gkontra, Polyxeni and Izquierdo, Cristian and Martin-Isla, Carlos and Sojoudi, Alireza and Full, Peter M and Maier-Hein, Klaus and Zhang, Yao and He, Zhiqiang and Ma, Jun and others},
journal={IEEE Transactions on Medical Imaging},
volume={40},
number={12},
pages={3543--3554},
year={2021}
}
```

---
