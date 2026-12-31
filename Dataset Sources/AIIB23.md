### 🫁 AIIB23

**Study**: Nan, et al. (2023). Fuzzy Attention Neural Network to Tackle Discontinuity in Airway Segmentation. IEEE
Transactions on Neural Networks and Learning Systems.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                             |
|-------------------------|-----------------------------------------------------|
| **📛 Title**            | AIIB23                                              |
| **🔗 Source**           | https://codalab.lisn.upsaclay.fr/competitions/13238 |
| **🫁 Target Organ**     | Lungs (Trachea of the lung)                         |
| **📅 Last Accessed**    | December 31, 2026                                   |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Airways)                           |
| **📐 Image Size**       | ❓ Not specified in the source record               |
| **📁 Data Format**      | NIfTI compressed volumes (.nii.gz)                  |
| **👥 Demographics**     | ❓ Not specified in the source record               |
| **🔄 Train/Test Split** | ✅ Yes (120 training / 52 validation)               |

| Category                | Details                                      |
|-------------------------|----------------------------------------------|
| **🖼️ Total Images**     | 172 CT volumes (120 training, 52 validation) |
| **🏥 Imaging Modality** | Computed Tomography (CT)                     |
| **🔐 License**          | ❓ Not specified in the source record        |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of trachea of the lung.
- **Target Structures**: 1 label(s) in the source record (Trachea of the lung)

#### 💡 Usage Notes

- 📅 The source record dates the collection to May 2023.
- ✅ Carries voxel-level annotations for trachea of the lung, assembled for segmentation research.
- 🔐 License: ❓ Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect                | Recommendation                                                                                                                                                                      |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Sparse Foreground** | A single target structure makes the mask sparse; track Dice alongside boundary or Hausdorff metrics, and consider boundary-weighted or topology-aware losses.                       |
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
@ARTICLE{10129972,
author={Nan, Yang and Ser, Javier Del and Tang, Zeyu and Tang, Peng and Xing, Xiaodan and Fang, Yingying and Herrera, Francisco and Pedrycz, Witold and Walsh, Simon and Yang, Guang},
journal={IEEE Transactions on Neural Networks and Learning Systems},
title={Fuzzy Attention Neural Network to Tackle Discontinuity in Airway Segmentation},
year={2023},
volume={},
number={},
pages={1-14},
doi={10.1109/TNNLS.2023.3269223}}

@article{LI2022106241,
title = {Human treelike tubular structure segmentation: A comprehensive review and future perspectives},
journal = {Computers in Biology and Medicine},
volume = {151},
pages = {106241},
year = {2022},
issn = {0010-4825},
doi = {https://doi.org/10.1016/j.compbiomed.2022.106241},
url = {https://www.sciencedirect.com/science/article/pii/S0010482522009490},
author = {Hao Li and Zeyu Tang and Yang Nan and Guang Yang},
keywords = {Treelike tubular structure, Medical imaging, Segmentation, Review, Airways, Blood vessels},
abstract = {Various structures in human physiology follow a treelike morphology, which often expresses complexity at very fine scales. Examples of such structures are intrathoracic airways, retinal blood vessels, and hepatic blood vessels. Large collections of 2D and 3D images have been made available by medical imaging modalities such as magnetic resonance imaging (MRI), computed tomography (CT), Optical coherence tomography (OCT) and ultrasound in which the spatial arrangement can be observed. Segmentation of these structures in medical imaging is of great importance since the analysis of the structure provides insights into disease diagnosis, treatment planning, and prognosis. Manually labelling extensive data by radiologists is often time-consuming and error-prone. As a result, automated or semi-automated computational models have become a popular research field of medical imaging in the past two decades, and many have been developed to date. In this survey, we aim to provide a comprehensive review of currently publicly available datasets, segmentation algorithms, and evaluation metrics. In addition, current challenges and future research directions are discussed.}
```

---
