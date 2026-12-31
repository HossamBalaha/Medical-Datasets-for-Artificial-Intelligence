### 🧠 ZuCo 2.0

**Study**: Hollenstein, et al. (2019). ZuCo 2.0: A Dataset of Physiological Recordings During Natural Reading and
Annotation. arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                               |
|-------------------------|---------------------------------------|
| **📛 Title**            | ZuCo 2.0                              |
| **🔗 Source**           | https://osf.io/2urht/                 |
| **🧠 Target Organ**     | Brain                                 |
| **📅 Last Accessed**    | December 31, 2026                     |
| **🎯 Supported Tasks**  | 🏷️ Semantic Decoding (EEG to text)    |
| **📐 Image Size**       | ❓ Not specified in the source record |
| **📁 Data Format**      | CSV tables                            |
| **👥 Demographics**     | ❓ Not specified in the source record |
| **🔄 Train/Test Split** | ❓ Not specified in the source record |

| Category                | Details                                        |
|-------------------------|------------------------------------------------|
| **🖼️ Total Images**     | ❓ Not specified in the source record          |
| **🏥 Imaging Modality** | Electroencephalography (EEG) with eye tracking |
| **🔐 License**          | ❓ Not specified in the source record          |

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2019.
- ✅ Carries diagnostic labels for brain classification.
- 🔐 License: ❓ Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect               | Recommendation                                                                                                                                                                      |
|----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Task Fit**         | Confirm the task's evaluation protocol against the publisher's definition before comparing results with published baselines.                                                        |
| **Split Discipline** | Follow the publisher's official train/validation/test split when one ships with the data; for challenge collections, keep the held-out set untouched for leaderboard comparability. |

#### 💡 Suggested Preprocessing Pipeline

1. **Preserve the Metadata**: Load the images with the publisher's reference reader and keep the original acquisition
   parameters and label definitions.
2. **Normalize per Modality**: Apply the modality's standard intensity scheme (windowing for CT, per-volume z-scoring
   for MRI, stain normalization for histology).
3. **Standardize the Inputs**: Resize to the model's working resolution while preserving aspect ratio, and keep the
   originals for final metric computation.
4. **Validate the Splits**: Check the class distribution inside every split before training; unexpected skew usually
   indicates a shuffled or corrupted partition.

#### 📚 Citation

```bibtex
@article{hollenstein2019zuco,
title={ZuCo 2.0: A dataset of physiological recordings during natural reading and annotation},
author={Hollenstein, Nora and Troendle, Marius and Zhang, Ce and Langer, Nicolas},
journal={arXiv preprint arXiv:1912.00903},
year={2019}
}
```

---
