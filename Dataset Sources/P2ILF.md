### 🫀 P2ILF

**Study**: Ali, et al. (2025). An objective comparison of methods for augmented reality in laparoscopic liver resection
by preoperative-to-intraoperative image fusion from the MICCAI2022 challenge. Medical Image Analysis.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                               |
|-------------------------|---------------------------------------|
| **📛 Title**            | P2ILF                                 |
| **🔗 Source**           | https://p2ilf.grand-challenge.org/    |
| **🩺 Target Organ**     | Digestive System (Liver)              |
| **📅 Last Accessed**    | December 18, 2026                     |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Liver)               |
| **📐 Image Size**       | ❓ Not specified in the source record |
| **📁 Data Format**      | ❓ Not specified in the source record |
| **👥 Demographics**     | ❓ Not specified in the source record |
| **🔄 Train/Test Split** | ❓ Not specified in the source record |

#### 📊 Dataset Composition

| Category                | Details               |
|-------------------------|-----------------------|
| **🖼️ Total Images**     | 300                   |
| **🏥 Imaging Modality** | White-Light Endoscopy |
| **🔐 License**          | CC BY NC SA           |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of liver.
- **Target Structures**: 1 label(s) in the source record (Liver).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for liver, built for segmentation research.
- 📅 The source record dates the collection to 2022.
- 🔐 License: CC BY NC SA.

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
@article{ali2025objective,
title={An objective comparison of methods for augmented reality in laparoscopic liver resection by preoperative-to-intraoperative image fusion from the MICCAI2022 challenge},
author={Ali, Sharib and Espinel, Yamid and Jin, Yueming and Liu, Peng and G{\"u}ttner, Bianca and Zhang, Xukun and Zhang, Lihua and Dowrick, Tom and Clarkson, Matthew J and Xiao, Shiting and others},
journal={Medical Image Analysis},
volume={99},
pages={103371},
year={2025}
}
```

---
