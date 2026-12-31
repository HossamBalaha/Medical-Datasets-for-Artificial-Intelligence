### 👁️ MMAC 2023: Myopic Maculopathy Analysis Challenge

**Study**: MICCAI MMAC 2023 Challenge Organizers. (2023). Myopic Maculopathy Analysis Challenge 2023.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                  |
|-------------------------|--------------------------------------------------------------------------|
| **📛 Title**            | MMAC 2023: Myopic Maculopathy Analysis Challenge                         |
| **🔗 Source**           | https://codalab.lisn.upsaclay.fr/competitions/12441                      |
| **👁️ Target Organ**     | Retina / Fundus                                                          |
| **📅 Last Accessed**    | November 23, 2026                                                        |
| **🎯 Supported Tasks**  | 🏷️ Classification, 🎭 Segmentation, 📊 Regression (Spherical Equivalent) |
| **📐 Image Size**       | Variable (Fundus images)                                                 |
| **📁 Data Format**      | Images + Annotation masks + Metadata                                     |
| **👥 Demographics**     | ❌ Not explicitly detailed                                               |
| **🔄 Train/Test Split** | ✅ Yes (Official challenge splits provided)                              |

#### 📊 Dataset Composition

| Category                | Details                                                          |
|-------------------------|------------------------------------------------------------------|
| **🖼️ Total Images**     | Large-scale fundus image collection (exact count varies by task) |
| **🏥 Imaging Modality** | Color fundus photography                                         |
| **📦 Total Size**       | Available via challenge download                                 |
| **🏥 Source**           | MICCAI 2023 Challenge                                            |

#### 🏷️ Task Details

- **Task 1: Classification**: 5 categories of myopic maculopathy severity (no macular lesions, tessellated fundus,
  diffuse chorioretinal atrophy, patchy chorioretinal atrophy, macular atrophy).
- **Task 2: Segmentation**: Segmentation of 3 "Plus" lesions (lacquer cracks, choroidal neovascularization, Fuchs spot).
- **Task 3: Regression**: Prediction of spherical equivalent to assess myopia risk.

#### 💡 Usage Notes

- ✅ First dataset to comprehensively cover classification, segmentation, and spherical equivalent prediction for myopic
  maculopathy.
- ✅ Provides a rigorous benchmark for automated analysis of high myopia complications.
- ✅ Official train/test splits ensure fair comparison with state-of-the-art challenge submissions.
- 📚 Required to cite the challenge overview paper and relevant MICCAI 2023 proceedings.
- 🔐 Distributed under challenge-specific terms; verify usage rights for non-competition research.

#### ⚠️ Usage Considerations

| Aspect                       | Recommendation                                                                                                  |
|------------------------------|-----------------------------------------------------------------------------------------------------------------|
| **🔍 Multi-Task Complexity** | Models may need multi-head architectures to handle classification, segmentation, and regression simultaneously. |
| **🧪 Clinical Relevance**    | Accurate spherical equivalent prediction is critical for assessing progression risk.                            |
| **🔐 Licensing**             | Ensure compliance with the challenge's data usage agreement for post-challenge research.                        |

#### 💡 Suggested Preprocessing Pipeline

1. **Task-specific loading**: Isolate data relevant to the chosen task (e.g., masks for segmentation, metadata for
   regression).
2. **Standardize input**: Resize fundus images to a fixed resolution (e.g., 512×512) while preserving aspect ratio.
3. **Intensity normalization**: Apply fundus-specific preprocessing (e.g., illumination correction, contrast
   enhancement).
4. **Augmentation **(training only): Incorporate rotation, flipping, and color jittering to improve generalization.
5. **Stratified evaluation**: Report task-specific metrics (e.g., Quadratic Weighted Kappa for classification, Dice/IoU
   for segmentation, MAE for regression).

#### 📚 Citation

If you use this dataset, please cite the challenge overview paper (to be updated with final publication details):

```bibtex
@inproceedings{mmac2023challenge,
    title = {Myopic Maculopathy Analysis Challenge 2023 (MMAC 2023)},
    author = {MMAC Challenge Organizers},
    booktitle = {MICCAI 2023 Workshop},
    year = {2023}
}
```

---
