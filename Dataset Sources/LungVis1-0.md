### 🫁 LungVis1.0

**Study**: Yang, et al. (2024). LungVis 1.0: an automatic AI-powered 3D imaging ecosystem unveils spatial profiling of
nanoparticle delivery and acinar migration of lung macrophages. Nature Communications.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                               |
|-------------------------|---------------------------------------|
| **📛 Title**            | LungVis1.0                            |
| **🔗 Source**           | https://zenodo.org/records/7413818    |
| **🫁 Target Organ**     | Respiratory System (Lungs / Chest)    |
| **📅 Last Accessed**    | December 18, 2026                     |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Airway)              |
| **📐 Image Size**       | ❓ Not specified in the source record |
| **📁 Data Format**      | ❓ Not specified in the source record |
| **👥 Demographics**     | ❓ Not specified in the source record |
| **🔄 Train/Test Split** | ❓ Not specified in the source record |

#### 📊 Dataset Composition

| Category                | Details                                 |
|-------------------------|-----------------------------------------|
| **🖼️ Total Images**     | 78                                      |
| **🏥 Imaging Modality** | Microscopy (Light-Sheet / Fluorescence) |
| **🔐 License**          | CC BY 4.0                               |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of airway.
- **Target Structures**: 1 label(s) in the source record (Airway).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for airway, built for segmentation research.
- 📅 The source record dates the collection to 2023.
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
@article{yang2024lungvis,
title={LungVis 1.0: an automatic AI-powered 3D imaging ecosystem unveils spatial profiling of nanoparticle delivery and acinar migration of lung macrophages},
author={Yang, Lin and Liu, Qiongliang and Kumar, Pramod and Sengupta, Arunima and Farnoud, Ali and Shen, Ruolin and Trofimova, Darya and Ziegler, Sebastian and Davoudi, Neda and Doryab, Ali and others},
journal={Nature Communications},
volume={15},
number={1},
pages={10138},
year={2024},
publisher={Nature Publishing Group UK London}
}
```

---
