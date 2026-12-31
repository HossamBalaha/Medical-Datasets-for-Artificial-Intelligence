### ❤️ HMC-QU

**Study**: Degerli, et al. (2024). Early myocardial infarction detection over multi-view echocardiography. Biomedical
Signal Processing and Control.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                    |
|-------------------------|------------------------------------------------------------|
| **📛 Title**            | HMC-QU                                                     |
| **🔗 Source**           | https://www.kaggle.com/datasets/aysendegerli/hmcqu-dataset |
| **❤️ Target Organ**     | Cardiovascular System (Heart)                              |
| **📅 Last Accessed**    | December 18, 2026                                          |
| **🎯 Supported Tasks**  | ✂️ Segmentation (left ventricle)                           |
| **📐 Image Size**       | ❓ Not specified in the source record                      |
| **📁 Data Format**      | ❓ Not specified in the source record                      |
| **👥 Demographics**     | ❓ Not specified in the source record                      |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                      |

#### 📊 Dataset Composition

| Category                | Details                    |
|-------------------------|----------------------------|
| **🖼️ Total Images**     | 4607                       |
| **🏥 Imaging Modality** | Medical Ultrasound Imaging |
| **🔐 License**          | CC BY-NC-SA                |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of left ventricle.
- **Target Structures**: 1 label(s) in the source record (left ventricle).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for left ventricle, built for segmentation research.
- 📅 The source record dates the collection to 2024.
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
@article{degerli2024early,
title={Early myocardial infarction detection over multi-view echocardiography},
author={Degerli, Aysen and Kiranyaz, Serkan and Hamid, Tahir and Mazhar, Rashid and Gabbouj, Moncef},
journal={Biomedical Signal Processing and Control},
volume={87},
pages={105448},
year={2024}
}
```

---
