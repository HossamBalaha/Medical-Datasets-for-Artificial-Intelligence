### 👁️ OLIVES

**Study**: Prabhushankar, et al. (2022). OLIVES Dataset: Ophthalmic Labels for Investigating Visual Eye Semantics. IEEE
Access.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                        |
|-------------------------|----------------------------------------------------------------|
| **📛 Title**            | OLIVES                                                         |
| **🔗 Source**           | https://github.com/olivesgatech/OLIVES_Dataset                 |
| **👁️ Target Organ**     | Eye                                                            |
| **📅 Last Accessed**    | December 31, 2026                                              |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification (Diabetic retinopathy biomarkers) |
| **📐 Image Size**       | 768 × 768 pixels                                               |
| **📁 Data Format**      | TIFF images (.tif)                                             |
| **👥 Demographics**     | ❓ Not specified in the source record                          |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                          |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 412                                   |
| **🏥 Imaging Modality** | Fundus photography                    |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of diabetic retinopathy biomarkers.
- **Number of Classes**: Binary (treatment-received vs. not-received)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2022.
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
@article{prabhushankar2022olives,
title={Olives dataset: Ophthalmic labels for investigating visual eye semantics},
author={Prabhushankar, Mohit and Kokilepersaud, Kiran and Logan, Yash-yee and Trejo Corona, Stephanie and AlRegib, Ghassan and Wykoff, Charles},
journal={Advances in Neural Information Processing Systems},
volume={35},
pages={9201--9216},
year={2022}
}
```

---
