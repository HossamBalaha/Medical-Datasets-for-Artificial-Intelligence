### 🔬 PathText

**Study**: Chen, et al. (2023). MI-Gen: Multiple Instance Generation for Whole Slide Image Captioning. arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                |
|-------------------------|----------------------------------------|
| **📛 Title**            | PathText                               |
| **🔗 Source**           | https://github.com/cpystan/Wsi-Caption |
| **🧫 Target Organ**     | Cells                                  |
| **📅 Last Accessed**    | December 31, 2026                      |
| **🎯 Supported Tasks**  | 📝 Report Generation (WSI captions)    |
| **📐 Image Size**       | ❓ Not specified in the source record  |
| **📁 Data Format**      | ❓ Not specified in the source record  |
| **👥 Demographics**     | ❓ Not specified in the source record  |
| **🔄 Train/Test Split** | ❓ Not specified in the source record  |

| Category                | Details                                        |
|-------------------------|------------------------------------------------|
| **👥 Total Records**    | 9,009 whole-slide-text pairs                   |
| **🏥 Imaging Modality** | Histopathology whole-slide images with reports |
| **🔐 License**          | ❓ Not specified in the source record          |

#### 🏷️ Task Details

- **Task Type**: 📝 Report Generation (WSI captions)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2023.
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
@article{chen2023mi,
title={MI-Gen: Multiple Instance Generation of Pathology Reports for Gigapixel Whole-Slide Images},
author={Chen, Pingyi and Li, Honglin and Zhu, Chenglu and Zheng, Sunyi and Yang, Lin},
journal={arXiv preprint arXiv:2311.16480},
year={2023}
}
```

---
