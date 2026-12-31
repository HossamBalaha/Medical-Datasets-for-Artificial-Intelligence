### 🩺 LDPolypVideo

**Study**: Ma, et al. (2021). LDPolypVideo Benchmark: A Large-Scale Colonoscopy Video Dataset of Diverse Polyp
Appearances. arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                            |
|-------------------------|----------------------------------------------------|
| **📛 Title**            | LDPolypVideo                                       |
| **🔗 Source**           | https://github.com/dashishi/LDPolypVideo-Benchmark |
| **🩺 Target Organ**     | Gastrointestinal                                   |
| **📅 Last Accessed**    | December 31, 2026                                  |
| **🎯 Supported Tasks**  | 📍 Detection (Polyps in colonoscopy video)         |
| **📐 Image Size**       | ❓ Not specified in the source record              |
| **📁 Data Format**      | ❓ Not specified in the source record              |
| **👥 Demographics**     | ❓ Not specified in the source record              |
| **🔄 Train/Test Split** | ❓ Not specified in the source record              |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | ❓ Not specified in the source record |
| **🏥 Imaging Modality** | Colonoscopy video                     |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Detection Task Details

- **Task Type**: Detection of the recorded targets.

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2021.
- ✅ Carries target annotations for gastrointestinal, assembled for detection research.
- 🔐 License: ❓ Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect                     | Recommendation                                                                                                                                                                      |
|----------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Annotation Granularity** | Detection labels mark the lesion, not its extent; match the evaluation metric (box IoU versus mask Dice) to the annotation type before comparing methods.                           |
| **Split Discipline**       | Follow the publisher's official train/validation/test split when one ships with the data; for challenge collections, keep the held-out set untouched for leaderboard comparability. |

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
@inproceedings{ma2021ldpolypvideo,
title={LDPolypVideo benchmark: a large-scale colonoscopy video dataset of diverse polyps},
author={Ma, Yiting and Chen, Xuejin and Cheng, Kai and Li, Yang and Sun, Bin},
booktitle={Medical Image Computing and Computer Assisted Intervention--MICCAI 2021: 24th International Conference, Strasbourg, France, September 27--October 1, 2021, Proceedings, Part V 24},
pages={387--396},
year={2021},
organization={Springer}
}
```

---
