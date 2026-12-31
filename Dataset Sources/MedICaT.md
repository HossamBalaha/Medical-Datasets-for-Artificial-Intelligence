### 📄 MedICaT

**Study**: Subramanian, et al. (2020). MedICaT: A Dataset of Medical Images, Captions, and Textual References. Findings
of EMNLP.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                               |
|-------------------------|---------------------------------------|
| **📛 Title**            | MedICaT                               |
| **🔗 Source**           | https://github.com/allenai/medicat    |
| **📄 Target Organ**     | Clinical Documents                    |
| **📅 Last Accessed**    | December 31, 2026                     |
| **🎯 Supported Tasks**  | 📝 Image Captioning (Medical figures) |
| **📐 Image Size**       | ❓ Not specified in the source record |
| **📁 Data Format**      | PNG images and JSON records           |
| **👥 Demographics**     | ❓ Not specified in the source record |
| **🔄 Train/Test Split** | ❓ Not specified in the source record |

| Category                | Details                                         |
|-------------------------|-------------------------------------------------|
| **👥 Total Records**    | 217,060 figure-caption pairs                    |
| **🏥 Imaging Modality** | Biomedical figures with captions and references |
| **🔐 License**          | ❓ Not specified in the source record           |

#### 🏷️ Task Details

- **Task Type**: 📝 Image Captioning (Medical figures)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2020.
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
@article{subramanian2020medicat,
title={Medicat: A dataset of medical images, captions, and textual references},
author={Subramanian, Sanjay and Wang, Lucy Lu and Mehta, Sachin and Bogin, Ben and van Zuylen, Madeleine and Parasa, Sravanthi and Singh, Sameer and Gardner, Matt and Hajishirzi, Hannaneh},
journal={arXiv preprint arXiv:2010.06000},
year={2020}
}
```

---
