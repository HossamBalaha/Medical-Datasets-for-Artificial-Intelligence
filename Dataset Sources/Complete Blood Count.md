### 🧫 Complete Blood Count

**Study**: Alam, et al. (2019). Machine learning approach of automatic identification and counting of blood cells.
Healthcare Technology Letters.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                           |
|-------------------------|-------------------------------------------------------------------|
| **📛 Title**            | Complete Blood Count                                              |
| **🔗 Source**           | https://github.com/MahmudulAlam/Complete-Blood-Cell-Count-Dataset |
| **🧫 Target Organ**     | Cells (Cell)                                                      |
| **📅 Last Accessed**    | December 31, 2026                                                 |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification (Blood cell types)                   |
| **📐 Image Size**       | ❓ Not specified in the source record                             |
| **📁 Data Format**      | JPEG images                                                       |
| **👥 Demographics**     | ❓ Not specified in the source record                             |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                             |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 360                                   |
| **🏥 Imaging Modality** | Microscopy                            |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of cell.
- **Number of Classes**: Multiclass (3 blood cell types)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2019.
- ✅ Carries diagnostic labels for cell classification.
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
@article{alam2019machine,
title={Machine learning approach of automatic identification and counting of blood cells},
author={Alam, Mohammad Mahmudul and Islam, Mohammad Tariqul},
journal={Healthcare Technology Letters},
volume={6},
number={4},
pages={103--108},
year={2019},
publisher={IET}
}
```

---
