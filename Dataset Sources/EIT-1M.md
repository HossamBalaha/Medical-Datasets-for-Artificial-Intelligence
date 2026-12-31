### 🧠 EIT-1M

**Study**: Zheng, et al. (2024). EIT-1M: One Million EEG-Image-Text Pairs for Human Visual-textual Recognition and More.
arXiv preprint arXiv:2407.01884.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                         |
|-------------------------|-------------------------------------------------|
| **📛 Title**            | EIT-1M                                          |
| **🔗 Source**           | https://eit-1m.github.io/EIT-1M/                |
| **🧠 Target Organ**     | Brain                                           |
| **📅 Last Accessed**    | December 31, 2026                               |
| **🎯 Supported Tasks**  | 🔄 Multimodal Fusion (EEG with images and text) |
| **📐 Image Size**       | ❓ Not specified in the source record           |
| **📁 Data Format**      | ❓ Not specified in the source record           |
| **👥 Demographics**     | ❓ Not specified in the source record           |
| **🔄 Train/Test Split** | ❓ Not specified in the source record           |

| Category                | Details                                           |
|-------------------------|---------------------------------------------------|
| **🖼️ Total Images**     | Over one million EEG-image-text triplets          |
| **🏥 Imaging Modality** | Electroencephalography (EEG) with images and text |
| **🔐 License**          | ❓ Not specified in the source record             |

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2024.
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
@article{zheng2024eit,
title={EIT-1M: One Million EEG-Image-Text Pairs for Human Visual-textual Recognition and More},
author={Zheng, Xu and Wang, Ling and Chen, Kanghao and Lyu, Yuanhuiyi and Zhou, Jiazhou and Wang, Lin},
journal={arXiv preprint arXiv:2407.01884},
year={2024}
}
```

---
