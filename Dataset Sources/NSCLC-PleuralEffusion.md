### 🫁 NSCLC-PleuralEffusion

**Study**: Kiser, et al. (2020). PleThora: Pleural effusion and thoracic cavity segmentations in diseased lungs for
benchmarking chest CT processing pipelines. Medical Physics.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                     |
|-------------------------|---------------------------------------------|
| **📛 Title**            | NSCLC-PleuralEffusion                       |
| **🔗 Source**           | https://doi.org/10.7937/tcia.2020.6c7y-gq39 |
| **🫁 Target Organ**     | Respiratory System (Lungs / Chest)          |
| **📅 Last Accessed**    | December 18, 2026                           |
| **🎯 Supported Tasks**  | ✂️ Segmentation (PleuralEffusion)           |
| **📐 Image Size**       | ❓ Not specified in the source record       |
| **📁 Data Format**      | ❓ Not specified in the source record       |
| **👥 Demographics**     | ❓ Not specified in the source record       |
| **🔄 Train/Test Split** | ❓ Not specified in the source record       |

#### 📊 Dataset Composition

| Category                | Details                  |
|-------------------------|--------------------------|
| **🖼️ Total Images**     | 78                       |
| **🏥 Imaging Modality** | Computed Tomography (CT) |
| **🔐 License**          | CC BY 3.0                |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of pleuraleffusion.
- **Target Structures**: 1 label(s) in the source record (PleuralEffusion).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for pleuraleffusion, built for segmentation research.
- 📅 The source record dates the collection to 2021.
- 🔐 License: CC BY 3.0.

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
@article{kiser2020MP,
title={PleThora: Pleural effusion and thoracic cavity segmentations in diseased lungs for benchmarking chest CT processing pipelines},
author={Kiser, Kendall J and Ahmed, Sara and Stieb, Sonja and Mohamed, Abdallah SR and Elhalawani, Hesham and Park, Peter YS and Doyle, Nathan S and Wang, Brandon J and Barman, Arko and Li, Zhao and others},
journal={Medical Physics},
volume={47},
number={11},
pages={5941--5952},
year={2020}
}
```

---
