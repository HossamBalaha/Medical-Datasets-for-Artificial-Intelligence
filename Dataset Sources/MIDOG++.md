### 🔬 MIDOG++

**Study**: Aubreville, et al. (2023). A Comprehensive Multi-Domain Dataset for Mitotic Figure Detection on H&E-Stained
Slides. Medical Image Analysis.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                             |
|-------------------------|-----------------------------------------------------|
| **📛 Title**            | MIDOG++                                             |
| **🔗 Source**           | https://github.com/DeepMicroscopy/MIDOGpp/tree/main |
| **🧫 Target Organ**     | Cells                                               |
| **📅 Last Accessed**    | December 31, 2026                                   |
| **🎯 Supported Tasks**  | 📍 Detection (Mitotic figures)                      |
| **📐 Image Size**       | 128 × 128 pixels                                    |
| **📁 Data Format**      | ❓ Not specified in the source record               |
| **👥 Demographics**     | ❓ Not specified in the source record               |
| **🔄 Train/Test Split** | ❓ Not specified in the source record               |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 22,688                                |
| **🏥 Imaging Modality** | Histopathology                        |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Detection Task Details

- **Task Type**: Detection of the recorded targets.

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2023.
- ✅ Carries target annotations for cells, assembled for detection research.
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
@article{aubreville2023comprehensive,
title={A comprehensive multi-domain dataset for mitotic figure detection},
author={Aubreville, Marc and Wilm, Frauke and Stathonikos, Nikolas and Breininger, Katharina and Donovan, Taryn A and Jabari, Samir and Veta, Mitko and Ganz, Jonathan and Ammeling, Jonas and van Diest, Paul J and others},
journal={Scientific data},
volume={10},
number={1},
pages={484},
year={2023},
publisher={Nature Publishing Group UK London}
}
```

---
