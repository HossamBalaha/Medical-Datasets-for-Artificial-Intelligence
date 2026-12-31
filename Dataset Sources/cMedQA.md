### 📄 cMedQA

**Study**: Zhang, et al. (2018). Multi-Scale Attentive Interaction Networks for Chinese Medical Question Answering.
arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                  |
|-------------------------|------------------------------------------|
| **📛 Title**            | cMedQA                                   |
| **🔗 Source**           | https://github.com/zhangsheng93/cMedQA2  |
| **📄 Target Organ**     | Clinical Documents                       |
| **📅 Last Accessed**    | December 31, 2026                        |
| **🎯 Supported Tasks**  | 💬 Question Answering (Chinese clinical) |
| **📐 Image Size**       | ❓ Not specified in the source record    |
| **📁 Data Format**      | CSV tables                               |
| **👥 Demographics**     | ❓ Not specified in the source record    |
| **🔄 Train/Test Split** | ❓ Not specified in the source record    |

| Category                | Details                                   |
|-------------------------|-------------------------------------------|
| **👥 Total Records**    | 108,000 question-answer pairs             |
| **🏥 Imaging Modality** | Clinical text (Chinese medical questions) |
| **🔐 License**          | ❓ Not specified in the source record     |

#### 🏷️ Task Details

- **Task Type**: 💬 Question Answering (Chinese clinical)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2018.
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
@ARTICLE{8548603,
author={Zhang, Sheng and Zhang, Xin and Wang, Hui and Guo, Lixiang and Liu, Shanshan},
journal={IEEE Access},
title={Multi-Scale Attentive Interaction Networks for Chinese Medical Question Answer Selection},
year={2018},
volume={6},
number={},
pages={74061-74071},
keywords={Biomedical imaging;Data mining;Semantics;Medical services;Feature extraction;Knowledge discovery;Medical question answering;interactive attention;deep learning;deep neural networks},
doi={10.1109/ACCESS.2018.2883637}}
```

---
