### 🩺 US Simulation and Segmentation (Abdominal Ultrasound)

**Study**: Vitale, et al. (2020). Improving realism in patient-specific abdominal ultrasound simulation using CycleGANs.
International journal of computer assisted radiology and surgery.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                    |
|-------------------------|------------------------------------------------------------|
| **📛 Title**            | US Simulation and Segmentation (Abdominal Ultrasound)      |
| **🔗 Source**           | https://www.kaggle.com/datasets/ignaciorlando/ussimandsegm |
| **🧬 Target Organ**     | Abdominal Region (Multi-organ)                             |
| **📅 Last Accessed**    | December 18, 2026                                          |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Abdomen organs)                           |
| **📐 Image Size**       | ❓ Not specified in the source record                      |
| **📁 Data Format**      | ❓ Not specified in the source record                      |
| **👥 Demographics**     | ❓ Not specified in the source record                      |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                      |

#### 📊 Dataset Composition

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 992                                   |
| **🏥 Imaging Modality** | Medical Ultrasound Imaging            |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of abdomen organs.
- **Target Structures**: 1 label(s) in the source record (Abdomen organs).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for abdomen organs, built for segmentation research.
- 📅 The source record dates the collection to 2020.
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
@article{vitale2020improving,
title={Improving realism in patient-specific abdominal ultrasound simulation using CycleGANs},
author={Vitale, Santiago and Orlando, Jos{\'e} Ignacio and Iarussi, Emmanuel and Larrabide, Ignacio},
journal={International journal of computer assisted radiology and surgery},
volume={15},
number={2},
pages={183--192},
year={2020}
}
```

---
