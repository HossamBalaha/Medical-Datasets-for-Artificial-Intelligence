### 🧠 Linguistic Meaning (fMRI)

**Study**: Pereira, et al. (2018). Toward a Universal Decoder of Linguistic Meaning from Brain Activation. Nature
Communications.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                            |
|-------------------------|----------------------------------------------------|
| **📛 Title**            | Linguistic Meaning (fMRI)                          |
| **🔗 Source**           | https://osf.io/crwz7/                              |
| **🧠 Target Organ**     | Brain                                              |
| **📅 Last Accessed**    | December 31, 2026                                  |
| **🎯 Supported Tasks**  | 🏷️ Semantic Decoding (Brain activation to meaning) |
| **📐 Image Size**       | ❓ Not specified in the source record              |
| **📁 Data Format**      | ❓ Not specified in the source record              |
| **👥 Demographics**     | ❓ Not specified in the source record              |
| **🔄 Train/Test Split** | ❓ Not specified in the source record              |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | ❓ Not specified in the source record |
| **🏥 Imaging Modality** | Functional MRI (fMRI)                 |
| **🔐 License**          | ❓ Not specified in the source record |

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2018.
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
@article{pereira2018toward,
title={Toward a universal decoder of linguistic meaning from brain activation},
author={Pereira, Francisco and Lou, Bin and Pritchett, Brianna and Ritter, Samuel and Gershman, Samuel J and Kanwisher, Nancy and Botvinick, Matthew and Fedorenko, Evelina},
journal={Nature communications},
volume={9},
number={1},
pages={963},
year={2018},
publisher={Nature Publishing Group UK London}
}
```

---
