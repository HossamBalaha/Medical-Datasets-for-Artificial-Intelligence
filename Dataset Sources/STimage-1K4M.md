### 🔬 STimage-1K4M

**Study**: Chen, et al. (2024). STimage-1K4M: A Histopathology Image-Gene Pair Dataset. arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                      |
|-------------------------|--------------------------------------------------------------|
| **📛 Title**            | STimage-1K4M                                                 |
| **🔗 Source**           | https://github.com/JiawenChenn/STimage-1K4M                  |
| **🧫 Target Organ**     | Cells                                                        |
| **📅 Last Accessed**    | December 31, 2026                                            |
| **🎯 Supported Tasks**  | 🔄 Multimodal Fusion (Spatial transcriptomics and histology) |
| **📐 Image Size**       | ❓ Not specified in the source record                        |
| **📁 Data Format**      | PNG images and CSV tables                                    |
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
@misc{chen2024stimage1k4m,
title={STimage-1K4M: A histopathology image-gene expression dataset for spatial transcriptomics},
author={Jiawen Chen and Muqing Zhou and Wenrong Wu and Jinwei Zhang and Yun Li and Didong Li},
year={2024},
eprint={2406.06393},
archivePrefix={arXiv},
primaryClass={cs.CV}
}
```

---
