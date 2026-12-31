### 👁️ OphNet

**Study**: Hu, et al. (2024). OphNet: A Large-Scale Video Benchmark for Ophthalmic Surgical Workflow Understanding.
Medical Image Computing and Computer-Assisted Intervention (MICCAI).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                          |
|-------------------------|----------------------------------------------------------------------------------|
| **📛 Title**            | OphNet                                                                           |
| **🔗 Source**           | https://minghu0830.github.io/OphNet-benchmark/                                   |
| **👁️ Target Organ**     | Eye (Eye)                                                                        |
| **📅 Last Accessed**    | December 31, 2026                                                                |
| **🎯 Supported Tasks**  | 🎬 Surgical Phase Recognition, 🏷️ Multiclass Classification (Ophthalmic surgery) |
| **📐 Image Size**       | ❓ Not specified in the source record                                            |
| **📁 Data Format**      | Video files (MP4/MOV)                                                            |
| **👥 Demographics**     | ❓ Not specified in the source record                                            |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                            |

| Category                | Details                                     |
|-------------------------|---------------------------------------------|
| **🖼️ Total Images**     | 2,278                                       |
| **🏥 Imaging Modality** | Ophthalmic surgical video (microscopy view) |
| **🔐 License**          | ❓ Not specified in the source record       |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of eye.
- **Number of Classes**: Multiclass (66 surgery types and 125 phases)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2024.
- ✅ Carries diagnostic labels for eye classification.
- 🔐 License: ❓ Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect                  | Recommendation                                                                                                                                                                      |
|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Class Balance**       | The class frequencies are uneven; report per-class precision, recall, and F1 alongside the overall accuracy, and consider class weighting or resampling.                            |
| **External Validation** | A single-center or single-scanner collection transfers poorly; validate any trained model on an external cohort before drawing clinical conclusions.                                |
| **Split Discipline**    | Follow the publisher's official train/validation/test split when one ships with the data; for challenge collections, keep the held-out set untouched for leaderboard comparability. |

#### 💡 Suggested Preprocessing Pipeline

1. **Preserve the Metadata**: Load the images with the publisher's reference reader and keep the original acquisition
   parameters and label definitions.
2. **Normalize per Modality**: Apply the modality's standard intensity scheme (windowing for CT, per-volume z-scoring
   for MRI, stain normalization for histology).
3. **Standardize the Inputs**: Resize to the model's working resolution while preserving aspect ratio, and keep the
   originals for final metric computation.
4. **Validate the Splits**: Check the class distribution inside every split before training; unexpected skew usually
   indicates a shuffled or corrupted partition.

#### 📚 Citation

```bibtex
@article{hu2024ophnet,
title={OphNet: A Large-Scale Video Benchmark for Ophthalmic Surgical Workflow Understanding},
author={Hu, Ming and Xia, Peng and Wang, Lin and Yan, Siyuan and Tang, Feilong and Xu, Zhongxing and Luo, Yimin and Song, Kaimin and Leitner, Jurgen and Cheng, Xuelian and others},
journal={arXiv preprint arXiv:2406.07471},
year={2024}
}
```

---
