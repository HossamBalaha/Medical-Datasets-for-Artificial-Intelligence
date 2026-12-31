### 📄 ShenNong-TCM (TCMEB)

**Study**: Yue, et al. (2023). TCMEB: Performance Evaluation of Large Language Models on Traditional Chinese Medicine
Examinations. arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                              |
|-------------------------|------------------------------------------------------|
| **📛 Title**            | ShenNong-TCM (TCMEB)                                 |
| **🔗 Source**           | https://github.com/ywjawmw/TCMEB/blob/main           |
| **📄 Target Organ**     | Clinical Documents                                   |
| **📅 Last Accessed**    | December 31, 2026                                    |
| **🎯 Supported Tasks**  | 💬 Question Answering (Traditional Chinese medicine) |
| **📐 Image Size**       | ❓ Not specified in the source record                |
| **📁 Data Format**      | JSON records                                         |
| **👥 Demographics**     | ❓ Not specified in the source record                |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                |

| Category                | Details                                      |
|-------------------------|----------------------------------------------|
| **👥 Total Records**    | 113,000 question-answer pairs                |
| **🏥 Imaging Modality** | Clinical text (traditional Chinese medicine) |
| **🔐 License**          | ❓ Not specified in the source record        |

#### 🏷️ Task Details

- **Task Type**: 💬 Question Answering (Traditional Chinese medicine)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2023.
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
@misc{yue2023 TCMEB,
title={TCMEB: Performance Evaluation of Large Language Models Based on Traditional Chinese Medicine Benchmarks},
author={Wenjing Yue, Wei Zhu and Xiaoling Wang},
year={2023},
publisher = {GitHub},
journal = {GitHub repository},
howpublished = {\url{https://github.com/ywjawmw/TCMEB}},
}
```

---
