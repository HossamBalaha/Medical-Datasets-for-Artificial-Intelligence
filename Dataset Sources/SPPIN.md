### 🧠 SPPIN

**Study**: Buser, et al. (2023). Surgical Planning in Pediatric Neuro-Oncology. arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                        |
|-------------------------|----------------------------------------------------------------|
| **📛 Title**            | SPPIN                                                          |
| **🔗 Source**           | https://sppin.grand-challenge.org/sppin/                       |
| **🧠 Target Organ**     | Brain (Tumour)                                                 |
| **📅 Last Accessed**    | December 31, 2026                                              |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Pediatric brain tumors for surgical planning) |
| **📐 Image Size**       | ❓ Not specified in the source record                          |
| **📁 Data Format**      | NIfTI compressed volumes (.nii.gz)                             |
| **👥 Demographics**     | ❓ Not specified in the source record                          |
| **🔄 Train/Test Split** | ✅ Yes (80 training / 7 validation)                            |

| Category                | Details                                         |
|-------------------------|-------------------------------------------------|
| **🖼️ Total Images**     | 80 for training, 7 for validation, 24 for test. |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI)                |
| **🔐 License**          | ❓ Not specified in the source record           |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of tumour.
- **Target Structures**: 1 label(s) in the source record (Tumour)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2023.
- ✅ Carries voxel-level annotations for tumour, assembled for segmentation research.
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
@inproceedings{buser2023surgical,
author = {Myrthe A.D. Buser and Alida F.W. van der Steeg and Dominique C. Simons and Marc H.W.A. Wijnen and Annemieke S. Littooij and Annemiek H. ter Brugge and Iris N. Vos and Bas H.M. van der Velden},
title = {Surgical Planning in Pediatric Neuroblastoma},
booktitle = {International Conference on Medical Image Computing and Computer Assisted Intervention (MICCAI) 2023},
year = {2023},
publisher = {Zenodo},
url = {https://doi.org/10.5281/zenodo.7848306}
}
```

---
