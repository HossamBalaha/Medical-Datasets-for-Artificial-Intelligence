### 🫁 COVID-19-20-CTSEG

**Study**: Ma, et al. (2021). Towards Data-Efficient Learning: A Benchmark for COVID-19 CT Lung and Infection
Segmentation. Medical Physics.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                        |
|-------------------------|----------------------------------------------------------------|
| **📛 Title**            | COVID-19-20-CTSEG                                              |
| **🔗 Source**           | https://zenodo.org/records/3757476                             |
| **🫁 Target Organ**     | Respiratory System (Lungs / Chest)                             |
| **📅 Last Accessed**    | December 18, 2026                                              |
| **🎯 Supported Tasks**  | ✂️ Segmentation (COVID-19 Infections / left lung / right lung) |
| **📐 Image Size**       | ❓ Not specified in the source record                          |
| **📁 Data Format**      | ❓ Not specified in the source record                          |
| **👥 Demographics**     | ❓ Not specified in the source record                          |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                          |

#### 📊 Dataset Composition

| Category                | Details                  |
|-------------------------|--------------------------|
| **🖼️ Total Images**     | 20                       |
| **🏥 Imaging Modality** | Computed Tomography (CT) |
| **🔐 License**          | CC BY-NC-SA              |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of covid-19 infections, left lung, right lung.
- **Target Structures**: 3 label(s) in the source record (COVID-19 Infections, left lung, right lung).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for covid-19 infections, left lung, right lung, built for segmentation research.
- 📅 The source record dates the collection to 2020.
- 🔐 License: CC BY-NC-SA.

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
@article{MP-COVID-19-SegBenchmark,
title={Towards Data-Efficient Learning: A Benchmark for COVID-19 CT Lung and Infection Segmentation},
author = {Ma, Jun and Wang, Yixin and An, Xingle and Ge, Cheng and Yu, Ziqi and Chen, Jianan and Zhu, Qiongjie and Dong, Guoqiang and He, Jian and He, Zhiqiang and Cao, Tianjia and Zhu, Yuntao and Nie, Ziwei and Yang, Xiaoping},
journal = {Medical Physics},
volume = {48},
number = {3},
pages = {1197-1210},
doi = {https://doi.org/10.1002/mp.14676},
year = {2021}
}
```

---
