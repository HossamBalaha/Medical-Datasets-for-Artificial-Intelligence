### 🩺 LIMUC

**Study**: Polat, et al. (2022). Improving the Computer-Aided Estimation of Ulcerative Colitis Severity from Endoscopy
Videos Using a Deep Learning Approach Based on Mayo Score. Journal of Digital Imaging.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                          |
|-------------------------|------------------------------------------------------------------|
| **📛 Title**            | LIMUC                                                            |
| **🔗 Source**           | https://github.com/GorkemP/labeled-images-for-ulcerative-colitis |
| **🩺 Target Organ**     | Gastrointestinal (colon)                                         |
| **📅 Last Accessed**    | December 31, 2026                                                |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification (Ulcerative colitis severity)       |
| **📐 Image Size**       | ❓ Not specified in the source record                            |
| **📁 Data Format**      | ❓ Not specified in the source record                            |
| **👥 Demographics**     | ❓ Not specified in the source record                            |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                            |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 11,276                                |
| **🏥 Imaging Modality** | Endoscopy                             |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of colon.
- **Number of Classes**: Multiclass (4 Mayo severity levels)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2022.
- ✅ Carries diagnostic labels for colon classification.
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
@article{polat2022improving,
title={Improving the computer-aided estimation of ulcerative colitis severity according to mayo endoscopic score by using regression-based deep learning},
author={Polat, Gorkem and Kani, Haluk Tarik and Ergenc, Ilkay and Ozen Alahdab, Yesim and Temizel, Alptekin and Atug, Ozlen},
journal={Inflammatory Bowel Diseases},
pages={izac226},
year={2022},
publisher={Oxford University Press US}
}
```

---
