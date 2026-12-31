### 📄 ROCOv2

**Study**: Pelka, et al. (2018). Radiology Objects in COntext (ROCO): A Multimodal Image Dataset. Medical Image
Computing and Computer-Assisted Intervention (MICCAI) Workshop on Deep Learning in Medical Image Analysis.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                               |
|-------------------------|---------------------------------------|
| **📛 Title**            | ROCOv2                                |
| **🔗 Source**           | https://zenodo.org/records/8333645    |
| **📄 Target Organ**     | Clinical Documents                    |
| **📅 Last Accessed**    | December 31, 2026                     |
| **🎯 Supported Tasks**  | 📝 Image Captioning (Radiology)       |
| **📐 Image Size**       | ❓ Not specified in the source record |
| **📁 Data Format**      | ❓ Not specified in the source record |
| **👥 Demographics**     | ❓ Not specified in the source record |
| **🔄 Train/Test Split** | ❓ Not specified in the source record |

| Category                | Details                                      |
|-------------------------|----------------------------------------------|
| **👥 Total Records**    | 80,080 image-caption pairs                   |
| **🏥 Imaging Modality** | Radiology figures with captions and concepts |
| **🔐 License**          | ❓ Not specified in the source record        |

#### 🏷️ Task Details

- **Task Type**: 📝 Image Captioning (Radiology)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2023.
- ✅ Pairs medical figures with expert-written captions for vision-language research.
- 🔐 License: ❓ Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect                | Recommendation                                                                                                                                                                      |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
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
@inproceedings{pelka2018radiology,
title={Radiology Objects in COntext (ROCO): a multimodal image dataset},
author={Pelka, Obioma and Koitka, Sven and R{\"u}ckert, Johannes and Nensa, Felix and Friedrich, Christoph M},
booktitle={Intravascular Imaging and Computer Assisted Stenting and Large-Scale Annotation of Biomedical Data and Expert Label Synthesis: 7th Joint International Workshop, CVII-STENT 2018 and Third International Workshop, LABELS 2018, Held in Conjunction with MICCAI 2018, Granada, Spain, September 16, 2018, Proceedings 3},
pages={180--189},
year={2018},
organization={Springer}
}
```

---
