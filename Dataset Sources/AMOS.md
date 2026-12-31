### 🩺 AMOS

**Study**: Ji, et al. (2022). AMOS: A Large-Scale Abdominal Multi-Organ Benchmark for Versatile Medical Image
Segmentation. Thirty-sixth Conference on Neural Information Processing Systems Datasets and Benchmarks Track.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                               |
|-------------------------|---------------------------------------|
| **📛 Title**            | AMOS                                  |
| **🔗 Source**           | https://amos22.grand-challenge.org/   |
| **🧬 Target Organ**     | Abdominal Region (Multi-organ)        |
| **📅 Last Accessed**    | December 18, 2026                     |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Abdominal organs)    |
| **📐 Image Size**       | ❓ Not specified in the source record |
| **📁 Data Format**      | ❓ Not specified in the source record |
| **👥 Demographics**     | ❓ Not specified in the source record |
| **🔄 Train/Test Split** | ❓ Not specified in the source record |

#### 📊 Dataset Composition

| Category                | Details                                                       |
|-------------------------|---------------------------------------------------------------|
| **🖼️ Total Images**     | 500 and 60 (the source list records these across its entries) |
| **🏥 Imaging Modality** | Computed Tomography (CT) and Magnetic Resonance Imaging (MRI) |
| **🔐 License**          | CC BY NC                                                      |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of abdominal organs.
- **Target Structures**: 15 label(s) in the source record (Abdominal organs).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for abdominal organs, built for segmentation research.
- 📅 The source record dates the collection to 2022.
- 🔐 License: CC BY NC.

#### ⚠️ Usage Considerations

| Aspect                | Recommendation                                                                                                                                                                      |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Structure Balance** | The target structures differ in size and prevalence; report per-structure Dice and surface distances, not only the case-level mean.                                                 |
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
@inproceedings{ji2022amos,
title={{AMOS}: A Large-Scale Abdominal Multi-Organ Benchmark for Versatile Medical Image Segmentation},
author={Yuanfeng Ji and Haotian Bai and Chongjian GE and Jie Yang and Ye Zhu and Ruimao Zhang and Zhen Li and Lingyan Zhanng and Wanling Ma and Xiang Wan and Ping Luo},
booktitle={Thirty-sixth Conference on Neural Information Processing Systems Datasets and Benchmarks Track},
year={2022}
}
```

---
