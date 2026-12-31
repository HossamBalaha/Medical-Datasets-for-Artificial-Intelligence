### 🔬 Quilt-1M

**Study**: Ikezogwo, et al. (2023). Quilt-1M: One Million Image-Text Pairs for Histopathology. Advances in Neural
Information Processing Systems (NeurIPS) Datasets and Benchmarks.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                            |
|-------------------------|--------------------------------------------------------------------|
| **📛 Title**            | Quilt-1M                                                           |
| **🔗 Source**           | https://quilt1m.github.io/                                         |
| **🧫 Target Organ**     | Cells                                                              |
| **📅 Last Accessed**    | December 31, 2026                                                  |
| **🎯 Supported Tasks**  | 📝 Image Captioning (Histopathology), 💬 Visual Question Answering |
| **📐 Image Size**       | ❓ Not specified in the source record                              |
| **📁 Data Format**      | CSV tables and JPEG images                                         |
| **👥 Demographics**     | ❓ Not specified in the source record                              |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                              |

| Category                | Details                                                                                   |
|-------------------------|-------------------------------------------------------------------------------------------|
| **👥 Total Records**    | 1 million image-text pairs derived from 4,504 educational videos (768,826 training pairs) |
| **🏥 Imaging Modality** | Histopathology with narrative captions                                                    |
| **🔐 License**          | ❓ Not specified in the source record                                                     |

#### 🏷️ Task Details

- **Task Type**: 📝 Image Captioning (Histopathology), 💬 Visual Question Answering

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2023.
- ✅ Pairs clinical records with expert-written questions and answers for language-model research.
- The largest public histopathology vision-language corpus, mined from educational YouTube videos.
- The same project ships derived instruction and VQA artifacts (Quilt-Instruct and Quilt-VQA) through its benchmark
  site.
- 🔐 License: Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect                | Recommendation                                                                                                                                                                      |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Benchmark Hygiene** | Question datasets leak easily through paraphrased training data; evaluate on the publisher's held-out split and report zero-shot settings separately from fine-tuned ones.          |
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
@article{ikezogwo2023quilt,
title={Quilt-1M: One Million Image-Text Pairs for Histopathology},
author={Ikezogwo, Wisdom Oluchi and Seyfioglu, Mehmet Saygin and Ghezloo, Fatemeh and Geva, Dylan Stefan Chan and Mohammed, Fatwir Sheikh
and Anand, Pavan Kumar and Krishna, Ranjay and Shapiro, Linda},
journal={arXiv preprint arXiv:2306.11207},
year={2023}
}
```

---
