### 🩸 SEG.A. 2023: Aortic Segmentation Challenge

**Study**: Myronenko, et al. (2023). Aorta segmentation from 3D CT in MICCAI SEG. A. 2023 challenge. MICCAI Challenge on
Segmentation of the Aorta.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                                              |
|-------------------------|------------------------------------------------------------------------------------------------------|
| **📛 Title**            | SEG.A. 2023: Aortic Segmentation Challenge                                                           |
| **🔗 Source**           | https://figshare.com/articles/dataset/Aortic_Vessel_Tree_AVT_CTA_Datasets_and_Segmentations/14806362 |
| **🩸 Target Organ**     | Vascular System (Arteries and Veins)                                                                 |
| **📅 Last Accessed**    | December 18, 2026                                                                                    |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Aorta)                                                                              |
| **📐 Image Size**       | ❓ Not specified in the source record                                                                |
| **📁 Data Format**      | ❓ Not specified in the source record                                                                |
| **👥 Demographics**     | ❓ Not specified in the source record                                                                |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                                                |

#### 📊 Dataset Composition

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 56                                    |
| **🏥 Imaging Modality** | Computed Tomography Angiography (CTA) |
| **🔐 License**          | CC BY 4.0                             |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of aorta.
- **Target Structures**: 1 label(s) in the source record (Aorta).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for aorta, built for segmentation research.
- 📅 The source record dates the collection to 2022.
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
@incollection{myronenko2023aorta,
title={Aorta segmentation from 3D CT in MICCAI SEG. A. 2023 challenge},
author={Myronenko, Andriy and Yang, Dong and He, Yufan and Xu, Daguang},
booktitle={MICCAI Challenge on Segmentation of the Aorta},
pages={13--18},
year={2023}
}
```

---
