### 🧫 Cervix93

**Study**: Phoulady, et al. (2018). A new cervical cytology dataset for nucleus detection and image classification
(Cervix93) and methods for cervical nucleus detection. arXiv preprint arXiv:1811.09651.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                          |
|-------------------------|--------------------------------------------------|
| **📛 Title**            | Cervix93                                         |
| **🔗 Source**           | https://github.com/parham-ap/cytology_dataset    |
| **🧫 Target Organ**     | Cells (Cervical cancer)                          |
| **📅 Last Accessed**    | December 31, 2026                                |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification (Cervical cytology) |
| **📐 Image Size**       | 960 × 1280 pixels                                |
| **📁 Data Format**      | ❓ Not specified in the source record            |
| **👥 Demographics**     | ❓ Not specified in the source record            |
| **🔄 Train/Test Split** | ❓ Not specified in the source record            |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 331 cervical cytology images          |
| **🏥 Imaging Modality** | Histopathology                        |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of cervical cancer.
- **Number of Classes**: Multiclass (3 cervical cell classes)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2018.
- ✅ Carries diagnostic labels for cervical cancer classification.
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
@article{phoulady2018new,
title={A new cervical cytology dataset for nucleus detection and image classification (Cervix93) and methods for cervical nucleus detection},
author={Phoulady, Hady Ahmady and Mouton, Peter R},
journal={arXiv preprint arXiv:1811.09651},
year={2018}
}
```

---
