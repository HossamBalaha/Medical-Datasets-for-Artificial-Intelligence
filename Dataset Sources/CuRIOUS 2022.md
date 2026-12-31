### 🧠 CuRIOUS 2022

**Study**: Xiao, et al. (2017). REtroSpective Evaluation of Cerebral Tumors (RESECT): a clinical database of
pre-operative MRI and intra-operative ultrasound in low-grade glioma surgeries. Medical Physics.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                    |
|-------------------------|------------------------------------------------------------|
| **📛 Title**            | CuRIOUS 2022                                               |
| **🔗 Source**           | https://curious2022.grand-challenge.org                    |
| **🧠 Target Organ**     | Brain (Brain tumor (area of brain tumor removed))          |
| **📅 Last Accessed**    | December 31, 2026                                          |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Brain tumor on intraoperative ultrasound) |
| **📐 Image Size**       | ❓ Not specified in the source record                      |
| **📁 Data Format**      | NIfTI compressed volumes (.nii.gz)                         |
| **👥 Demographics**     | ❓ Not specified in the source record                      |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                      |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 23 intraoperative ultrasound volumes  |
| **🏥 Imaging Modality** | Ultrasound                            |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of brain tumor (area of brain tumor removed).
- **Target Structures**: 1 label(s) in the source record (Brain tumor (area of brain tumor removed))

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2022.
- ✅ Carries voxel-level annotations for brain tumor (area of brain tumor removed), assembled for segmentation research.
- 🔐 License: ❓ Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect                | Recommendation                                                                                                                                                                      |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Sparse Foreground** | A single target structure makes the mask sparse; track Dice alongside boundary or Hausdorff metrics, and consider boundary-weighted or topology-aware losses.                       |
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
@article{Xiao2017RESECT,
title={REtroSpective Evaluation of Cerebral Tumors (RESECT): a clinical database of pre-operative MRI and intra-operative ultrasound in low-grade glioma surgeries},
author={Xiao, Y. and Fortin, M. and Unsg{\aa}rd, G. and Rivaz, H. and Reinertsen, I.},
journal={Medical Physics},
volume={44},
number={7},
pages={3875--3882},
year={2017}
}

@article{Behboodi2022RESECTSEG,
title={RESECT-SEG: Open access annotations of intra-operative brain tumor ultrasound images},
author={Behboodi, B. and Carton, F.X. and Chabanas, M. and De Ribaupierre, S. and Solheim, O. and Munkvold, B.K.R. and Rivaz, H. and Xiao, Y. and Reinertsen, I.},
journal={arXiv preprint arXiv:2207.07494},
year={2022}
}
```

---
