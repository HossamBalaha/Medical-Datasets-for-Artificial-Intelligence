### 🩺 Kvasir-Capsule

**Study**: Smedsrud, et al. (2021). Kvasir-Capsule, a video capsule endoscopy dataset. Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                  |
|-------------------------|----------------------------------------------------------|
| **📛 Title**            | Kvasir-Capsule                                           |
| **🔗 Source**           | https://datasets.simula.no/kvasir-capsule/               |
| **🩺 Target Organ**     | Gastrointestinal                                         |
| **📅 Last Accessed**    | December 31, 2026                                        |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification (Wireless capsule findings) |
| **📐 Image Size**       | ❓ Not specified in the source record                    |
| **📁 Data Format**      | ❓ Not specified in the source record                    |
| **👥 Demographics**     | ❓ Not specified in the source record                    |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                    |

| Category                | Details                                          |
|-------------------------|--------------------------------------------------|
| **🖼️ Total Images**     | 4,741,502 labeled frames from 117 capsule videos |
| **🏥 Imaging Modality** | Wireless capsule endoscopy video                 |
| **🔐 License**          | ❓ Not specified in the source record            |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of wireless capsule findings.
- **Number of Classes**: Multiclass (14 anatomical and pathological findings)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2021.
- ✅ Carries diagnostic labels for gastrointestinal classification.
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
@article{smedsrud2021kvasir,
title={Kvasir-Capsule, a video capsule endoscopy dataset},
author={Smedsrud, Pia H and Thambawita, Vajira and Hicks, Steven A and Gjestang, Henrik and Nedrejord, Oda Olsen and N{\ae}ss, Espen and Borgli, Hanna and Jha, Debesh and Berstad, Tor Jan Derek and Eskeland, Sigrun L and others},
journal={Scientific Data},
volume={8},
number={1},
pages={142},
year={2021},
publisher={Nature Publishing Group UK London}
}
```

---
