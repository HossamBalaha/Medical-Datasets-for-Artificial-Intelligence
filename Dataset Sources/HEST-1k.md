### 🔬 HEST-1k

**Study**: Jaume, et al. (2024). HEST-1k: A Dataset for Spatial Transcriptomics and Histology Image Analysis. arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                      |
|-------------------------|--------------------------------------------------------------|
| **📛 Title**            | HEST-1k                                                      |
| **🔗 Source**           | https://github.com/mahmoodlab/hest                           |
| **🧫 Target Organ**     | Cells                                                        |
| **📅 Last Accessed**    | December 31, 2026                                            |
| **🎯 Supported Tasks**  | 🔄 Multimodal Fusion (Spatial transcriptomics and histology) |
| **📐 Image Size**       | ❓ Not specified in the source record                        |
| **📁 Data Format**      | JSON records                                                 |
| **👥 Demographics**     | ❓ Not specified in the source record                        |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                        |

| Category                | Details                                     |
|-------------------------|---------------------------------------------|
| **🖼️ Total Images**     | ❓ Not specified in the source record       |
| **🏥 Imaging Modality** | Histopathology with spatial transcriptomics |
| **🔐 License**          | ❓ Not specified in the source record       |

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2024.
- ✅ Carries diagnostic labels for cells classification.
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
@article{jaume2024hest,
title={Hest-1k: A dataset for spatial transcriptomics and histology image analysis},
author={Jaume, Guillaume and Doucet, Paul and Song, Andrew H and Lu, Ming Y and Almagro-P{\'e}rez, Cristina and Wagner, Sophia J and Vaidya, Anurag J and Chen, Richard J and Williamson, Drew FK and Kim, Ahrong and others},
journal={arXiv preprint arXiv:2406.16192},
year={2024}
}
```

---
