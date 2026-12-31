### 🩺 SARAS-ESAD

**Study**: Bawa, et al. (2021). The SARAS Endoscopic Surgeon Adverse Events Dataset (SARAS-ESAD). arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                        |
|-------------------------|------------------------------------------------|
| **📛 Title**            | SARAS-ESAD                                     |
| **🔗 Source**           | https://saras-esad.grand-challenge.org         |
| **🩺 Target Organ**     | Gastrointestinal                               |
| **📅 Last Accessed**    | December 31, 2026                              |
| **🎯 Supported Tasks**  | 🎬 Surgical Phase Recognition (Adverse events) |
| **📐 Image Size**       | ❓ Not specified in the source record          |
| **📁 Data Format**      | JPEG images                                    |
| **👥 Demographics**     | ❓ Not specified in the source record          |
| **🔄 Train/Test Split** | ❓ Not specified in the source record          |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 33,398                                |
| **🏥 Imaging Modality** | Endoscopy                             |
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
@misc{bawa2021saras,
title={The SARAS Endoscopic Surgeon Action Detection (ESAD) dataset: Challenges and methods},
author={Vivek Singh Bawa and Gurkirt Singh and Francis KapingA and Inna Skarga-Bandurova and Elettra Oleari and Alice Leporini and Carmela Landolfo and Pengfei Zhao and Xi Xiang and Gongning Luo and Kuanquan Wang and Liangzhi Li and Bowen Wang and Shang Zhao and Li Li and Armando Stabile and Francesco Setti and Riccardo Muradore and Fabio Cuzzolin},
year={2021},
eprint={2104.03178},
archivePrefix={arXiv},
primaryClass={cs.CV}
}
```

---
