### 🧠 PitVis

**Study**: Speidel, et al. (2023). Endoscopic Vision Challenge 2023 — Pituitary Surgery Phase Recognition. MICCAI
Endoscopic Vision Challenge.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                           |
|-------------------------|---------------------------------------------------|
| **📛 Title**            | PitVis                                            |
| **🔗 Source**           | https://opencas.dkfz.de/endovis/challenges/2023/  |
| **🧠 Target Organ**     | Brain                                             |
| **📅 Last Accessed**    | December 31, 2026                                 |
| **🎯 Supported Tasks**  | 🎬 Surgical Phase Recognition (Pituitary surgery) |
| **📐 Image Size**       | 720 × 1280 pixels                                 |
| **📁 Data Format**      | ❓ Not specified in the source record             |
| **👥 Demographics**     | ❓ Not specified in the source record             |
| **🔄 Train/Test Split** | ❓ Not specified in the source record             |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 120,024                               |
| **🏥 Imaging Modality** | Endoscopy                             |
| **🔐 License**          | ❓ Not specified in the source record |

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2023.
- ✅ Carries diagnostic labels for brain classification.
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
@misc{stefanie_speidel_2023_8315050,
author       = {Stefanie Speidel and
Lena Maier-Hein and
Danail Stoyanov and
Sebastian Bodenstedt and
Annika Reinke and
Sophia Bano and
Alexander Jenke and
Martin Wagner and
Marie Daum and
Ala Tabibian and
Adrito Das and
Yitong Zhang and
Francisco Vasconcelos and
Dimitris Psychogyios and
Danyal Z. Khan and
Hani J. Marcus and
Aneeq Zia and
Xi Liu and
Kiran Bhattacharyya and
Ziheng Wang and
Max Berniker and
Conor Perreault and
Anthony Jarc and
Anand Malpani and
Kimberly Glock and
Haozheng Xu and
Chi Xu and
Baoru Huang and
Stamatia Giannarou},
title        = {Endoscopic Vision Challenge 2023},
month        = sep,
year         = 2023,
publisher    = {Zenodo},
doi          = {10.5281/zenodo.8315050},
url          = {https://doi.org/10.5281/zenodo.8315050}
}
```

---
