### 🩺 EndoSLAM

**Study**: Ozyoruk, et al. (2020). EndoSLAM Dataset and an Unsupervised Monocular Visual SLAM Benchmark for Endoscopic
Navigation. arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                      |
|-------------------------|----------------------------------------------|
| **📛 Title**            | EndoSLAM                                     |
| **🔗 Source**           | https://github.com/CapsuleEndoscope/EndoSLAM |
| **🩺 Target Organ**     | Gastrointestinal                             |
| **📅 Last Accessed**    | December 31, 2026                            |
| **🎯 Supported Tasks**  | 🔍 Depth Estimation (Endoscopic SLAM)        |
| **📐 Image Size**       | ❓ Not specified in the source record        |
| **📁 Data Format**      | ❓ Not specified in the source record        |
| **👥 Demographics**     | ❓ Not specified in the source record        |
| **🔄 Train/Test Split** | ❓ Not specified in the source record        |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | ❓ Not specified in the source record |
| **🏥 Imaging Modality** | ❓ Not specified in the source record |
| **🔐 License**          | ❓ Not specified in the source record |

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2020.
- ✅ Carries diagnostic labels for gastrointestinal classification.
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
@misc{ozyoruk2020endoslam,
title={EndoSLAM Dataset and An Unsupervised Monocular Visual Odometry and Depth Estimation Approach for Endoscopic Videos: Endo-SfMLearner},
author={Kutsev Bengisu Ozyoruk and Guliz Irem Gokceler and Gulfize Coskun and Kagan Incetan and Yasin Almalioglu and Faisal Mahmood and Eva Curto and Luis Perdigoto and Marina Oliveira and Hasan Sahin and Helder Araujo and Henrique Alexandrino and Nicholas J. Durr and Hunter B. Gilbert and Mehmet Turan},
year={2020},
eprint={2006.16670},
archivePrefix={arXiv},
primaryClass={cs.CV}
}
```

---
