### 👁️ RETOUCH

**Study**: Bogunović, et al. (2019). RETOUCH: The Retinal OCT Fluid Detection and Segmentation Benchmark Challenge.
Medical Image Analysis.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                   |
|-------------------------|-------------------------------------------|
| **📛 Title**            | RETOUCH                                   |
| **🔗 Source**           | https://retouch.grand-challenge.org/Home/ |
| **👁️ Target Organ**     | Eye (Retianl)                             |
| **📅 Last Accessed**    | December 31, 2026                         |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Retinal fluid on OCT)    |
| **📐 Image Size**       | ❓ Not specified in the source record     |
| **📁 Data Format**      | MetaImage headers (.mhd/.raw)             |
| **👥 Demographics**     | ❓ Not specified in the source record     |
| **🔄 Train/Test Split** | ❓ Not specified in the source record     |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 112                                   |
| **🏥 Imaging Modality** | Optical Coherence Tomography (OCT)    |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of retianl.
- **Target Structures**: 3 label(s) in the source record (Retianl)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2017.
- ✅ Carries voxel-level annotations for retianl, assembled for segmentation research.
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
@article{bogunovic2019retouch,
title={RETOUCH: The retinal OCT fluid detection and segmentation benchmark and challenge},
author={Bogunovi{\'c}, Hrvoje and Venhuizen, Freerk and Klimscha, Sophie and Apostolopoulos, Stefanos and Bab-Hadiashar, Alireza and Bagci, Ulas and Beg, Mirza Faisal and Bekalo, Loza and Chen, Qiang and Ciller, Carlos and others},
journal={IEEE transactions on medical imaging},
volume={38},
number={8},
pages={1858--1874},
year={2019},
publisher={IEEE}
}
```

---
