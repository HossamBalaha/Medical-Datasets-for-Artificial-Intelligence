### 🦴 Lumbosacral Spine MRI

**Study**: Liu, et al. (2024). An Open-Access Lumbosacral Spine MRI Dataset. Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                             |
|-------------------------|-----------------------------------------------------|
| **📛 Title**            | Lumbosacral Spine MRI                               |
| **🔗 Source**           | https://www.nature.com/articles/s41597-024-03919-4  |
| **🦴 Target Organ**     | Bone (Spinal Cord)                                  |
| **📅 Last Accessed**    | December 31, 2026                                   |
| **🎯 Supported Tasks**  | 📍 Detection (Spinal structures)                    |
| **📐 Image Size**       | Variable (min 240 × 240 to max 288 × 288 pixels)    |
| **📁 Data Format**      | JSON records and NIfTI compressed volumes (.nii.gz) |
| **👥 Demographics**     | ❓ Not specified in the source record               |
| **🔄 Train/Test Split** | ❓ Not specified in the source record               |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 14                                    |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI)      |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Detection Task Details

- **Task Type**: Detection of the recorded targets.

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2024.
- ✅ Carries target annotations for spinal cord, assembled for detection research.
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
@article{liu2024open,
title={An open-access lumbosacral spine MRI dataset with enhanced spinal nerve root structure resolution},
author={Liu, Jionghui and Zhang, Wenqi and Zhou, Yuxing and Xu, Linhao and Chu, Ying-Hua and Jia, Fumin},
journal={Scientific Data},
volume={11},
number={1},
pages={1131},
year={2024},
publisher={Nature Publishing Group UK London}
}
```

---
