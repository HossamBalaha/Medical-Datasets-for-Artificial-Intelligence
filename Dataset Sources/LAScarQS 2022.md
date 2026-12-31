### ❤️ LAScarQS 2022

**Study**: Li, et al. (2022). AtrialJSQnet: A New Framework for Joint Segmentation and Quantification of Left Atrium and
Atrial Scars. IEEE Journal of Biomedical and Health Informatics.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                                |
|-------------------------|----------------------------------------------------------------------------------------|
| **📛 Title**            | LAScarQS 2022                                                                          |
| **🔗 Source**           | https://zmiclab.github.io/projects/lascarqs22/                                         |
| **❤️ Target Organ**     | Heart (left atrium, left atrium scar)                                                  |
| **📅 Last Accessed**    | December 31, 2026                                                                      |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Left atrium and atrial scar), 🏷️ Classification (Scar quantification) |
| **📐 Image Size**       | ❓ Not specified in the source record                                                  |
| **📁 Data Format**      | NIfTI compressed volumes (.nii.gz)                                                     |
| **👥 Demographics**     | ❓ Not specified in the source record                                                  |
| **🔄 Train/Test Split** | ✅ Yes (60 training / 34 test)                                                         |

| Category                | Details                                                                     |
|-------------------------|-----------------------------------------------------------------------------|
| **🖼️ Total Images**     | Task 1: 60 for training, 34 for test; Task 2: 130 for training, 64 for test |
| **🏥 Imaging Modality** | Late Gadolinium Enhancement MRI                                             |
| **🔐 License**          | ❓ Not specified in the source record                                       |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of left atrium, left atrium scar.
- **Target Structures**: Task 1: 2, Task 2: 1 label(s) in the source record (left atrium, left atrium scar)

#### 🏷️ Classification Task Details

- **Task Type**: Classification of left atrium, left atrium scar.
- **Number of Classes**: Multiclass (2 target structures)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2022.
- ✅ Carries voxel-level annotations for left atrium, left atrium scar, assembled for segmentation research.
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
@article{li2022atrialjsqnet,
title={AtrialJSQnet: A New framework for joint segmentation and quantification of left atrium and scars incorporating spatial and shape information},
author={Li, Lei and Zimmer, Veronika A and Schnabel, Julia A and Zhuang, Xiahai},
journal={Medical image analysis},
volume={76},
pages={102303},
year={2022},
publisher={Elsevier}
}
@article{li2022medical,
title={Medical image analysis on left atrial LGE MRI for atrial fibrillation studies: A review},
author={Li, Lei and Zimmer, Veronika A and Schnabel, Julia A and Zhuang, Xiahai},
journal={Medical image analysis},
volume={77},
pages={102360},
year={2022},
publisher={Elsevier}
}

@inproceedings{li2021atrialgeneral,
title={AtrialGeneral: domain generalization for left atrial segmentation of multi-center LGE MRIs},
author={Li, Lei and Zimmer, Veronika A and Schnabel, Julia A and Zhuang, Xiahai},
booktitle={Medical Image Computing and Computer Assisted Intervention--MICCAI 2021: 24th International Conference, Strasbourg, France, September 27--October 1, 2021, Proceedings, Part VI 24},
pages={557--566},
year={2021},
organization={Springer}
}
```

---
