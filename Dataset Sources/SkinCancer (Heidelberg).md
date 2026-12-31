### 🩹 SkinCancer (Heidelberg)

**Study**: Kriegsmann, et al. (2022). Deep Learning for the Detection of Malignant Melanoma and Other Skin Lesions.
Cancers.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                               |
|-------------------------|---------------------------------------------------------------------------------------|
| **📛 Title**            | SkinCancer (Heidelberg)                                                               |
| **🔗 Source**           | https://heidata.uni-heidelberg.de/dataset.xhtml?persistentId=doi:10.11588/data/7QCR8S |
| **🩹 Target Organ**     | Skin (Skin)                                                                           |
| **📅 Last Accessed**    | December 31, 2026                                                                     |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification (Skin tumors)                                            |
| **📐 Image Size**       | 395 × 395 pixels                                                                      |
| **📁 Data Format**      | JPEG images                                                                           |
| **👥 Demographics**     | ❓ Not specified in the source record                                                 |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                                 |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 129,364                               |
| **🏥 Imaging Modality** | Histopathology                        |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of skin.
- **Number of Classes**: Multiclass (16 tumor classes)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2023.
- ✅ Carries diagnostic labels for skin classification.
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
@article{kriegsmann2022deep,
title={Deep learning for the detection of anatomical tissue structures and neoplasms of the skin on scanned histopathological tissue sections},
author={Kriegsmann, Katharina and Lobers, Frithjof and Zgorzelski, Christiane and Kriegsmann, J{\"o}rg and Jan{\ss}en, Charlotte and Meli{\ss}, Rolf R{\"u}dinger and Muley, Thomas and Sack, Ulrich and Steinbuss, Georg and Kriegsmann, Mark},
journal={Frontiers in Oncology},
volume={12},
pages={1022967},
year={2022},
publisher={Frontiers Media SA}
}
```

---
