### 🗣️ SegRap

**Study**: Luo, et al. (2025). SegRap2023: A benchmark of organs-at-risk and gross tumor volume Segmentation for
Radiotherapy Planning of Nasopharyngeal Carcinoma. Medical Image Analysis.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                 |
|-------------------------|-----------------------------------------|
| **📛 Title**            | SegRap                                  |
| **🔗 Source**           | https://segrap2023.grand-challenge.org/ |
| **🗣️ Target Organ**     | Head and Neck Region                    |
| **📅 Last Accessed**    | December 18, 2026                       |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Head-neck cancer)      |
| **📐 Image Size**       | ❓ Not specified in the source record   |
| **📁 Data Format**      | ❓ Not specified in the source record   |
| **👥 Demographics**     | ❓ Not specified in the source record   |
| **🔄 Train/Test Split** | ❓ Not specified in the source record   |

#### 📊 Dataset Composition

| Category                | Details                  |
|-------------------------|--------------------------|
| **🖼️ Total Images**     | 400                      |
| **🏥 Imaging Modality** | Computed Tomography (CT) |
| **🔐 License**          | CC-BY-NC 4.0             |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of head-neck cancer.
- **Target Structures**: 1 label(s) in the source record (Head-neck cancer).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for head-neck cancer, built for segmentation research.
- 📅 The source record dates the collection to 2023.
- 🔐 License: CC-BY-NC 4.0.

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
@article{SegRap2023,
title = {SegRap2023: A benchmark of organs-at-risk and gross tumor volume Segmentation for Radiotherapy Planning of Nasopharyngeal Carcinoma},
journal = {Medical Image Analysis},
volume = {101},
pages = {103447},
year = {2025},
author = {Xiangde Luo and Jia Fu and Yunxin Zhong and Shuolin Liu and Bing Han and Mehdi Astaraki and Simone Bendazzoli and Iuliana Toma-Dasu and Yiwen Ye and Ziyang Chen and Yong Xia and Yanzhou Su and Jin Ye and Junjun He and Zhaohu Xing and Hongqiu Wang and Lei Zhu and Kaixiang Yang and Xin Fang and Zhiwei Wang and Chan Woong Lee and Sang Joon Park and Jaehee Chun and Constantin Ulrich and Klaus H. Maier-Hein and Nchongmaje Ndipenoch and Alina Miron and Yongmin Li and Yimeng Zhang and Yu Chen and Lu Bai and Jinlong Huang and Chengyang An and Lisheng Wang and Kaiwen Huang and Yunqi Gu and Tao Zhou and Mu Zhou and Shichuan Zhang and Wenjun Liao and Guotai Wang and Shaoting Zhang}
}
```

---
