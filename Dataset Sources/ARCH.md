### 🔬 ARCH

**Study**: Gamper, et al. (2021). Multiple Instance Captioning: Learning Definitions from Annotated Histopathology
Images. IEEE Access.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                           |
|-------------------------|---------------------------------------------------|
| **📛 Title**            | ARCH                                              |
| **🔗 Source**           | https://warwick.ac.uk/fac/cross_fac/tia/data/arch |
| **🧫 Target Organ**     | Cells                                             |
| **📅 Last Accessed**    | December 31, 2026                                 |
| **🎯 Supported Tasks**  | 📝 Image Captioning, 🏷️ Multiclass Classification |
| **📐 Image Size**       | ❓ Not specified in the source record             |
| **📁 Data Format**      | ❓ Not specified in the source record             |
| **👥 Demographics**     | ❓ Not specified in the source record             |
| **🔄 Train/Test Split** | ❓ Not specified in the source record             |

| Category                | Details                                                      |
|-------------------------|--------------------------------------------------------------|
| **👥 Total Records**    | Thousands of histology figures paired with textbook captions |
| **🏥 Imaging Modality** | ❓ Not specified in the source record                        |
| **🔐 License**          | ❓ Not specified in the source record                        |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of the recorded diagnostic classes.
- **Number of Classes**: Unspecified

#### 🏷️ Task Details

- **Task Type**: 📝 Image Captioning, 🏷️ Multiclass Classification

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2021.
- ✅ Pairs medical figures with expert-written captions for vision-language research.
- 🔐 License: ❓ Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect                  | Recommendation                                                                                                                                                                      |
|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Class Balance**       | The class frequencies are uneven; report per-class precision, recall, and F1 alongside the overall accuracy, and consider class weighting or resampling.                            |
| **External Validation** | A single-center or single-scanner collection transfers poorly; validate any trained model on an external cohort before drawing clinical conclusions.                                |
| **Caption Grounding**   | Figure captions describe the figure's context, not always its pixels; filter or align the text before training captioning or retrieval models.                                      |
| **Split Discipline**    | Follow the publisher's official train/validation/test split when one ships with the data; for challenge collections, keep the held-out set untouched for leaderboard comparability. |

#### 💡 Suggested Preprocessing Pipeline

1. **Parse the Records**: Load the distributed records with the publisher's schema and keep the question, answer, and
   image identifiers joined through their original keys.
2. **Preserve the Splits**: Keep the official train/validation/test partitions intact; question sets degrade quickly
   when answers leak across splits.
3. **Normalize the Images**: Apply the same normalization the underlying vision encoder expects when images are part of
   the record.
4. **Validate the Schema**: Reconcile answer types and image availability against the source record before training;
   missing files usually indicate a partially extracted archive.

#### 📚 Citation

```bibtex
@article{gamper2021multiple,
title={Multiple instance captioning: Learning definitions from annotated histopathology images},
author={Gamper, Jevgenij and Rajpoot, Nasir and Rajpoot, Kashif},
journal={IEEE Access},
volume={9},
pages={86607--86618},
year={2021}
}
```

---
