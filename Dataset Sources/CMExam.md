### 📄 CMExam

**Study**: Liu, et al. (2023). Benchmarking Large Language Models on CMExam--A Comprehensive Chinese Medical Exam
Dataset. arXiv preprint arXiv:2306.03030.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                 |
|-------------------------|-----------------------------------------|
| **📛 Title**            | CMExam                                  |
| **🔗 Source**           | https://github.com/williamliujl/CMExam/ |
| **📄 Target Organ**     | Clinical Documents                      |
| **📅 Last Accessed**    | December 31, 2026                       |
| **🎯 Supported Tasks**  | 💬 Question Answering                   |
| **📐 Image Size**       | ❓ Not specified in the source record   |
| **📁 Data Format**      | ❓ Not specified in the source record   |
| **👥 Demographics**     | ❓ Not specified in the source record   |
| **🔄 Train/Test Split** | ❓ Not specified in the source record   |

| Category                | Details                                      |
|-------------------------|----------------------------------------------|
| **👥 Total Records**    | 68,000 exam questions                        |
| **🏥 Imaging Modality** | Clinical text (Chinese medical examinations) |
| **🔐 License**          | ❓ Not specified in the source record        |

#### 🏷️ Task Details

- **Task Type**: 💬 Question Answering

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
@article{liu2023benchmarking,
title={Benchmarking Large Language Models on CMExam--A Comprehensive Chinese Medical Exam Dataset},
author={Liu, Junling and Zhou, Peilin and Hua, Yining and Chong, Dading and Tian, Zhongyu and Liu, Andrew and Wang, Helin and You, Chenyu and Guo, Zhenhua and Zhu, Lei and others},
journal={arXiv preprint arXiv:2306.03030},
year={2023}
}
```

---
