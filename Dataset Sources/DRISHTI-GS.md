### 👁️ DRISHTI-GS

**Study**: Sivaswamy, et al. (2014). Drishti-GS: Retinal image dataset for optic nerve head(ONH) segmentation. 2014 IEEE
11th International Symposium on Biomedical Imaging (ISBI).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                                        |
|-------------------------|------------------------------------------------------------------------------------------------|
| **📛 Title**            | DRISHTI-GS                                                                                     |
| **🔗 Source**           | https://www.kaggle.com/datasets/lokeshsaipureddi/drishtigs-retina-dataset-for-onh-segmentation |
| **👁️ Target Organ**     | Eye (Eye)                                                                                      |
| **📅 Last Accessed**    | December 31, 2026                                                                              |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Optic disc and cup), 🏷️ Binary Classification                                 |
| **📐 Image Size**       | 2896 × 1944 pixels                                                                             |
| **📁 Data Format**      | PNG images                                                                                     |
| **👥 Demographics**     | ❓ Not specified in the source record                                                          |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                                          |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 101                                   |
| **🏥 Imaging Modality** | Fundus photography                    |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of eye.
- **Target Structures**: 2 label(s) in the source record (Eye)

#### 🏷️ Classification Task Details

- **Task Type**: Classification of eye.
- **Number of Classes**: Binary (glaucoma vs. normal)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2014.
- ✅ Carries voxel-level annotations for eye, assembled for segmentation research.
- 🔐 License: ❓ Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect                  | Recommendation                                                                                                                                                                      |
|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Sparse Foreground**   | A single target structure makes the mask sparse; track Dice alongside boundary or Hausdorff metrics, and consider boundary-weighted or topology-aware losses.                       |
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
@INPROCEEDINGS{6867807,
author={Sivaswamy, Jayanthi and Krishnadas, S. R. and Datt Joshi, Gopal and Jain, Madhulika and Syed Tabish, A. Ujjwaft},
booktitle={2014 IEEE 11th International Symposium on Biomedical Imaging (ISBI)},
title={Drishti-GS: Retinal image dataset for optic nerve head(ONH) segmentation},
year={2014},
volume={},
number={},
pages={53-56},
keywords={Image segmentation;Retina;Optical imaging;Manuals;Shape;Image color analysis;Glaucoma;Dataset;Optic Nerve Head;Cup;Optic Disk},
doi={10.1109/ISBI.2014.6867807}}
```

---
