### 🩺 MHIST

**Study**: Wei, et al. (2021). A petri dish for histopathology image analysis. Artificial Intelligence in Medicine: 19th
International Conference on Artificial Intelligence in Medicine, AIME 2021, Virtual Event, June 15--18, 2021,
Proceedings.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                              |
|-------------------------|----------------------------------------------------------------------|
| **📛 Title**            | MHIST                                                                |
| **🔗 Source**           | https://bmirds.github.io/MHIST/                                      |
| **🩺 Target Organ**     | Colorectal (Colorectal)                                              |
| **📅 Last Accessed**    | December 31, 2026                                                    |
| **🎯 Supported Tasks**  | 🏷️ Binary Classification (Hyperplastic vs. sessile serrated adenoma) |
| **📐 Image Size**       | ❓ Not specified in the source record                                |
| **📁 Data Format**      | ❓ Not specified in the source record                                |
| **👥 Demographics**     | ❓ Not specified in the source record                                |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 3,152                                 |
| **🏥 Imaging Modality** | Histopathology                        |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of colorectal.
- **Number of Classes**: Binary (2 polyp classes)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2021.
- ✅ Carries diagnostic labels for colorectal classification.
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
@inproceedings{wei2021petri,
title={A petri dish for histopathology image analysis},
author={Wei, Jerry and Suriawinata, Arief and Ren, Bing and Liu, Xiaoying and Lisovsky, Mikhail and Vaickus, Louis and Brown, Charles and Baker, Michael and Tomita, Naofumi and Torresani, Lorenzo and others},
booktitle={Artificial Intelligence in Medicine: 19th International Conference on Artificial Intelligence in Medicine, AIME 2021, Virtual Event, June 15--18, 2021, Proceedings},
pages={11--24},
year={2021},
organization={Springer}
}
```

---
