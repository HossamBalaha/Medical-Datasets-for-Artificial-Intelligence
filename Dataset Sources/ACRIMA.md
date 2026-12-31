### 👁️ ACRIMA

**Study**: Ovreiu, et al. (2021). Deep learning \& digital fundus images: Glaucoma detection using DenseNet. 2021 13th
international conference on electronics, computers and artificial intelligence (ECAI).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                     |
|-------------------------|---------------------------------------------|
| **📛 Title**            | ACRIMA                                      |
| **🔗 Source**           | https://figshare.com/s/c2d31f850af14c5b5232 |
| **👁️ Target Organ**     | Eye (Eye)                                   |
| **📅 Last Accessed**    | December 31, 2026                           |
| **🎯 Supported Tasks**  | 🏷️ Binary Classification                    |
| **📐 Image Size**       | ❓ Not specified in the source record       |
| **📁 Data Format**      | ❓ Not specified in the source record       |
| **👥 Demographics**     | ❓ Not specified in the source record       |
| **🔄 Train/Test Split** | ❓ Not specified in the source record       |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 705                                   |
| **🏥 Imaging Modality** | Fundus photography                    |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of eye.
- **Number of Classes**: Binary (glaucoma vs. normal)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2019.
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
@inproceedings{ovreiu2021deep,
title={Deep learning \& digital fundus images: Glaucoma detection using DenseNet},
author={Ovreiu, Silvia and Paraschiv, Elena-Anca and Ovreiu, Elena},
booktitle={2021 13th international conference on electronics, computers and artificial intelligence (ECAI)},
pages={1--4},
year={2021},
organization={IEEE}
}
```

---
