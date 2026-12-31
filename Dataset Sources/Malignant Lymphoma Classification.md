### 🔬 Malignant Lymphoma Classification

**Study**: Orlov, et al. (2010). Automatic Classification of Lymphoma Images With Transform-Based Global Features. IEEE
transactions on information technology in biomedicine : a publication of the IEEE Engineering in Medicine and Biology
Society.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                     |
|-------------------------|-----------------------------------------------------------------------------|
| **📛 Title**            | Malignant Lymphoma Classification                                           |
| **🔗 Source**           | https://www.kaggle.com/datasets/andrewmvd/malignant-lymphoma-classification |
| **🧫 Target Organ**     | Cells (Tissue)                                                              |
| **📅 Last Accessed**    | December 31, 2026                                                           |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification (Lymphoma subtypes)                            |
| **📐 Image Size**       | ❓ Not specified in the source record                                       |
| **📁 Data Format**      | TIFF images (.tif)                                                          |
| **👥 Demographics**     | ❓ Not specified in the source record                                       |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                       |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 374                                   |
| **🏥 Imaging Modality** | Histopathology                        |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of tissue.
- **Number of Classes**: Multiclass (3 lymphoma subtypes)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2010.
- ✅ Carries diagnostic labels for tissue classification.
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
@article{article,
author = {Orlov, Nikita and Chen, Wayne and Eckley, David and Macura, Tomasz and Shamir, Lior and Jaffe, Elaine and Goldberg, Ilya},
year = {2010},
month = {07},
pages = {1003-13},
title = {Automatic Classification of Lymphoma Images With Transform-Based Global Features},
volume = {14},
journal = {IEEE transactions on information technology in biomedicine : a publication of the IEEE Engineering in Medicine and Biology Society},
doi = {10.1109/TITB.2010.2050695}
}
```

---
