### 👁️ Retinal OCT-C8

**Study**: Subramanian, et al. (2022). Classification of Retinal OCT Images Using Deep Learning. 2022 International
Conference on Computer Communication and Informatics (ICCCI).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                      |
|-------------------------|--------------------------------------------------------------|
| **📛 Title**            | Retinal OCT-C8                                               |
| **🔗 Source**           | https://www.kaggle.com/datasets/obulisainaren/retinal-oct-c8 |
| **👁️ Target Organ**     | Retina (Tissue)                                              |
| **📅 Last Accessed**    | December 31, 2026                                            |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification (OCT pathologies)               |
| **📐 Image Size**       | ❓ Not specified in the source record                        |
| **📁 Data Format**      | JPEG images                                                  |
| **👥 Demographics**     | ❓ Not specified in the source record                        |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                        |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 24,000                                |
| **🏥 Imaging Modality** | Optical Coherence Tomography (OCT)    |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of tissue.
- **Number of Classes**: Multiclass (8 OCT pathology categories)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2022.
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
@INPROCEEDINGS{9740985,
author={Subramanian, Malliga and Shanmugavadivel, Kogilavani and Naren, Obuli Sai and Premkumar, K and Rankish, K},
booktitle={2022 International Conference on Computer Communication and Informatics (ICCCI)},
title={Classification of Retinal OCT Images Using Deep Learning},
year={2022},
volume={},
number={},
pages={1-7},
doi={10.1109/ICCCI54379.2022.9740985}}
```

---
