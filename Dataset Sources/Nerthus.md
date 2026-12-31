### 🩺 Nerthus

**Study**: Pogorelov, et al. (2017). Nerthus: A Bowel Preparation Quality Dataset. ACM Multimedia Systems Conference.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                  |
|-------------------------|----------------------------------------------------------|
| **📛 Title**            | Nerthus                                                  |
| **🔗 Source**           | https://datasets.simula.no/nerthus/                      |
| **🩺 Target Organ**     | Gastrointestinal                                         |
| **📅 Last Accessed**    | December 31, 2026                                        |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification (Bowel preparation quality) |
| **📐 Image Size**       | ❓ Not specified in the source record                    |
| **📁 Data Format**      | JPEG images                                              |
| **👥 Demographics**     | ❓ Not specified in the source record                    |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                    |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 5,525                                 |
| **🏥 Imaging Modality** | Endoscopy                             |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of bowel preparation quality.
- **Number of Classes**: Ordinal (4 cleanliness grades)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2017.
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
@inproceedings{Pogorelov:2017:NBP:3083187.3083216,
title = {Nerthus: A Bowel Preparation Quality Video Dataset},
author = {
Pogorelov, Konstantin and Randel, Kristin Ranheim and de Lange, Thomas and
Eskeland, Sigrun Losada and Griwodz, Carsten and Johansen, Dag and
Spampinato, Concetto and Taschwer, Mario and Lux, Mathias and
Schmidt, Peter Thelin and Riegler, Michael and Halvorsen, P{\aa}l
},
booktitle = {Proceedings of the 8th ACM on Multimedia Systems Conference},
series = {MMSys'17},
year = {2017},
location = {Taipei, Taiwan},
pages = {170--174},
numpages = {5},
doi = {10.1145/3083187.3083216},
acmid = {3083216},
publisher = {ACM},
address = {New York, NY, USA},
}
```

---
