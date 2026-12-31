### 👁️ HRF

**Study**: Budai, et al. (2013). Robust vessel segmentation in fundus images. International journal of biomedical
imaging.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                             |
|-------------------------|-----------------------------------------------------|
| **📛 Title**            | HRF                                                 |
| **🔗 Source**           | https://www5.cs.fau.de/research/data/fundus-images/ |
| **👁️ Target Organ**     | Retina (Fundus blood vessels)                       |
| **📅 Last Accessed**    | December 31, 2026                                   |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Retinal vessels)                   |
| **📐 Image Size**       | 2336 × 3504 pixels                                  |
| **📁 Data Format**      | JPEG images and TIFF images (.tif)                  |
| **👥 Demographics**     | ❓ Not specified in the source record               |
| **🔄 Train/Test Split** | ❓ Not specified in the source record               |

| Category                | Details                                                     |
|-------------------------|-------------------------------------------------------------|
| **🖼️ Total Images**     | 45 fundus images (15 healthy, 15 diabetic, 15 glaucomatous) |
| **🏥 Imaging Modality** | Fundus photography                                          |
| **🔐 License**          | ❓ Not specified in the source record                       |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of fundus blood vessels.
- **Target Structures**: 1 label(s) in the source record (Fundus blood vessels)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2013.
- ✅ Carries voxel-level annotations for fundus blood vessels, assembled for segmentation research.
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
@article{budai2013robust,
title={Robust vessel segmentation in fundus images},
author={Budai, Attila and Bock, R{\"u}diger and Maier, Andreas and Hornegger, Joachim and Michelson, Georg and others},
journal={International journal of biomedical imaging},
volume={2013},
year={2013},
publisher={Hindawi}
}
```

---
