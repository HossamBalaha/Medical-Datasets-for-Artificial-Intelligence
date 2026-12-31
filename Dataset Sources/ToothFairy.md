### 🗣️ ToothFairy

**Study**: Cipriano, et al. (2022). Deep Segmentation of the Mandibular Canal in 3D Cone-Beam Computed Tomography.
arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                            |
|-------------------------|----------------------------------------------------|
| **📛 Title**            | ToothFairy                                         |
| **🔗 Source**           | https://toothfairy.grand-challenge.org/toothfairy/ |
| **🗣️ Target Organ**     | Oral Cavity (Inferior Alveolar Nerve)              |
| **📅 Last Accessed**    | December 31, 2026                                  |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Mandibular canals on CBCT)        |
| **📐 Image Size**       | ❓ Not specified in the source record              |
| **📁 Data Format**      | NumPy arrays (.npy)                                |
| **👥 Demographics**     | ❓ Not specified in the source record              |
| **🔄 Train/Test Split** | ❓ Not specified in the source record              |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 443                                   |
| **🏥 Imaging Modality** | Cone-Beam Computed Tomography (CBCT)  |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of inferior alveolar nerve.
- **Target Structures**: 1 label(s) in the source record (Inferior Alveolar Nerve)

#### 💡 Usage Notes

- 📅 The source record dates the collection to March 2023.
- ✅ Carries voxel-level annotations for inferior alveolar nerve, assembled for segmentation research.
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
@article{2022IEEEAccess,
author={Cipriano, Marco and Allegretti, Stefano and Bolelli, Federico and Di Bartolomeo, Mattia and Pollastri, Federico and Pellacani, Arrigo and Minafra, Paolo and Anesi, Alexandre and Grana, Costantino},
title={Deep Segmentation of the Mandibular Canal: a New 3D Annotated Dataset of CBCT Volumes},
journal={IEEE Access},
year={2022},
volume={10},
pages={11500--11510},
publisher={IEEE},
issn={2169-3536},
doi={10.1109/ACCESS.2022.3144840}
}

@inproceedings{2022CVPR,
author={Cipriano, Marco and Allegretti, Stefano and Bolelli, Federico and Pollastri, Federico and Grana, Costantino},
title={Improving Segmentation of the Inferior Alveolar Nerve through Deep Label Propagation},
booktitle={Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)},
year={2022},
pages={21137--21146},
publisher={IEEE},
venue={New Orleans, USA},
month={Jun}
}
```

---
