### 🧠 Meningioma-SEG-CLASS

**Study**: Vassantachart, et al. (2022). Automatic differentiation of Grade I and II meningiomas on magnetic resonance
image using an asymmetric convolutional neural network. Scientific Reports.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                               |
|-------------------------|---------------------------------------|
| **📛 Title**            | Meningioma-SEG-CLASS                  |
| **🔗 Source**           | https://doi.org/10.7937/0TKV-1A36     |
| **🧠 Target Organ**     | Central Nervous System (Brain)        |
| **📅 Last Accessed**    | December 18, 2026                     |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Tumor (Meningioma))  |
| **📐 Image Size**       | ❓ Not specified in the source record |
| **📁 Data Format**      | ❓ Not specified in the source record |
| **👥 Demographics**     | ❓ Not specified in the source record |
| **🔄 Train/Test Split** | ❓ Not specified in the source record |

#### 📊 Dataset Composition

| Category                | Details                          |
|-------------------------|----------------------------------|
| **🖼️ Total Images**     | 191                              |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI) |
| **🔐 License**          | TCIA Restricted                  |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of tumor (meningioma).
- **Target Structures**: 1 label(s) in the source record (Tumor (Meningioma)).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for tumor (meningioma), built for segmentation research.
- 📅 The source record dates the collection to 2022.
- 🔐 License: TCIA Restricted.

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
@article{vassantachart2022automatic,
title={Automatic differentiation of Grade I and II meningiomas on magnetic resonance image using an asymmetric convolutional neural network},
author={Vassantachart, April and Cao, Yufeng and Gribble, Michael and Guzman, Samuel and Ye, Jason C and Hurth, Kyle and Mathew, Anna and Zada, Gabriel and Fan, Zhaoyang and Chang, Eric L and others},
journal={Scientific Reports},
volume={12},
number={1},
pages={3806},
year={2022}
}
```

---
