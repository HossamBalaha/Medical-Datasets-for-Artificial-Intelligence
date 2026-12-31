### 🩸 FetoPlac

**Study**: Bano, et al. (2020). Deep Placental Vessel Segmentation for Fetoscopic Mosaicking. International Conference
on Medical Image Computing and Computer-Assisted Intervention.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                                                     |
|-------------------------|-------------------------------------------------------------------------------------------------------------|
| **📛 Title**            | FetoPlac                                                                                                    |
| **🔗 Source**           | https://weiss-develop.cs.ucl.ac.uk/fetoscopy-data/fetoscopy-placenta-dataset/fetoscopy-placenta-dataset.zip |
| **🩸 Target Organ**     | Vascular System (Arteries and Veins)                                                                        |
| **📅 Last Accessed**    | December 18, 2026                                                                                           |
| **🎯 Supported Tasks**  | ✂️ Segmentation (vessel)                                                                                    |
| **📐 Image Size**       | ❓ Not specified in the source record                                                                       |
| **📁 Data Format**      | ❓ Not specified in the source record                                                                       |
| **👥 Demographics**     | ❓ Not specified in the source record                                                                       |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                                                       |

#### 📊 Dataset Composition

| Category                | Details                           |
|-------------------------|-----------------------------------|
| **🖼️ Total Images**     | 482                               |
| **🏥 Imaging Modality** | Fetoscopic Optical Camera Imaging |
| **🔐 License**          | CC BY-NC-SA                       |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of vessel.
- **Target Structures**: 1 label(s) in the source record (vessel).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for vessel, built for segmentation research.
- 📅 The source record dates the collection to 2020.
- 🔐 License: CC BY-NC-SA.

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
@inproceedings{bano2020vessel,
title={Deep Placental Vessel Segmentation for Fetoscopic Mosaicking},
author={Bano, Sophia and Vasconcelos, Francisco and Shepherd, Luke M. and Vander Poorten, Emmanue and Vercauteren, Tom and Ourselin, Sebastien and David, Anna L. and Deprest, Jan and Stoyanov, Danail},
booktitle={International Conference on Medical Image Computing and Computer-Assisted Intervention},
year={2020}
}
```

---
