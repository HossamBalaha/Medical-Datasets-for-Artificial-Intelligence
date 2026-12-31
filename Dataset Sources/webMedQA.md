### 📄 webMedQA

**Study**: He, et al. (2019). Applying Deep Matching Networks to Chinese Medical Question Answering. arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                           |
|-------------------------|---------------------------------------------------|
| **📛 Title**            | webMedQA                                          |
| **🔗 Source**           | https://github.com/hejunqing/webMedQA/tree/master |
| **📄 Target Organ**     | Clinical Documents                                |
| **📅 Last Accessed**    | December 31, 2026                                 |
| **🎯 Supported Tasks**  | 💬 Question Answering (Chinese medical)           |
| **📐 Image Size**       | ❓ Not specified in the source record             |
| **📁 Data Format**      | ❓ Not specified in the source record             |
| **👥 Demographics**     | ❓ Not specified in the source record             |
| **🔄 Train/Test Split** | ❓ Not specified in the source record             |

| Category                | Details                                   |
|-------------------------|-------------------------------------------|
| **👥 Total Records**    | 63,284 question-answer pairs              |
| **🏥 Imaging Modality** | Clinical text (Chinese medical questions) |
| **🔐 License**          | ❓ Not specified in the source record     |

#### 🏷️ Task Details

- **Task Type**: 💬 Question Answering (Chinese medical)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2019.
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
@article{he2019applying,
title={Applying deep matching networks to Chinese medical question answering: A study and a dataset},
author={He, Junqing and Fu, Mingming and Tu, Manshu},
journal={BMC Medical Informatics and Decision Making},
volume={19},
number={2},
pages={52},
year={2019},
doi={10.1186/s12911-019-0761-8}
}
```

---
