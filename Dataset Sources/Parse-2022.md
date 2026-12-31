### 🫁 Parse 2022

**Study**: Luo, et al. (2023). Efficient automatic segmentation for multi-level pulmonary arteries: The PARSE challenge.
arXiv preprint arXiv:2304.03708.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                        |
|-------------------------|------------------------------------------------|
| **📛 Title**            | Parse 2022                                     |
| **🔗 Source**           | https://parse2022.grand-challenge.org/Dataset/ |
| **🫁 Target Organ**     | Respiratory System (Lungs / Chest)             |
| **📅 Last Accessed**    | December 18, 2026                              |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Pulmonary Artery)             |
| **📐 Image Size**       | ❓ Not specified in the source record          |
| **📁 Data Format**      | ❓ Not specified in the source record          |
| **👥 Demographics**     | ❓ Not specified in the source record          |
| **🔄 Train/Test Split** | ❓ Not specified in the source record          |

#### 📊 Dataset Composition

| Category                | Details                  |
|-------------------------|--------------------------|
| **🖼️ Total Images**     | 130                      |
| **🏥 Imaging Modality** | Computed Tomography (CT) |
| **🔐 License**          | CC BY-NC-ND 6.0          |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of pulmonary artery.
- **Target Structures**: 1 label(s) in the source record (Pulmonary Artery).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for pulmonary artery, built for segmentation research.
- 📅 The source record dates the collection to 2022.
- 🔐 License: CC BY-NC-ND 6.0.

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
@article{luo2023efficient,
title={Efficient automatic segmentation for multi-level pulmonary arteries: The PARSE challenge},
author={Luo, Gongning and Wang, Kuanquan and Liu, Jun and Li, Shuo and Liang, Xinjie and Li, Xiangyu and Gan, Shaowei and Wang, Wei and Dong, Suyu and Wang, Wenyi and others},
journal={arXiv preprint arXiv:2304.03708},
year={2023}
}
```

---
