### 📄 SLAKE

**Study**: Liu, et al. (2021). SLAKE: A Semantically-Labeled Knowledge-Enhanced Dataset for Medical Visual Question
Answering. IEEE International Symposium on Biomedical Imaging (ISBI).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                 |
|-------------------------|---------------------------------------------------------|
| **📛 Title**            | SLAKE                                                   |
| **🔗 Source**           | https://www.med-vqa.com/slake/                          |
| **📄 Target Organ**     | Clinical Documents                                      |
| **📅 Last Accessed**    | December 31, 2026                                       |
| **🎯 Supported Tasks**  | 💬 Visual Question Answering                            |
| **📐 Image Size**       | ❓ Not specified in the source record                   |
| **📁 Data Format**      | Text records, JSON records, PNG images, and JPEG images |
| **👥 Demographics**     | ❓ Not specified in the source record                   |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                   |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **👥 Total Records**    | 14,028 question-answer pairs          |
| **🏥 Imaging Modality** | Radiology images with clinical text   |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Task Details

- **Task Type**: 💬 Visual Question Answering

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2021.
- ✅ Pairs clinical records with expert-written questions and answers for language-model research.
- 🔐 License: ❓ Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect                | Recommendation                                                                                                                                                                      |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Benchmark Hygiene** | Question datasets leak easily through paraphrased training data; evaluate on the publisher's held-out split and report zero-shot settings separately from fine-tuned ones.          |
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
@inproceedings{liu2021slake,
title={Slake: A semantically-labeled knowledge-enhanced dataset for medical visual question answering},
author={Liu, Bo and Zhan, Li-Ming and Xu, Li and Ma, Lin and Yang, Yan and Wu, Xiao-Ming},
booktitle={2021 IEEE 18th International Symposium on Biomedical Imaging (ISBI)},
pages={1650--1654},
year={2021},
organization={IEEE}
}
```

---
