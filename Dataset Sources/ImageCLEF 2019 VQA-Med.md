### 📄 ImageCLEF 2019 VQA-Med

**Study**: Ben Abacha, et al. (2019). VQA-Med: Overview of the Medical Visual Question Answering Task at ImageCLEF 2019.
CLEF Working Notes.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                     |
|-------------------------|---------------------------------------------|
| **📛 Title**            | ImageCLEF 2019 VQA-Med                      |
| **🔗 Source**           | https://www.imageclef.org/2019/medical/vqa/ |
| **📄 Target Organ**     | Clinical Documents                          |
| **📅 Last Accessed**    | December 31, 2026                           |
| **🎯 Supported Tasks**  | 💬 Visual Question Answering                |
| **📐 Image Size**       | ❓ Not specified in the source record       |
| **📁 Data Format**      | Text records and JPEG images                |
| **👥 Demographics**     | ❓ Not specified in the source record       |
| **🔄 Train/Test Split** | ❓ Not specified in the source record       |

| Category                | Details                                   |
|-------------------------|-------------------------------------------|
| **👥 Total Records**    | 15,292 question-answer pairs              |
| **🏥 Imaging Modality** | Medical images with questions and answers |
| **🔐 License**          | ❓ Not specified in the source record     |

#### 🏷️ Task Details

- **Task Type**: 💬 Visual Question Answering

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
@Inproceedings{ImageCLEFVQA-Med2019,
author = {Asma {Ben Abacha} and Sadid A. Hasan and Vivek V. Datla and Joey Liu and Dina Demner-Fushman and Henning M\"uller},
title = {VQA-Med: Overview of the Medical Visual Question Answering Task at ImageCLEF 2019},
booktitle = {CLEF 2019 Working Notes},
series = {{CEUR} Workshop Proceedings},
year = {2019},
publisher = {CEUR-WS.org $<$http://ceur-ws.org$>$},
month = {September 9-12},
address = {Lugano, Switzerland}
}
```

---
