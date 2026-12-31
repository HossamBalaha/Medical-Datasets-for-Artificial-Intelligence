### 👁️ AIROGS

**Study**: de Vente, et al. (2024). AIROGS: Artificial Intelligence for Robust Glaucoma Screening Challenge. IEEE
Transactions on Medical Imaging.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                |
|-------------------------|--------------------------------------------------------|
| **📛 Title**            | AIROGS                                                 |
| **🔗 Source**           | https://airogs.grand-challenge.org/data-and-challenge/ |
| **👁️ Target Organ**     | Eye (Eye)                                              |
| **📅 Last Accessed**    | December 31, 2026                                      |
| **🎯 Supported Tasks**  | 🏷️ Binary Classification                               |
| **📐 Image Size**       | ❓ Not specified in the source record                  |
| **📁 Data Format**      | JPEG images                                            |
| **👥 Demographics**     | ❓ Not specified in the source record                  |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                  |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 101,442                               |
| **🏥 Imaging Modality** | Fundus photography                    |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of eye.
- **Number of Classes**: Binary (glaucomatous optic neuropathy vs. normal)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2023.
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
@ARTICLE{10253652,
author={de Vente, Coen and Vermeer, Koenraad A. and Jaccard, Nicolas and Wang, He and Sun, Hongyi and Khader, Firas and Truhn, Daniel and Aimyshev, Temirgali and Zhanibekuly, Yerkebulan and Le, Tien-Dung and Galdran, Adrian and Ballester, Miguel Ángel González and Carneiro, Gustavo and Devika, R. G. and Sethumadhavan, Hrishikesh Panikkasseril and Puthussery, Densen and Liu, Hong and Yang, Zekang and Kondo, Satoshi and Kasai, Satoshi and Wang, Edward and Durvasula, Ashritha and Heras, Jónathan and Zapata, Miguel Ángel and Araújo, Teresa and Aresta, Guilherme and Bogunović, Hrvoje and Arikan, Mustafa and Lee, Yeong Chan and Cho, Hyun Bin and Choi, Yoon Ho and Qayyum, Abdul and Razzak, Imran and van Ginneken, Bram and Lemij, Hans G. and Sánchez, Clara I.},
journal={IEEE Transactions on Medical Imaging},
title={AIROGS: Artificial Intelligence for Robust Glaucoma Screening Challenge},
year={2024},
volume={43},
number={1},
pages={542-557},
keywords={Glaucoma;Artificial intelligence;Training;Robustness;Visualization;Image color analysis;Cameras;Color fundus photography;glaucoma screening;out-of-distribution detection;retina;robustness},
doi={10.1109/TMI.2023.3313786}}
```

---
