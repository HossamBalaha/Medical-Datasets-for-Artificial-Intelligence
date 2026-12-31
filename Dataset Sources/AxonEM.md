### 🧫 AxonEM

**Study**: Wei, et al. (2021). Axonem dataset: 3d axon instance segmentation of brain cortical regions. Medical Image
Computing and Computer Assisted Intervention--MICCAI 2021: 24th International Conference, Strasbourg, France, September
27--October 1, 2021, Proceedings, Part I 24.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                               |
|-------------------------|---------------------------------------|
| **📛 Title**            | AxonEM                                |
| **🔗 Source**           | https://axonem.grand-challenge.org/   |
| **🧫 Target Organ**     | Cells and Subcellular Structures      |
| **📅 Last Accessed**    | December 18, 2026                     |
| **🎯 Supported Tasks**  | ✂️ Instance Segmentation (Axon)       |
| **📐 Image Size**       | ❓ Not specified in the source record |
| **📁 Data Format**      | ❓ Not specified in the source record |
| **👥 Demographics**     | ❓ Not specified in the source record |
| **🔄 Train/Test Split** | ❓ Not specified in the source record |

#### 📊 Dataset Composition

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 1750                                  |
| **🏥 Imaging Modality** | Electron Microscopy (Volumetric EM)   |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: instance segmentation of axon.
- **Target Structures**: 1 label(s) in the source record (Axon).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for axon, built for instance segmentation research.
- 📅 The source record dates the collection to 2021.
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
@inproceedings{wei2021axonem,
title={Axonem dataset: 3d axon instance segmentation of brain cortical regions},
author={Wei, Donglai and Lee, Kisuk and Li, Hanyu and Lu, Ran and Bae, J Alexander and Liu, Zequan and Zhang, Lifu and dos Santos, M{\'a}rcia and Lin, Zudi and Uram, Thomas and others},
booktitle={Medical Image Computing and Computer Assisted Intervention--MICCAI 2021: 24th International Conference, Strasbourg, France, September 27--October 1, 2021, Proceedings, Part I 24},
pages={175--185},
year={2021},
organization={Springer}
}
```

---
