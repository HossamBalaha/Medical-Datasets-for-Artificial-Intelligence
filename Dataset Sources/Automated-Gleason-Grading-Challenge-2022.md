### 🩺 Automated Gleason Grading Challenge 2022 (AGGC22)

**Study**: Huo, et al. (2024). A comprehensive AI model development framework for consistent Gleason grading.
Communications Medicine.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                           |
|-------------------------|---------------------------------------------------|
| **📛 Title**            | Automated Gleason Grading Challenge 2022 (AGGC22) |
| **🔗 Source**           | https://aggc22.grand-challenge.org/AGGC22/        |
| **🩺 Target Organ**     | Pelvic Region (Prostate, Bladder, Rectum)         |
| **📅 Last Accessed**    | December 18, 2026                                 |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Prostate cancer)                 |
| **📐 Image Size**       | ❓ Not specified in the source record             |
| **📁 Data Format**      | ❓ Not specified in the source record             |
| **👥 Demographics**     | ❓ Not specified in the source record             |
| **🔄 Train/Test Split** | ❓ Not specified in the source record             |

#### 📊 Dataset Composition

| Category                | Details                             |
|-------------------------|-------------------------------------|
| **🖼️ Total Images**     | Unknown                             |
| **🏥 Imaging Modality** | Histopathology (H&E Stained Slides) |
| **🔐 License**          | CC BY-SA 4.0                        |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of prostate cancer.
- **Target Structures**: 1 label(s) in the source record (Prostate cancer).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for prostate cancer, built for segmentation research.
- 📅 The source record dates the collection to 2022.
- 🔐 License: CC BY-SA 4.0.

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
@article{huo2024comprehensive,
title={A comprehensive AI model development framework for consistent Gleason grading},
author={Huo, Xinmi and Ong, Kok Haur and Lau, Kah Weng and Gole, Laurent and Young, David M and Tan, Char Loo and Zhu, Xiaohui and Zhang, Chongchong and Zhang, Yonghui and Li, Longjie and others},
journal={Communications Medicine},
volume={4},
number={1},
pages={84},
year={2024}
}
```

---
