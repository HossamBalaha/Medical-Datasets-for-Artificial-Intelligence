### 🫁 AeroPath

**Study**: St\overud, et al. (2023). AeroPath: An airway segmentation benchmark dataset with challenging pathology.
arXiv preprint arXiv:2311.01138.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                   |
|-------------------------|-----------------------------------------------------------|
| **📛 Title**            | AeroPath                                                  |
| **🔗 Source**           | https://github.com/raidionics/AeroPath?tab=readme-ov-file |
| **🫁 Target Organ**     | Respiratory System (Lungs / Chest)                        |
| **📅 Last Accessed**    | December 18, 2026                                         |
| **🎯 Supported Tasks**  | ✂️ Segmentation (airways)                                 |
| **📐 Image Size**       | ❓ Not specified in the source record                     |
| **📁 Data Format**      | ❓ Not specified in the source record                     |
| **👥 Demographics**     | ❓ Not specified in the source record                     |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                     |

#### 📊 Dataset Composition

| Category                | Details                  |
|-------------------------|--------------------------|
| **🖼️ Total Images**     | 27                       |
| **🏥 Imaging Modality** | Computed Tomography (CT) |
| **🔐 License**          | CC BY 4.0                |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of airways.
- **Target Structures**: 1 label(s) in the source record (airways).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for airways, built for segmentation research.
- 📅 The source record dates the collection to 2024.
- 🔐 License: CC BY 4.0.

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
@article{stoverud2023aeropath,
title={AeroPath: An airway segmentation benchmark dataset with challenging pathology},
author={St{\o}verud, Karen-Helene and Bouget, David and Pedersen, Andre and Leira, H{\aa}kon Olav and Lang{\o}, Thomas and Hofstad, Erlend Fagertun},
journal={arXiv preprint arXiv:2311.01138},
year={2023}
}
```

---
