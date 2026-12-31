### 📄 PMC-Inline

**Study**: Wu, et al. (2023). Towards Generalist Foundation Model for Medical Imaging by Leveraging Web-scale 2D and 3D
Medical Image-Text Corpora. arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                              |
|-------------------------|------------------------------------------------------|
| **📛 Title**            | PMC-Inline                                           |
| **🔗 Source**           | https://huggingface.co/datasets/chaoyi-wu/PMC-Inline |
| **📄 Target Organ**     | Clinical Documents                                   |
| **📅 Last Accessed**    | December 31, 2026                                    |
| **🎯 Supported Tasks**  | 📝 Image Captioning (Biomedical literature)          |
| **📐 Image Size**       | ❓ Not specified in the source record                |
| **📁 Data Format**      | JPEG images and JSON records                         |
| **👥 Demographics**     | ❓ Not specified in the source record                |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **👥 Total Records**    | 11,000,000 images with inline text    |
| **🏥 Imaging Modality** | Biomedical figures with inline text   |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Task Details

- **Task Type**: 📝 Image Captioning (Biomedical literature)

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
@article{wu2023towards,
title={Towards generalist foundation model for radiology},
author={Wu, Chaoyi and Zhang, Xiaoman and Zhang, Ya and Wang, Yanfeng and Xie, Weidi},
journal={arXiv preprint arXiv:2308.02463},
year={2023}
}
```

---
