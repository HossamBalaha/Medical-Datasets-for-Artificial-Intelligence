### 🧠 iSeg

**Study**: Sun, et al. (2021). Multi-Site Infant Brain Segmentation Algorithm: The iSeg-2019 Challenge. IEEE
Transactions on Medical Imaging.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                 |
|-------------------------|---------------------------------------------------------|
| **📛 Title**            | iSeg                                                    |
| **🔗 Source**           | https://iseg2019.web.unc.edu/                           |
| **🧠 Target Organ**     | Brain (Cerebrospinal fluid, grey matter, white matter.) |
| **📅 Last Accessed**    | December 31, 2026                                       |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Infant brain tissue)                   |
| **📐 Image Size**       | ❓ Not specified in the source record                   |
| **📁 Data Format**      | NIfTI compressed volumes (.nii.gz)                      |
| **👥 Demographics**     | ❓ Not specified in the source record                   |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                   |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 23                                    |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI)      |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of cerebrospinal fluid, grey matter, white matter.
- **Target Structures**: 3 label(s) in the source record (Cerebrospinal fluid, grey matter, white matter)

#### 💡 Usage Notes

- 📅 The source record dates the collection to June 2019.
- ✅ Carries voxel-level annotations for cerebrospinal fluid, grey matter, white matter, assembled for segmentation
  research.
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
@ARTICLE{9339962,
author={Sun, Yue and Gao, Kun and Wu, Zhengwang and Li, Guannan and Zong, Xiaopeng and Lei, Zhihao and Wei, Ying and Ma, Jun and Yang, Xiaoping and Feng, Xue and Zhao, Li and Le Phan, Trung and Shin, Jitae and Zhong, Tao and Zhang, Yu and Yu, Lequan and Li, Caizi and Basnet, Ramesh and Ahmad, M. Omair and Swamy, M. N. S. and Ma, Wenao and Dou, Qi and Bui, Toan Duc and Noguera, Camilo Bermudez and Landman, Bennett and Gotlib, Ian H. and Humphreys, Kathryn L. and Shultz, Sarah and Li, Longchuan and Niu, Sijie and Lin, Weili and Jewells, Valerie and Shen, Dinggang and Li, Gang and Wang, Li},
journal={IEEE Transactions on Medical Imaging},
title={Multi-Site Infant Brain Segmentation Algorithms: The iSeg-2019 Challenge},
year={2021},
volume={40},
number={5},
pages={1363-1376},
doi={10.1109/TMI.2021.3055428}}
```

---
