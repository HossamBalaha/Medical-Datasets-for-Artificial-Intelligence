### 🧫 Herlev Pap Smear

**Study**: Jantzen, et al. (2005). Pap-smear benchmark data for pattern classification. Nature inspired smart
information systems (NiSIS 2005).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                          |
|-------------------------|--------------------------------------------------|
| **📛 Title**            | Herlev Pap Smear                                 |
| **🔗 Source**           | https://mde-lab.aegean.gr/index.php/downloads/   |
| **🧫 Target Organ**     | Cells (Cervix)                                   |
| **📅 Last Accessed**    | December 31, 2026                                |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification (Cervical cytology) |
| **📐 Image Size**       | Variable (min 32 × 103 to max 280 × 355 pixels)  |
| **📁 Data Format**      | BMP images (.bmp)                                |
| **👥 Demographics**     | ❓ Not specified in the source record            |
| **🔄 Train/Test Split** | ❓ Not specified in the source record            |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 917                                   |
| **🏥 Imaging Modality** | Histopathology                        |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of cervix.
- **Number of Classes**: Multiclass (7 cervical cell classes)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2003.
- ✅ Carries diagnostic labels for cervix classification.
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
@article{jantzen2005pap,
title={Pap-smear benchmark data for pattern classification},
author={Jantzen, Jan and Norup, Jonas and Dounias, Georgios and Bjerregaard, Beth},
journal={Nature inspired smart information systems (NiSIS 2005)},
pages={1--9},
year={2005}
}
```

---
