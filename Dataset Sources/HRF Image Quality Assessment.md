### 👁️ HRF Image Quality Assessment

**Study**: Köhler, et al. (2013). Automatic No-Reference Quality Assessment for Retinal Fundus Images Using Wavelet
Features. International Conference on Computer Vision Theory and Applications (VISAPP).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                             |
|-------------------------|-----------------------------------------------------|
| **📛 Title**            | HRF Image Quality Assessment                        |
| **🔗 Source**           | https://www5.cs.fau.de/research/data/fundus-images/ |
| **👁️ Target Organ**     | Eye (Eye)                                           |
| **📅 Last Accessed**    | December 31, 2026                                   |
| **🎯 Supported Tasks**  | 🏷️ Binary Classification (Image quality)            |
| **📐 Image Size**       | ❓ Not specified in the source record               |
| **📁 Data Format**      | JPEG images                                         |
| **👥 Demographics**     | ❓ Not specified in the source record               |
| **🔄 Train/Test Split** | ❓ Not specified in the source record               |

| Category                | Details                                   |
|-------------------------|-------------------------------------------|
| **🖼️ Total Images**     | 36 fundus images (18 paired acquisitions) |
| **🏥 Imaging Modality** | Fundus photography                        |
| **🔐 License**          | ❓ Not specified in the source record     |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of eye.
- **Number of Classes**: Binary (good vs. poor quality)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2013.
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
@inproceedings{kohler2013automatic,
title={Automatic no-reference quality assessment for retinal fundus images using vessel segmentation},
author={K{\"o}hler, Thomas and Budai, Attila and Kraus, Martin F and Odstr{\v{c}}ilik, Jan and Michelson, Georg and Hornegger, Joachim},
booktitle={Proceedings of the 26th IEEE international symposium on computer-based medical systems},
pages={95--100},
year={2013},
organization={IEEE}
}
```

---
