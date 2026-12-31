### 🫁 USL / ULS23: Universal Lesion Segmentation

**Study**: de Grauw, et al. (2024). The ULS23 Challenge: a Baseline Model and Benchmark Dataset for 3D Universal Lesion
Segmentation in Computed Tomography. arXiv preprint arXiv:2406.05231.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                    |
|-------------------------|--------------------------------------------|
| **📛 Title**            | USL / ULS23: Universal Lesion Segmentation |
| **🔗 Source**           | https://github.com/MJJdG/ULS23/tree/main   |
| **🫁 Target Organ**     | Respiratory System (Lungs / Chest)         |
| **📅 Last Accessed**    | December 18, 2026                          |
| **🎯 Supported Tasks**  | ✂️ Segmentation (lesion)                   |
| **📐 Image Size**       | ❓ Not specified in the source record      |
| **📁 Data Format**      | ❓ Not specified in the source record      |
| **👥 Demographics**     | ❓ Not specified in the source record      |
| **🔄 Train/Test Split** | ❓ Not specified in the source record      |

#### 📊 Dataset Composition

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 38824                                 |
| **🏥 Imaging Modality** | Computed Tomography (CT)              |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of lesion.
- **Target Structures**: 1 label(s) in the source record (lesion).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for lesion, built for segmentation research.
- 📅 The source record dates the collection to 2023.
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
@article{de2024uls23,
title={The ULS23 Challenge: a Baseline Model and Benchmark Dataset for 3D Universal Lesion Segmentation in Computed Tomography},
author={de Grauw, MJJ and Scholten, E Th and Smit, EJ and Rutten, MJCM and Prokop, M and van Ginneken, B and Hering, A},
journal={arXiv preprint arXiv:2406.05231},
year={2024}
}
```

---
