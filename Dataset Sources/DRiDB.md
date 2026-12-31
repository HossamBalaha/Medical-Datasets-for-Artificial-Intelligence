### 👁️ DRiDB

**Study**: Prentašić, et al. (2013). Diabetic retinopathy image database (DRiDB): a new database for diabetic
retinopathy screening research. IEEE International Symposium on Image and Signal Processing and Analysis.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                           |
|-------------------------|---------------------------------------------------|
| **📛 Title**            | DRiDB                                             |
| **🔗 Source**           | https://ipg.fer.hr/ipg/resources/image_database   |
| **👁️ Target Organ**     | Eye (Eye)                                         |
| **📅 Last Accessed**    | December 31, 2026                                 |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification (DR severity)        |
| **📐 Image Size**       | Variable (min 75 × 100 to max 1704 × 2272 pixels) |
| **📁 Data Format**      | ❓ Not specified in the source record             |
| **👥 Demographics**     | ❓ Not specified in the source record             |
| **🔄 Train/Test Split** | ❓ Not specified in the source record             |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 648                                   |
| **🏥 Imaging Modality** | Fundus photography                    |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of eye.
- **Number of Classes**: Ordinal (3 severity grades)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2013.
- ✅ Carries diagnostic labels for eye classification.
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
@inproceedings{prentavsic2013diabetic,
title={Diabetic retinopathy image database (DRiDB): a new database for diabetic retinopathy screening programs research},
author={Prenta{\v{s}}i{\'c}, Pavle and Lon{\v{c}}ari{\'c}, Sven and Vatavuk, Zoran and Ben{\v{c}}i{\'c}, Goran and Suba{\v{s}}i{\'c}, Marko and Petkovi{\'c}, Tomislav and Dujmovi{\'c}, Lana and Malenica-Ravli{\'c}, Maja and Budimlija, Nikolina and Tadi{\'c}, Ra{\v{s}}eljka},
booktitle={2013 8th International symposium on image and signal processing and analysis (ISPA)},
pages={711--716},
year={2013},
organization={IEEE}
}
```

---
