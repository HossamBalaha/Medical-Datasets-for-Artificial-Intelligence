### 👁️ Multi-Label Retinal Diseases

**Study**: Rodríguez, et al. (2022). Multi-Label Retinal Disease Detection Using EfficientNet. IEEE Access.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                          |
|-------------------------|--------------------------------------------------|
| **📛 Title**            | Multi-Label Retinal Diseases                     |
| **🔗 Source**           | https://data.mendeley.com/datasets/pc4mb3h8hz/1  |
| **👁️ Target Organ**     | Retina (Retina)                                  |
| **📅 Last Accessed**    | December 31, 2026                                |
| **🎯 Supported Tasks**  | 🏷️ Multi-label Classification (Retinal diseases) |
| **📐 Image Size**       | ❓ Not specified in the source record            |
| **📁 Data Format**      | TIFF images (.tif) and PNG images                |
| **👥 Demographics**     | ❓ Not specified in the source record            |
| **🔄 Train/Test Split** | ❓ Not specified in the source record            |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 2,451                                 |
| **🏥 Imaging Modality** | Fundus photography                    |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of retina.
- **Number of Classes**: Multi-label (20 retinal disease labels)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2022.
- ✅ Carries diagnostic labels for retina classification.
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
@article{rodriguez2022multi,
title={Multi-label retinal disease classification using transformers},
author={Rodr{\'\i}guez, Manuel Alejandro and AlMarzouqi, Hasan and Liatsis, Panos},
journal={IEEE Journal of Biomedical and Health Informatics},
year={2022},
publisher={IEEE}
}
```

---
