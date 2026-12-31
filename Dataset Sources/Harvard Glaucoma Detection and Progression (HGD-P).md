### 👁️ Harvard Glaucoma Detection and Progression (HGD-P)

**Study**: Luo, et al. (2023). Harvard glaucoma detection and progression: A multimodal multitask dataset and
generalization-reinforced semi-supervised learning. Proceedings of the IEEE/CVF International Conference on Computer
Vision.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                |
|-------------------------|--------------------------------------------------------|
| **📛 Title**            | Harvard Glaucoma Detection and Progression (HGD-P)     |
| **🔗 Source**           | https://ophai.hms.harvard.edu/datasets/harvard-gdp1000 |
| **👁️ Target Organ**     | Eye (Fundus)                                           |
| **📅 Last Accessed**    | December 31, 2026                                      |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification (Glaucoma staging)        |
| **📐 Image Size**       | Variable (min 227 × 240 to max 240 × 240 pixels)       |
| **📁 Data Format**      | ❓ Not specified in the source record                  |
| **👥 Demographics**     | ❓ Not specified in the source record                  |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                  |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 1,544                                 |
| **🏥 Imaging Modality** | Fundus photography                    |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of fundus.
- **Number of Classes**: Ordinal (3 glaucoma stages)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2023.
- ✅ Carries diagnostic labels for fundus classification.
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
@inproceedings{luo2023harvard,
title={Harvard glaucoma detection and progression: A multimodal multitask dataset and generalization-reinforced semi-supervised learning},
author={Luo, Yan and Shi, Min and Tian, Yu and Elze, Tobias and Wang, Mengyu},
booktitle={Proceedings of the IEEE/CVF International Conference on Computer Vision},
pages={20471--20482},
year={2023}
}
```

---
