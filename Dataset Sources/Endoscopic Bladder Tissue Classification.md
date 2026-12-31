### 🚽 Endoscopic Bladder Tissue Classification

**Study**: Lazo, et al. (2023). Semi-Supervised Bladder Tissue Classification in Multi-Domain Endoscopic Images. arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                           |
|-------------------------|-----------------------------------------------------------------------------------|
| **📛 Title**            | Endoscopic Bladder Tissue Classification                                          |
| **🔗 Source**           | https://www.kaggle.com/code/xokent/endoscopic-bladder-tissue-classification/input |
| **🚽 Target Organ**     | Bladder (bladder)                                                                 |
| **📅 Last Accessed**    | December 31, 2026                                                                 |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification (Bladder tissue)                                     |
| **📐 Image Size**       | ❓ Not specified in the source record                                             |
| **📁 Data Format**      | PNG images                                                                        |
| **👥 Demographics**     | ❓ Not specified in the source record                                             |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                             |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 1,754                                 |
| **🏥 Imaging Modality** | Endoscopy                             |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of bladder.
- **Number of Classes**: Multiclass (4 tissue types)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2023.
- ✅ Carries diagnostic labels for bladder classification.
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
@article{lazo2023semi,
title={Semi-supervised Bladder Tissue Classification in Multi-Domain Endoscopic Images},
author={Lazo, Jorge F and Rosa, Benoit and Catellani, Michele and Fontana, Matteo and Mistretta, Francesco A and Musi, Gennaro and de Cobelli, Ottavio and de Mathelin, Michel and De Momi, Elena},
journal={IEEE Transactions on Biomedical Engineering},
year={2023},
publisher={IEEE}
}
```

---
