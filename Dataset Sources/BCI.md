### 🎀 BCI

**Study**: Liu, et al. (2022). Bci: Breast cancer immunohistochemical image generation through pyramid pix2pix.
Proceedings of the IEEE/CVF conference on computer vision and pattern recognition.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                  |
|-------------------------|--------------------------------------------------------------------------|
| **📛 Title**            | BCI                                                                      |
| **🔗 Source**           | https://bupt-ai-cz.github.io/BCI/                                        |
| **🎀 Target Organ**     | Breast (Breast)                                                          |
| **📅 Last Accessed**    | December 31, 2026                                                        |
| **🎯 Supported Tasks**  | 🔄 Image-to-Image Translation (H&E to IHC), 🏷️ Multiclass Classification |
| **📐 Image Size**       | 1024 × 1024 pixels                                                       |
| **📁 Data Format**      | ❓ Not specified in the source record                                    |
| **👥 Demographics**     | ❓ Not specified in the source record                                    |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                    |

| Category                | Details                                  |
|-------------------------|------------------------------------------|
| **🖼️ Total Images**     | 4,870 registered H&E and IHC patch pairs |
| **🏥 Imaging Modality** | Histopathology                           |
| **🔐 License**          | ❓ Not specified in the source record    |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of breast.
- **Number of Classes**: Multiclass (4 HER2 staining levels)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2023.
- ✅ Carries diagnostic labels for breast classification.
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
@inproceedings{liu2022bci,
title={Bci: Breast cancer immunohistochemical image generation through pyramid pix2pix},
author={Liu, Shengjie and Zhu, Chuang and Xu, Feng and Jia, Xinyu and Shi, Zhongyue and Jin, Mulan},
booktitle={Proceedings of the IEEE/CVF conference on computer vision and pattern recognition},
pages={1815--1824},
year={2022}
}
```

---
