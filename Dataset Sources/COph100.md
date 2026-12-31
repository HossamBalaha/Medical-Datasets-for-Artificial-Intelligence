### 👁️ COph100

**Study**: Hu, et al. (2025). COph100: A comprehensive fundus image registration dataset from infants constituting the
“RIDIRP” database. Scientific data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                                                                                                                             |
|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **📛 Title**            | COph100                                                                                                                                                                             |
| **🔗 Source**           | https://springernature.figshare.com/articles/dataset/COph100_A_Comprehensive_Fundus_Image_Registration_Dataset_from_Infants_constituting_the_RIDIRP_database/27061084?file=51235925 |
| **👁️ Target Organ**     | Eye (Retina / Fundus)                                                                                                                                                               |
| **📅 Last Accessed**    | December 18, 2026                                                                                                                                                                   |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Retinal vessel)                                                                                                                                                    |
| **📐 Image Size**       | ❓ Not specified in the source record                                                                                                                                               |
| **📁 Data Format**      | ❓ Not specified in the source record                                                                                                                                               |
| **👥 Demographics**     | ❓ Not specified in the source record                                                                                                                                               |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                                                                                                                               |

#### 📊 Dataset Composition

| Category                | Details                  |
|-------------------------|--------------------------|
| **🖼️ Total Images**     | 491                      |
| **🏥 Imaging Modality** | Color Fundus Photography |
| **🔐 License**          | CC BY 4.0                |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of retinal vessel.
- **Target Structures**: 1 label(s) in the source record (Retinal vessel).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for retinal vessel, built for segmentation research.
- 📅 The source record dates the collection to 2025.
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
@article{hu2025coph100,
title={COph100: A comprehensive fundus image registration dataset from infants constituting the “RIDIRP” database},
author={Hu, Yan and Gong, Mingdao and Qiu, Zhongxi and Liu, Jiabao and Shen, Hongli and Yuan, Mingzhen and Zhang, Xiaoqing and Li, Heng and Lu, Hai and Liu, Jiang},
journal={Scientific data},
volume={12},
number={1},
pages={99},
year={2025},
publisher={Nature Publishing Group UK London}
}
```

---
