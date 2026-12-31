### 👁️ RIM-ONE DL

**Study**: Fumero-Batista, et al. (2020). RIM-ONE DL: A Unified Retinal Image Benchmark for Assessing Glaucoma with Deep
Learning. Journal of Glaucoma.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                 |
|-------------------------|-------------------------------------------------------------------------|
| **📛 Title**            | RIM-ONE DL                                                              |
| **🔗 Source**           | https://github.com/miag-ull/rim-one-dl                                  |
| **👁️ Target Organ**     | Eye (Eye)                                                               |
| **📅 Last Accessed**    | December 31, 2026                                                       |
| **🎯 Supported Tasks**  | 🏷️ Binary Classification (Glaucoma), ✂️ Segmentation (Optic nerve head) |
| **📐 Image Size**       | Variable (min 274 × 274 to max 790 × 790 pixels)                        |
| **📁 Data Format**      | ❓ Not specified in the source record                                   |
| **👥 Demographics**     | ❓ Not specified in the source record                                   |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                   |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 485                                   |
| **🏥 Imaging Modality** | Fundus photography                    |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of eye.
- **Target Structures**: 2 label(s) in the source record (Eye)

#### 🏷️ Classification Task Details

- **Task Type**: Classification of eye.
- **Number of Classes**: Binary (glaucoma vs. normal)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2020.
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
@article{RIMONEDLImageAnalStereol2346,
author = {Francisco José Fumero Batista and Tinguaro Diaz-Aleman and Jose Sigut and Silvia Alayon and Rafael Arnay and Denisse Angel-Pereira},
title = {RIM-ONE DL: A Unified Retinal Image Database for Assessing Glaucoma Using Deep Learning},
journal = {Image Analysis & Stereology},
volume = {39},
number = {3},
year = {2020},
keywords = {Convolutional Neural Networks; Deep Learning; Glaucoma Assessment; RIM-ONE},
issn = {1854-5165},
pages = {161--167},
doi = {10.5566/ias.2346},
url = {https://www.ias-iss.org/ojs/IAS/article/view/2346}
}
```

---
