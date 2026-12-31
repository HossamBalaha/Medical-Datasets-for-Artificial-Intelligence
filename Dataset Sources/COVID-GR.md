### 🫁 COVID-GR

**Study**: Tabik, et al. (2020). COVIDGR dataset and COVID-SDNet methodology for predicting COVID-19 based on chest
X-ray images. IEEE journal of biomedical and health informatics.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                               |
|-------------------------|---------------------------------------|
| **📛 Title**            | COVID-GR                              |
| **🔗 Source**           | https://github.com/ari-dasci/covidgr  |
| **🫁 Target Organ**     | Lungs (Lung)                          |
| **📅 Last Accessed**    | December 31, 2026                     |
| **🎯 Supported Tasks**  | 🏷️ Binary Classification              |
| **📐 Image Size**       | ❓ Not specified in the source record |
| **📁 Data Format**      | JPEG images                           |
| **👥 Demographics**     | ❓ Not specified in the source record |
| **🔄 Train/Test Split** | ❓ Not specified in the source record |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 852                                   |
| **🏥 Imaging Modality** | X-ray                                 |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of lung.
- **Number of Classes**: Binary (COVID-19 vs. normal)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2020.
- ✅ Carries diagnostic labels for lung classification.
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
@article{tabik2020covidgr,
title={COVIDGR dataset and COVID-SDNet methodology for predicting COVID-19 based on chest X-ray images},
author={Tabik, Siham and G{\'o}mez-R{\'\i}os, Anabel and Mart{\'\i}n-Rodr{\'\i}guez, Jos{\'e} Luis and Sevillano-Garc{\'\i}a, Iv{\'a}n and Rey-Area, Manuel and Charte, David and Guirado, Emilio and Su{\'a}rez, Juan-Luis and Luengo, Juli{\'a}n and Valero-Gonz{\'a}lez, MA and others},
journal={IEEE journal of biomedical and health informatics},
volume={24},
number={12},
pages={3595--3605},
year={2020},
publisher={IEEE}
}
```

---
