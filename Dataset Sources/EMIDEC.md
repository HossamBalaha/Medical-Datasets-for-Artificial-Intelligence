### ❤️ EMIDEC

**Study**: Lalande, et al. (2020). Emidec: a database usable for the automatic evaluation of myocardial infarction from
delayed-enhancement cardiac MRI. Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                        |
|-------------------------|--------------------------------------------------------------------------------|
| **📛 Title**            | EMIDEC                                                                         |
| **🔗 Source**           | https://emidec.com/                                                            |
| **❤️ Target Organ**     | Heart                                                                          |
| **📅 Last Accessed**    | December 31, 2026                                                              |
| **🎯 Supported Tasks**  | 🏷️ Binary Classification (Myocardial infarction), ✂️ Segmentation (Myocardium) |
| **📐 Image Size**       | ❓ Not specified in the source record                                          |
| **📁 Data Format**      | NIfTI compressed volumes (.nii.gz)                                             |
| **👥 Demographics**     | ❓ Not specified in the source record                                          |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                          |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 150                                   |
| **🏥 Imaging Modality** | Delayed-Enhancement MRI (LGE)         |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of the recorded target structures.
- **Target Structures**: As defined in the source record

#### 🏷️ Classification Task Details

- **Task Type**: Classification of myocardial infarction.
- **Number of Classes**: Binary (infarct vs. normal)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2020.
- ✅ Carries voxel-level annotations for heart, assembled for segmentation research.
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
@article{lalande2020emidec,
title={Emidec: a database usable for the automatic evaluation of myocardial infarction from delayed-enhancement cardiac MRI},
author={Lalande, Alain and Chen, Zhihao and Decourselle, Thomas and Qayyum, Abdul and Pommier, Thibaut and Lorgis, Luc and de la Rosa, Ezequiel and Cochet, Alexandre and Cottin, Yves and Ginhac, Dominique and others},
journal={Data},
volume={5},
number={4},
pages={89},
year={2020},
publisher={MDPI}
}
```

---
