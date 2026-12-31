### 🩺 SUN-SEG

**Study**: Ji, et al. (2022). Video Polyp Segmentation: A Deep Learning Perspective. Machine Intelligence Research.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                               |
|-------------------------|---------------------------------------|
| **📛 Title**            | SUN-SEG                               |
| **🔗 Source**           | https://github.com/gewelsji/vps       |
| **🩺 Target Organ**     | Gastrointestinal Tract (Colon)        |
| **📅 Last Accessed**    | December 18, 2026                     |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Polyp)               |
| **📐 Image Size**       | ❓ Not specified in the source record |
| **📁 Data Format**      | ❓ Not specified in the source record |
| **👥 Demographics**     | ❓ Not specified in the source record |
| **🔄 Train/Test Split** | ❓ Not specified in the source record |

#### 📊 Dataset Composition

| Category                | Details                                                                                                                                                    |
|-------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **🖼️ Total Images**     | 113                                                                                                                                                        |
| **🏥 Imaging Modality** | White-Light Endoscopy                                                                                                                                      |
| **🏥 Source**           | The SUN database portal (amed8k.sundatabase.org) serves its content over plain http only; the dataset ships through the official VPS repository on GitHub. |
| **🔐 License**          | non-commercial use                                                                                                                                         |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of polyp.
- **Target Structures**: 1 label(s) in the source record (Polyp).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for polyp, built for segmentation research.
- 📅 The source record dates the collection to 2022.
- 🔐 License: non-commercial use.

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
@article{ji2022vps,
title={Video Polyp Segmentation: A Deep Learning Perspective},
author={Ji, Ge-Peng and Xiao, Guobao and Chou, Yu-Cheng and Fan, Deng-Ping and Zhao, Kai and Chen, Geng and Fu, Huazhu and Van Gool, Luc},
journal={Machine Intelligence Research},
year={2022}
}
```

---
