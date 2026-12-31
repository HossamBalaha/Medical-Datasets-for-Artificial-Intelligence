### 📄 HealthSearchQA

**Study**: Singhal, et al. (2023). Large Language Models Encode Clinical Knowledge. Nature.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                            |
|-------------------------|----------------------------------------------------|
| **📛 Title**            | HealthSearchQA                                     |
| **🔗 Source**           | https://www.nature.com/articles/s41586-023-06291-2 |
| **📄 Target Organ**     | Clinical Documents                                 |
| **📅 Last Accessed**    | December 31, 2026                                  |
| **🎯 Supported Tasks**  | 💬 Question Answering                              |
| **📐 Image Size**       | ❓ Not specified in the source record              |
| **📁 Data Format**      | ❓ Not specified in the source record              |
| **👥 Demographics**     | ❓ Not specified in the source record              |
| **🔄 Train/Test Split** | ❓ Not specified in the source record              |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **👥 Total Records**    | 3,173 question-answer pairs           |
| **🏥 Imaging Modality** | Clinical text (health questions)      |
| **🔐 License**          | ❓ Not specified in the source record |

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
@article{singhalLargeLanguageModels2023,
title = {Large Language Models Encode Clinical Knowledge},
author = {Singhal, Karan and Azizi, Shekoofeh and Tu, Tao and Mahdavi, S. Sara and Wei, Jason and Chung, Hyung Won and Scales, Nathan and Tanwani, Ajay and {Cole-Lewis}, Heather and Pfohl, Stephen and Payne, Perry and Seneviratne, Martin and Gamble, Paul and Kelly, Chris and Babiker, Abubakr and Sch{\"a}rli, Nathanael and Chowdhery, Aakanksha and Mansfield, Philip and {Demner-Fushman}, Dina and {Ag{\"u}era y Arcas}, Blaise and Webster, Dale and Corrado, Greg S. and Matias, Yossi and Chou, Katherine and Gottweis, Juraj and Tomasev, Nenad and Liu, Yun and Rajkomar, Alvin and Barral, Joelle and Semturs, Christopher and Karthikesalingam, Alan and Natarajan, Vivek},
year = {2023},
journal = {Nature},
volume = {620},
number = {7972},
pages = {172--180},
publisher = {Nature Publishing Group}
}
```

---
