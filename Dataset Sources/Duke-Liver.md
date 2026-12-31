### 🫀 Duke-Liver

**Study**: Macdonald, et al. (2023). Duke Liver Dataset: A publicly available liver MRI dataset with liver segmentation
masks and series labels. Radiology: Artificial Intelligence.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                               |
|-------------------------|---------------------------------------|
| **📛 Title**            | Duke-Liver                            |
| **🔗 Source**           | https://zenodo.org/records/7774566    |
| **🩺 Target Organ**     | Digestive System (Liver)              |
| **📅 Last Accessed**    | December 18, 2026                     |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Liver)               |
| **📐 Image Size**       | ❓ Not specified in the source record |
| **📁 Data Format**      | ❓ Not specified in the source record |
| **👥 Demographics**     | ❓ Not specified in the source record |
| **🔄 Train/Test Split** | ❓ Not specified in the source record |

#### 📊 Dataset Composition

| Category                | Details                          |
|-------------------------|----------------------------------|
| **🖼️ Total Images**     | 310                              |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI) |
| **🔐 License**          | CC BY-NC-ND 4.0                  |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of liver.
- **Target Structures**: 1 label(s) in the source record (Liver).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for liver, built for segmentation research.
- 📅 The source record dates the collection to 2020.
- 🔐 License: CC BY-NC-ND 4.0.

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
@article{macdonald2023duke,
title={Duke Liver Dataset: A publicly available liver MRI dataset with liver segmentation masks and series labels},
author={Macdonald, Jacob A and Zhu, Zhe and Konkel, Brandon and Mazurowski, Maciej A and Wiggins, Walter F and Bashir, Mustafa R},
journal={Radiology: Artificial Intelligence},
volume={5},
number={5},
pages={e220275},
year={2023}
}
```

---
