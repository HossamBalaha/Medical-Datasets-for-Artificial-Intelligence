### 🧠 EAV

**Study**: Lee, et al. (2024). EAV: EEG-Audio-Video Dataset for Emotion Recognition in Conversational Contexts.
Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                            |
|-------------------------|----------------------------------------------------|
| **📛 Title**            | EAV                                                |
| **🔗 Source**           | https://github.com/nubcico/EAV                     |
| **🧠 Target Organ**     | Brain                                              |
| **📅 Last Accessed**    | December 31, 2026                                  |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification (Emotion recognition) |
| **📐 Image Size**       | ❓ Not specified in the source record              |
| **📁 Data Format**      | ❓ Not specified in the source record              |
| **👥 Demographics**     | ❓ Not specified in the source record              |
| **🔄 Train/Test Split** | ❓ Not specified in the source record              |

| Category                | Details                                                               |
|-------------------------|-----------------------------------------------------------------------|
| **🖼️ Total Images**     | 30-channel EEG with synchronized audio and video from 35 participants |
| **🏥 Imaging Modality** | Electroencephalography (EEG), audio, and video                        |
| **🔐 License**          | ❓ Not specified in the source record                                 |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of emotion recognition.
- **Number of Classes**: Multiclass (emotion labels)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2024.
- ✅ Carries diagnostic labels for brain classification.
- 🔐 License: ❓ Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect                  | Recommendation                                                                                                                                                                      |
|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Class Balance**       | The class frequencies are uneven; report per-class precision, recall, and F1 alongside the overall accuracy, and consider class weighting or resampling.                            |
| **External Validation** | A single-center or single-scanner collection transfers poorly; validate any trained model on an external cohort before drawing clinical conclusions.                                |
| **Split Discipline**    | Follow the publisher's official train/validation/test split when one ships with the data; for challenge collections, keep the held-out set untouched for leaderboard comparability. |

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
@article{lee2024eav,
title={EAV: EEG-Audio-Video Dataset for Emotion Recognition in Conversational Contexts},
author={Lee, Min-Ho and Shomanov, Adai and Begim, Balgyn and Kabidenova, Zhuldyz and Nyssanbay, Aruna and Yazici, Adnan and Lee, Seong-Whan},
journal={Scientific Data},
volume={11},
number={1},
pages={1026},
year={2024},
publisher={Nature Publishing Group UK London}
}
```

---
