### 🫁 CT Lymph Nodes

**Study**: Roth, et al. (2014). A new 2.5 D representation for lymph node detection using random sets of deep
convolutional neural network observations. Medical Image Computing and Computer-Assisted Intervention--MICCAI 2014: 17th
International Conference, Boston, MA, USA, September 14-18, 2014, Proceedings, Part I 17.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                       |
|-------------------------|-----------------------------------------------|
| **📛 Title**            | CT Lymph Nodes                                |
| **🔗 Source**           | https://doi.org/10.7937/K9/TCIA.2015.AQIIDCNM |
| **🫁 Target Organ**     | Respiratory System (Lungs / Chest)            |
| **📅 Last Accessed**    | December 18, 2026                             |
| **🎯 Supported Tasks**  | ✂️ Segmentation (lymph nodes)                 |
| **📐 Image Size**       | ❓ Not specified in the source record         |
| **📁 Data Format**      | ❓ Not specified in the source record         |
| **👥 Demographics**     | ❓ Not specified in the source record         |
| **🔄 Train/Test Split** | ❓ Not specified in the source record         |

#### 📊 Dataset Composition

| Category                | Details                  |
|-------------------------|--------------------------|
| **🖼️ Total Images**     | 176                      |
| **🏥 Imaging Modality** | Computed Tomography (CT) |
| **🔐 License**          | CC BY 3.0                |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of lymph nodes.
- **Target Structures**: 1 label(s) in the source record (lymph nodes).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for lymph nodes, built for segmentation research.
- 📅 The source record dates the collection to 2014.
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
@inproceedings{CT LymphNodes,
title={A new 2.5 D representation for lymph node detection using random sets of deep convolutional neural network observations},
author={Roth, Holger R and Lu, Le and Seff, Ari and Cherry, Kevin M and Hoffman, Joanne and Wang, Shijun and Liu, Jiamin and Turkbey, Evrim and Summers, Ronald M},
booktitle={Medical Image Computing and Computer-Assisted Intervention--MICCAI 2014: 17th International Conference, Boston, MA, USA, September 14-18, 2014, Proceedings, Part I 17},
pages={520--527},
year={2014}
}
```

---
