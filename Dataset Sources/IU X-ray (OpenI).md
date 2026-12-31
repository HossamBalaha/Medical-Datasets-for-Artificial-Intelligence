### 🫁 IU X-ray (OpenI)

**Study**: Demner-Fushman, et al. (2016). Preparing a Collection of Radiology Examinations for Distribution and
Retrieval. Journal of the American Medical Informatics Association.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                               |
|-------------------------|-----------------------------------------------------------------------|
| **📛 Title**            | IU X-ray (OpenI)                                                      |
| **🔗 Source**           | https://www.kaggle.com/datasets/raddar/chest-xrays-indiana-university |
| **🫁 Target Organ**     | Lungs                                                                 |
| **📅 Last Accessed**    | December 31, 2026                                                     |
| **🎯 Supported Tasks**  | 📝 Report Generation                                                  |
| **📐 Image Size**       | ❓ Not specified in the source record                                 |
| **📁 Data Format**      | ❓ Not specified in the source record                                 |
| **👥 Demographics**     | ❓ Not specified in the source record                                 |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                 |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **👥 Total Records**    | ❓ Not specified in the source record |
| **🏥 Imaging Modality** | Chest X-rays with radiology reports   |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Task Details

- **Task Type**: 📝 Report Generation

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2016.
- ✅ Pairs medical figures with expert-written captions for vision-language research.
- 🔐 License: ❓ Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect                | Recommendation                                                                                                                                                                      |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Caption Grounding** | Figure captions describe the figure's context, not always its pixels; filter or align the text before training captioning or retrieval models.                                      |
| **Split Discipline**  | Follow the publisher's official train/validation/test split when one ships with the data; for challenge collections, keep the held-out set untouched for leaderboard comparability. |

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
@article{demner2016preparing,
title={Preparing a collection of radiology examinations for distribution and retrieval},
author={Demner-Fushman, Dina and Kohli, Marc D and Rosenman, Marc B and Shooshan, Sonya E and Rodriguez, Laritza and Antani, Sameer and Thoma, George R and McDonald, Clement J},
journal={Journal of the American Medical Informatics Association},
volume={23},
number={2},
pages={304--310},
year={2016},
publisher={Oxford University Press}
}
```

---
