### 🩺 EndoMapper

**Study**: Azagra, et al. (2022). EndoMapper dataset of complete calibrated endoscopic procedures. arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                 |
|-------------------------|---------------------------------------------------------|
| **📛 Title**            | EndoMapper                                              |
| **🔗 Source**           | https://www.synapse.org/Synapse:syn26707219/wiki/615178 |
| **🩺 Target Organ**     | Gastrointestinal (3D reconstruction, VSLAM)             |
| **📅 Last Accessed**    | December 31, 2026                                       |
| **🎯 Supported Tasks**  | 🔍 3D Reconstruction (Endoscopic SLAM)                  |
| **📐 Image Size**       | ❓ Not specified in the source record                   |
| **📁 Data Format**      | Video files (MP4/MOV)                                   |
| **👥 Demographics**     | ❓ Not specified in the source record                   |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                   |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 59 videos ( ~15h)                     |
| **🏥 Imaging Modality** | Endoscopy                             |
| **🔐 License**          | ❓ Not specified in the source record |

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2022.
- ✅ Carries diagnostic labels for 3d reconstruction, vslam classification.
- 🔐 License: ❓ Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect               | Recommendation                                                                                                                                                                      |
|----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Task Fit**         | Confirm the task's evaluation protocol against the publisher's definition before comparing results with published baselines.                                                        |
| **Split Discipline** | Follow the publisher's official train/validation/test split when one ships with the data; for challenge collections, keep the held-out set untouched for leaderboard comparability. |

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
@misc{azagra2022endomapper,
title={EndoMapper dataset of complete calibrated endoscopy procedures},
author={Pablo Azagra and Carlos Sostres and Ángel Ferrandez and Luis Riazuelo and Clara Tomasini and Oscar León Barbed and Javier Morlana and David Recasens and Victor M. Batlle and Juan J. Gómez-Rodríguez and Richard Elvira and Julia López and Cristina Oriol and Javier Civera and Juan D. Tardós and Ana Cristina Murillo and Angel Lanas and José M. M. Montiel},
year={2022},
eprint={2204.14240},
archivePrefix={arXiv},
primaryClass={cs.CV}
}
```

---
