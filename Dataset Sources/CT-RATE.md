### 🫁 CT-RATE

**Study**: Hamamci, et al. (2024). A foundation model utilizing chest CT volumes and radiology reports for
supervised-level zero-shot classification of lung cancer. Medical Image Analysis.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                |
|-------------------------|--------------------------------------------------------|
| **📛 Title**            | CT-RATE                                                |
| **🔗 Source**           | https://huggingface.co/datasets/ibrahimhamamci/CT-RATE |
| **🫁 Target Organ**     | Lungs                                                  |
| **📅 Last Accessed**    | December 31, 2026                                      |
| **🎯 Supported Tasks**  | 🏷️ Multi-label Classification, 📝 Report Generation    |
| **📐 Image Size**       | ❓ Not specified in the source record                  |
| **📁 Data Format**      | NIfTI compressed volumes (.nii.gz) and CSV tables      |
| **👥 Demographics**     | ❓ Not specified in the source record                  |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                  |

| Category                | Details                                         |
|-------------------------|-------------------------------------------------|
| **👥 Total Records**    | 50,188 CT volumes from 21,304 patients          |
| **🏥 Imaging Modality** | Computed Tomography (CT) with radiology reports |
| **🔐 License**          | ❓ Not specified in the source record           |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of the recorded diagnostic classes.
- **Number of Classes**: Multi-label (18 chest findings on 2,497 patients)

#### 🏷️ Task Details

- **Task Type**: 🏷️ Multi-label Classification, 📝 Report Generation

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2024.
- ✅ Pairs medical figures with expert-written captions for vision-language research.
- 🔐 License: ❓ Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect                  | Recommendation                                                                                                                                                                      |
|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Class Balance**       | The class frequencies are uneven; report per-class precision, recall, and F1 alongside the overall accuracy, and consider class weighting or resampling.                            |
| **External Validation** | A single-center or single-scanner collection transfers poorly; validate any trained model on an external cohort before drawing clinical conclusions.                                |
| **Caption Grounding**   | Figure captions describe the figure's context, not always its pixels; filter or align the text before training captioning or retrieval models.                                      |
| **Split Discipline**    | Follow the publisher's official train/validation/test split when one ships with the data; for challenge collections, keep the held-out set untouched for leaderboard comparability. |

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
@article{hamamci2024foundation,
title={A foundation model utilizing chest CT volumes and radiology reports for supervised-level zero-shot classification of lung cancer},
author={Hamamci, Ibrahim and Er, Sezgin and Almas, Furkan and Simsek, Ayse Gulnihan and Esirgun, Sevval Nil and Dogan, Irem and Dasdelen, Muhammed Furkan and Wittmann, Bastian and Es, Berke and Others},
journal={Medical Image Analysis},
volume={97},
pages={103228},
year={2024}
}
```

---
