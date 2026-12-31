### 🧠 SEED

**Study**: Zheng, et al. (2015). Investigating Critical Frequency Bands and Channels for Emotion Recognition. IEEE
Transactions on Autonomous Mental Development.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                            |
|-------------------------|----------------------------------------------------|
| **📛 Title**            | SEED                                               |
| **🔗 Source**           | https://bcmi.sjtu.edu.cn/home/seed/seed.html       |
| **🧠 Target Organ**     | Brain                                              |
| **📅 Last Accessed**    | December 31, 2026                                  |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification (Emotion recognition) |
| **📐 Image Size**       | ❓ Not specified in the source record              |
| **📁 Data Format**      | ❓ Not specified in the source record              |
| **👥 Demographics**     | ❓ Not specified in the source record              |
| **🔄 Train/Test Split** | ❓ Not specified in the source record              |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | ❓ Not specified in the source record |
| **🏥 Imaging Modality** | Electroencephalography (EEG)          |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of emotion recognition.
- **Number of Classes**: Multiclass (3 emotion categories)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2015.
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
@article{zheng2015investigating,
title={Investigating Critical Frequency Bands and Channels for {EEG}-based Emotion Recognition with Deep Neural Networks},
author={Zheng, Wei-Long and Lu, Bao-Liang},
journal={IEEE Transactions on Autonomous Mental Development},
doi={10.1109/TAMD.2015.2431497},
year={2015}, volume={7}, number={3}, pages={162-175}, publisher={IEEE} }

@inproceedings{duan2013differential,
title={Differential entropy feature for {EEG}-based emotion classification},
author={Duan, Ruo-Nan and Zhu, Jia-Yi and Lu, Bao-Liang},
booktitle={6th International IEEE/EMBS Conference on Neural Engineering (NER)}, pages={81--84},
year={2013}, organization={IEEE} }
```

---
