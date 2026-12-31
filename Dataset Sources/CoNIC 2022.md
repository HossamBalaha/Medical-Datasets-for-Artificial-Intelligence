### 🧫 CoNIC 2022

**Study**: Graham, et al. (2021). Lizard: A Large-Scale Dataset for Instance Segmentation of Colorectal Polyps. arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                 |
|-------------------------|-------------------------------------------------------------------------|
| **📛 Title**            | CoNIC 2022                                                              |
| **🔗 Source**           | https://conic-challenge.grand-challenge.org/                            |
| **🧫 Target Organ**     | Cells (Cell)                                                            |
| **📅 Last Accessed**    | December 31, 2026                                                       |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Nuclei), 🏷️ Multiclass Classification (Nuclear atypia) |
| **📐 Image Size**       | 256 × 256 pixels                                                        |
| **📁 Data Format**      | ❓ Not specified in the source record                                   |
| **👥 Demographics**     | ❓ Not specified in the source record                                   |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                   |

| Category                | Details                                    |
|-------------------------|--------------------------------------------|
| **🖼️ Total Images**     | 4,981 histology tiles with ~490,000 nuclei |
| **🏥 Imaging Modality** | Histopathology                             |
| **🔐 License**          | ❓ Not specified in the source record      |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of cell.
- **Target Structures**: 7 label(s) in the source record (Cell)

#### 🏷️ Classification Task Details

- **Task Type**: Classification of cell.
- **Number of Classes**: Multiclass (6 nuclei classes)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2022.
- ✅ Carries voxel-level annotations for cell, assembled for segmentation research.
- 🔐 License: ❓ Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect                  | Recommendation                                                                                                                                                                      |
|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Structure Balance**   | The target structures differ in size and prevalence; report per-structure Dice and surface distances, not only the case-level mean.                                                 |
| **Class Balance**       | The class frequencies are uneven; report per-class precision, recall, and F1 alongside the overall accuracy, and consider class weighting or resampling.                            |
| **External Validation** | A single-center or single-scanner collection transfers poorly; validate any trained model on an external cohort before drawing clinical conclusions.                                |
| **Split Discipline**    | Follow the publisher's official train/validation/test split when one ships with the data; for challenge collections, keep the held-out set untouched for leaderboard comparability. |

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
@inproceedings{graham2021lizard,
title={Lizard: a large-scale dataset for colonic nuclear instance segmentation and classification},
author={Graham, Simon and Jahanifar, Mostafa and Azam, Ayesha and Nimir, Mohammed and Tsang, Yee-Wah and Dodd, Katherine and Hero, Emily and Sahota, Harvir and Tank, Atisha and Benes, Ksenija and others},
booktitle={Proceedings of the IEEE/CVF International Conference on Computer Vision},
pages={684--693},
year={2021}
}
@article{graham2111conic,
title={Conic: Colon nuclei identification and counting challenge 2022. arXiv 2021},
author={Graham, S and Jahanifar, M and Vu, QD and Hadjigeorghiou, G and Leech, T and Snead, D and Raza, SEA and Minhas, F and Rajpoot, N},
journal={arXiv preprint arXiv:2111.14485}
}
```

---
