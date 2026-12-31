### 📄 Chinese Medical Dialogue Dataset

**Study**: The dataset's distribution record on the Alibaba Tianchi platform (2019).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                  |
|-------------------------|------------------------------------------|
| **📛 Title**            | Chinese Medical Dialogue Dataset         |
| **🔗 Source**           | https://tianchi.aliyun.com/dataset/90163 |
| **📄 Target Organ**     | Clinical Documents                       |
| **📅 Last Accessed**    | December 31, 2026                        |
| **🎯 Supported Tasks**  | 💬 Question Answering                    |
| **📐 Image Size**       | ❓ Not specified in the source record    |
| **📁 Data Format**      | CSV tables                               |
| **👥 Demographics**     | ❓ Not specified in the source record    |
| **🔄 Train/Test Split** | ❓ Not specified in the source record    |

| Category                | Details                                  |
|-------------------------|------------------------------------------|
| **👥 Total Records**    | 792,000 question-answer pairs            |
| **🏥 Imaging Modality** | Clinical text (Chinese medical dialogue) |
| **🔐 License**          | ❓ Not specified in the source record    |

#### 🏷️ Task Details

- **Task Type**: 💬 Question Answering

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

---
