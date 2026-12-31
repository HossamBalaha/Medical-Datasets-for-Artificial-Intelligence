### 🩺 AbdomenAtlas

**Study**: Li, et al. (2024). AbdomenAtlas: A large-scale, detailed-annotated, \& multi-center dataset for efficient
transfer learning and open algorithmic benchmarking. Medical Image Analysis.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                          |
|-------------------------|------------------------------------------------------------------|
| **📛 Title**            | AbdomenAtlas                                                     |
| **🔗 Source**           | https://huggingface.co/datasets/BodyMaps/AbdomenAtlas1.1MiniMask |
| **🧬 Target Organ**     | Abdominal Region (Multi-organ)                                   |
| **📅 Last Accessed**    | December 18, 2026                                                |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Abdominal organs)                               |
| **📐 Image Size**       | ❓ Not specified in the source record                            |
| **📁 Data Format**      | ❓ Not specified in the source record                            |
| **👥 Demographics**     | ❓ Not specified in the source record                            |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                            |

#### 📊 Dataset Composition

| Category                | Details                  |
|-------------------------|--------------------------|
| **🖼️ Total Images**     | 9262                     |
| **🏥 Imaging Modality** | Computed Tomography (CT) |
| **🔐 License**          | CC BY-SA-NC              |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of abdominal organs.
- **Target Structures**: 25 label(s) in the source record (Abdominal organs).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for abdominal organs, built for segmentation research.
- 📅 The source record dates the collection to 2024.
- 🔐 License: CC BY-SA-NC.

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
@article{li2024abdomenatlas,
title={AbdomenAtlas: A large-scale, detailed-annotated, \& multi-center dataset for efficient transfer learning and open algorithmic benchmarking},
author={Li, Wenxuan and Qu, Chongyu and Chen, Xiaoxi and Bassi, Pedro RAS and Shi, Yijia and Lai, Yuxiang and Yu, Qian and Xue, Huimin and Chen, Yixiong and Lin, Xiaorui and others},
journal={Medical Image Analysis},
pages={103285},
year={2024}
}
```

---
