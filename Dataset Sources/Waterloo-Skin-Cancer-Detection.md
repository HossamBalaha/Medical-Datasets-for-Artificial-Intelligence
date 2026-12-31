### 🖼️ University of Waterloo Skin Cancer Detection Dataset

**Study**: Amelard, et al. (2015). High-Level Intuitive Features (HLIFs) for Intuitive Skin Lesion Description. IEEE
Transactions on Biomedical Engineering.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                              |
|-------------------------|------------------------------------------------------|
| **📛 Title**            | University of Waterloo Skin Cancer Detection Dataset |
| **🔗 Source**           | https://vip.uwaterloo.ca/skin-cancer-detection/      |
| **🩹 Target Organ**     | Integumentary System (Skin)                          |
| **📅 Last Accessed**    | December 18, 2026                                    |
| **🎯 Supported Tasks**  | ✂️ Segmentation (skin lesion (melanoma))             |
| **📐 Image Size**       | ❓ Not specified in the source record                |
| **📁 Data Format**      | ❓ Not specified in the source record                |
| **👥 Demographics**     | ❓ Not specified in the source record                |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                |

#### 📊 Dataset Composition

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 206                                   |
| **🏥 Imaging Modality** | Dermoscopic and Clinical Imaging      |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of skin lesion (melanoma).
- **Target Structures**: 1 label(s) in the source record (skin lesion (melanoma)).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for skin lesion (melanoma), built for segmentation research.
- 📅 The source record dates the collection to 2013.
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
@ARTICLE{uwaterloo_skin_cancer1,
author={Amelard, Robert and Glaister, Jeffrey and Wong, Alexander and Clausi, David A.},
journal={IEEE Transactions on Biomedical Engineering},
title={High-Level Intuitive Features (HLIFs) for Intuitive Skin Lesion Description},
year={2015},
volume={62},
number={3},
pages={820-831}
}
```

---
