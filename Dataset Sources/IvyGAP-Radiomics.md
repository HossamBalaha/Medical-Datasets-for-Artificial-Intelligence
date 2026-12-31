### 🧠 IvyGAP-Radiomics

**Study**: Pati, et al. (2020). Reproducibility Analysis of Multi-Institutional Brain Tumor Segmentation and Radiomics.
arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                     |
|-------------------------|-----------------------------------------------------------------------------|
| **📛 Title**            | IvyGAP-Radiomics                                                            |
| **🔗 Source**           | https://www.cancerimagingarchive.net/analysis-result/ivygap-radiomics/      |
| **🧠 Target Organ**     | Brain (Brain)                                                               |
| **📅 Last Accessed**    | December 31, 2026                                                           |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Glioblastoma sub-regions), 🔄 Radiomics Feature Extraction |
| **📐 Image Size**       | ❓ Not specified in the source record                                       |
| **📁 Data Format**      | NIfTI compressed volumes (.nii.gz)                                          |
| **👥 Demographics**     | ❓ Not specified in the source record                                       |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                       |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 31                                    |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI)      |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of brain.
- **Target Structures**: 3 label(s) in the source record (Brain)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2023.
- ✅ Carries voxel-level annotations for brain, assembled for segmentation research.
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
@article{pati2020reproducibility,
title={Reproducibility analysis of multi-institutional paired expert annotations and radiomic features of the Ivy Glioblastoma Atlas Project (Ivy GAP) dataset},
author={Pati, Sarthak and Verma, Ruchika and Akbari, Hamed and Bilello, Michel and Hill, Virginia B and Sako, Chiharu and Correa, Ramon and Beig, Niha and Venet, Ludovic and Thakur, Siddhesh and others},
journal={Medical physics},
volume={47},
number={12},
pages={6039--6052},
year={2020},
publisher={Wiley Online Library}
}
```

---
