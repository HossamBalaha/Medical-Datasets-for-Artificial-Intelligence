### 🫁 COVID-QU-Ex

**Study**: Rahman, et al. (2021). Exploring the effect of image enhancement techniques on COVID-19 detection using chest
X-ray images. Computers in biology and medicine.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                   |
|-------------------------|-----------------------------------------------------------|
| **📛 Title**            | COVID-QU-Ex                                               |
| **🔗 Source**           | https://www.kaggle.com/datasets/anasmohammedtahir/covidqu |
| **🫁 Target Organ**     | Respiratory System (Lungs / Chest)                        |
| **📅 Last Accessed**    | December 18, 2026                                         |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Lungs)                                   |
| **📐 Image Size**       | ❓ Not specified in the source record                     |
| **📁 Data Format**      | ❓ Not specified in the source record                     |
| **👥 Demographics**     | ❓ Not specified in the source record                     |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                     |

#### 📊 Dataset Composition

| Category                | Details                 |
|-------------------------|-------------------------|
| **🖼️ Total Images**     | 5826                    |
| **🏥 Imaging Modality** | Chest Radiography (CXR) |
| **🔐 License**          | CC BY-SA 4.0            |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of lungs.
- **Target Structures**: 2 label(s) in the source record (Lungs).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for lungs, built for segmentation research.
- 📅 The source record dates the collection to 2021.
- 🔐 License: CC BY-SA 4.0.

#### ⚠️ Usage Considerations

| Aspect                | Recommendation                                                                                                                                                                      |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Structure Balance** | The target structures differ in size and prevalence; report per-structure Dice and surface distances, not only the case-level mean.                                                 |
| **Split Discipline**  | Follow the publisher's official train/validation/test split when one ships with the data; for challenge collections, keep the held-out set untouched for leaderboard comparability. |

#### 💡 Suggested Preprocessing Pipeline

1. **Preserve the Metadata**: Load the images with the publisher's reference reader and keep the original spacing,
   orientation, and label definitions.
2. **Normalize per Modality**: Apply the modality's standard intensity scheme (windowing for CT, per-volume z-scoring
   for MRI, stain normalization for histology).
3. **Resample and Patch**: Resample to the model's working resolution, pad or crop to a coherent patch grid, and keep
   the original resolution for final metric computation.
4. **Validate the Labels**: Reconcile the label set against the source record before training; unexpected label values
   usually indicate a silent reader or encoding mismatch.

#### 📚 Citation

```bibtex
@article{tahir2021covid,
title={COVID-19 infection localization and severity grading from chest X-ray images},
author={Tahir, Anas M and Chowdhury, Muhammad EH and Khandakar, Amith and Rahman, Tawsifur and Qiblawey, Yazan and Khurshid, Uzair and Kiranyaz, Serkan and Ibtehaz, Nabil and Rahman, M Sohel and Al-Maadeed, Somaya and others},
journal={Computers in Biology and Medicine},
volume={139},
pages={105002},
year={2021}
}
article{rahman2021exploring,
title={Exploring the effect of image enhancement techniques on COVID-19 detection using chest X-ray images},
author={Rahman, Tawsifur and Khandakar, Amith and Qiblawey, Yazan and Tahir, Anas and Kiranyaz, Serkan and Kashem, Saad Bin Abul and Islam, Mohammad Tariqul and Al Maadeed, Somaya and Zughaier, Susu M and Khan, Muhammad Salman and others},
journal={Computers in biology and medicine},
volume={132},
pages={104319},
year={2021},
publisher={Elsevier}
}
```

---
