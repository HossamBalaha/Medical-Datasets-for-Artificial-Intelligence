### 🩺 Cholec80

**Study**: Twinanda, et al. (2016). EndoNet: A Deep Architecture for Recognition of Tools and Phases in Minimally
Invasive Surgery. Medical Image Analysis and Computer-Assisted Intervention (MICCAI).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                            |
|-------------------------|--------------------------------------------------------------------|
| **📛 Title**            | Cholec80                                                           |
| **🔗 Source**           | https://github.com/CAMMA-public/TF-Cholec80                        |
| **🩺 Target Organ**     | Gastrointestinal (Gallbladder)                                     |
| **📅 Last Accessed**    | December 31, 2026                                                  |
| **🎯 Supported Tasks**  | 🎬 Surgical Phase Recognition, 📍 Detection (Surgical instruments) |
| **📐 Image Size**       | ❓ Not specified in the source record                              |
| **📁 Data Format**      | ❓ Not specified in the source record                              |
| **👥 Demographics**     | ❓ Not specified in the source record                              |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                              |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 370,168                               |
| **🏥 Imaging Modality** | Endoscopy                             |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Detection Task Details

- **Task Type**: Detection of the recorded targets.

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2016.
- ✅ Carries target annotations for gallbladder, assembled for detection research.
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
@article{endonet,
author = {Andru Twinanda, Sherif Shehata, Didier Mutter, Jacques Marescaux, Michel De Mathelin, Nicolas Padoy},
year = {2016},
month = {02},
title = {EndoNet: A Deep Architecture for Recognition Tasks on Laparoscopic Videos},
volume = {36},
journal = {IEEE Transactions on Medical Imaging},
doi = {10.1109/TMI.2016.2593957}
}

@inproceedings{yu2019surgicalphase,
title = {Learning from a tiny dataset of manual annotations: a teacher/student approach for surgical phase recognition},
author = {Tong Yu, Didier Mutter, Jacques Marescaux, Nicolas Padoy},
booktitle = {International Conference on Information Processing in Computer-Assisted Interventions},
year = {2019}
}
```

---
