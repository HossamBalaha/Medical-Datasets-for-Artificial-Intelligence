### 🩹 Derm7pt

**Study**: Kawahara, et al. (2018). Seven-Point Checklist and Skin Lesion Classification Using Multitask Multimodal
Neural Nets. IEEE Journal of Biomedical and Health Informatics.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                              |
|-------------------------|------------------------------------------------------|
| **📛 Title**            | Derm7pt                                              |
| **🔗 Source**           | https://derm.cs.sfu.ca/Welcome.html                  |
| **🩹 Target Organ**     | Skin (Skin)                                          |
| **📅 Last Accessed**    | December 31, 2026                                    |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification (Seven-point checklist) |
| **📐 Image Size**       | Variable (min 511 × 767 to max 474 × 626 pixels)     |
| **📁 Data Format**      | JPEG images                                          |
| **👥 Demographics**     | ❓ Not specified in the source record                |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 2,000                                 |
| **🏥 Imaging Modality** | Dermoscopy                            |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of skin.
- **Number of Classes**: Multiclass (19 diagnosis categories)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2019.
- ✅ Carries diagnostic labels for skin classification.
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
@article{2018Seven,
title={Seven-Point Checklist and Skin Lesion Classification Using Multitask Multimodal Neural Nets},
author={ Kawahara, Jeremy  and  Daneshvar, Sara  and  Argenziano, Giuseppe  and  Hamarneh, Ghassan },
journal={IEEE Journal of Biomedical and Health Informatics},
pages={538-546},
year={2018},
}
```

---
