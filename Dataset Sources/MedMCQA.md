### 📄 MedMCQA

**Study**: Pal, et al. (2022). MedMCQA: A Large-scale Multi-Subject Multi-Choice Dataset for Medical domain Question
Answering. Proceedings of the Conference on Health, Inference, and Learning.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                               |
|-------------------------|---------------------------------------|
| **📛 Title**            | MedMCQA                               |
| **🔗 Source**           | https://medmcqa.github.io/            |
| **📄 Target Organ**     | Clinical Documents                    |
| **📅 Last Accessed**    | December 31, 2026                     |
| **🎯 Supported Tasks**  | 💬 Question Answering                 |
| **📐 Image Size**       | ❓ Not specified in the source record |
| **📁 Data Format**      | JSON records                          |
| **👥 Demographics**     | ❓ Not specified in the source record |
| **🔄 Train/Test Split** | ❓ Not specified in the source record |

| Category                | Details                                |
|-------------------------|----------------------------------------|
| **👥 Total Records**    | 193,155 question-answer pairs          |
| **🏥 Imaging Modality** | Clinical text (medical exam questions) |
| **🔐 License**          | ❓ Not specified in the source record  |

#### 🏷️ Task Details

- **Task Type**: 💬 Question Answering

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2022.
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
@InProceedings{pmlr-v174-pal22a,
title =          {MedMCQA: A Large-scale Multi-Subject Multi-Choice Dataset for Medical domain Question Answering},
author =       {Pal, Ankit and Umapathi, Logesh Kumar and Sankarasubbu, Malaikannan},
booktitle =          {Proceedings of the Conference on Health, Inference, and Learning},
pages =          {248--260},
year =          {2022},
editor =          {Flores, Gerardo and Chen, George H and Pollard, Tom and Ho, Joyce C and Naumann, Tristan},
volume =          {174},
series =          {Proceedings of Machine Learning Research},
month =          {07--08 Apr},
publisher =    {PMLR},
pdf =          {https://proceedings.mlr.press/v174/pal22a/pal22a.pdf},
url =          {https://proceedings.mlr.press/v174/pal22a.html},
abstract =          {This paper introduces MedMCQA, a new large-scale, Multiple-Choice Question Answering (MCQA) dataset designed to address real-world medical entrance exam questions. More than 194k high-quality AIIMS & NEET PG entrance exam MCQs covering 2.4k healthcare topics and 21 medical subjects are collected with an average token length of 12.77 and high topical diversity. Each sample contains a question, correct answer(s), and other options which requires a deeper language understanding as it tests the 10+ reasoning abilities of a model across a wide range of medical subjects & topics. A detailed explanation of the solution, along with the above information, is provided in this study.}
}
```

---
