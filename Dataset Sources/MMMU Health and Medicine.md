### 📄 MMMU Health and Medicine

**Study**: Yue, et al. (2023). MMMU: A Massive Multi-discipline Multimodal Understanding and Reasoning Benchmark for
Expert AGI. IEEE Conference on Computer Vision and Pattern Recognition (CVPR).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                   |
|-------------------------|-----------------------------------------------------------|
| **📛 Title**            | MMMU Health and Medicine                                  |
| **🔗 Source**           | https://mmmu-benchmark.github.io/                         |
| **📄 Target Organ**     | Clinical Documents                                        |
| **📅 Last Accessed**    | December 31, 2026                                         |
| **🎯 Supported Tasks**  | 💬 Question Answering (Expert-level multimodal reasoning) |
| **📐 Image Size**       | ❓ Not specified in the source record                     |
| **📁 Data Format**      | ❓ Not specified in the source record                     |
| **👥 Demographics**     | ❓ Not specified in the source record                     |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                     |

| Category                | Details                                                        |
|-------------------------|----------------------------------------------------------------|
| **👥 Total Records**    | 1,752 health-and-medicine questions (from the 11.5K benchmark) |
| **🏥 Imaging Modality** | Multimodal exam questions (diagrams and text)                  |
| **🔐 License**          | ❓ Not specified in the source record                          |

#### 🏷️ Task Details

- **Task Type**: 💬 Question Answering (Expert-level multimodal reasoning)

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
@article{yue2023mmmu,
title={MMMU: A Massive Multi-discipline Multimodal Understanding and Reasoning Benchmark for Expert AGI},
author={Xiang Yue and Yuansheng Ni and Kai Zhang and Tianyu Zheng and Ruoqi Liu and Ge Zhang and Samuel Stevens and Dongfu Jiang and Weiming Ren and Yuxuan Sun and Cong Wei and Botao Yu and Ruibin Yuan and Renliang Sun and Ming Yin and Boyuan Zheng and Zhenzhu Yang and Yibo Liu and Wenhao Huang and Huan Sun and Yu Su and Wenhu Chen},
journal={arXiv preprint arXiv:2311.16502},
year={2023},
}
```

---
