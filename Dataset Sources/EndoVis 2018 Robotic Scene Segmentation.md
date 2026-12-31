### 🩺 EndoVis 2018 Robotic Scene Segmentation

**Study**: Allan, et al. (2020). 2018 Robotic Scene Segmentation Challenge Sub-Challenge: Semantic Laparoscopic Scene
Segmentation. arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                   |
|-------------------------|---------------------------------------------------------------------------|
| **📛 Title**            | EndoVis 2018 Robotic Scene Segmentation                                   |
| **🔗 Source**           | https://endovissub2018-roboticscenesegmentation.grand-challenge.org/Home/ |
| **🩺 Target Organ**     | Gastrointestinal (abdomen)                                                |
| **📅 Last Accessed**    | December 31, 2026                                                         |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Surgical scene)                                          |
| **📐 Image Size**       | 1280 × 1024 pixels                                                        |
| **📁 Data Format**      | PNG images, JSON records, and Text records                                |
| **👥 Demographics**     | ❓ Not specified in the source record                                     |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                     |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 7,274                                 |
| **🏥 Imaging Modality** | Endoscopy                             |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of abdomen.
- **Target Structures**: 11 label(s) in the source record (abdomen)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2020.
- ✅ Carries voxel-level annotations for abdomen, assembled for segmentation research.
- 🔐 License: ❓ Not specified in the source record.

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
@misc{allan20202018roboticscenesegmentation,
title={2018 Robotic Scene Segmentation Challenge},
author={Max Allan and Satoshi Kondo and Sebastian Bodenstedt and Stefan Leger and Rahim Kadkhodamohammadi and Imanol Luengo and Felix Fuentes and Evangello Flouty and Ahmed Mohammed and Marius Pedersen and Avinash Kori and Varghese Alex and Ganapathy Krishnamurthi and David Rauber and Robert Mendel and Christoph Palm and Sophia Bano and Guinther Saibro and Chi-Sheng Shih and Hsun-An Chiang and Juntang Zhuang and Junlin Yang and Vladimir Iglovikov and Anton Dobrenkii and Madhu Reddiboina and Anubhav Reddy and Xingtong Liu and Cong Gao and Mathias Unberath and Myeonghyeon Kim and Chanho Kim and Chaewon Kim and Hyejin Kim and Gyeongmin Lee and Ihsan Ullah and Miguel Luna and Sang Hyun Park and Mahdi Azizian and Danail Stoyanov and Lena Maier-Hein and Stefanie Speidel},
year={2020},
eprint={2001.11190},
archivePrefix={arXiv},
primaryClass={cs.CV},
url={https://arxiv.org/abs/2001.11190},
}
```

---
