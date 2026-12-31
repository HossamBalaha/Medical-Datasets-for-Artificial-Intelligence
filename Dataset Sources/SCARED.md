### 🩺 SCARED

**Study**: Allan, et al. (2021). Stereo Correspondence and Reconstruction of Endoscopic Data Challenge. arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                      |
|-------------------------|--------------------------------------------------------------|
| **📛 Title**            | SCARED                                                       |
| **🔗 Source**           | https://endovissub2019-scared.grand-challenge.org/Home/      |
| **🩺 Target Organ**     | Gastrointestinal                                             |
| **📅 Last Accessed**    | December 31, 2026                                            |
| **🎯 Supported Tasks**  | 🔍 Depth Estimation (Stereo endoscopy), 🔍 3D Reconstruction |
| **📐 Image Size**       | ❓ Not specified in the source record                        |
| **📁 Data Format**      | ❓ Not specified in the source record                        |
| **👥 Demographics**     | ❓ Not specified in the source record                        |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                        |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 280G                                  |
| **🏥 Imaging Modality** | Endoscopy                             |
| **🔐 License**          | ❓ Not specified in the source record |

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2019.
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
@article{allan2021stereo,
title={Stereo correspondence and reconstruction of endoscopic data challenge},
author={Allan, Max and Mcleod, Jonathan and Wang, Congcong and Rosenthal, Jean Claude and Hu, Zhenglei and Gard, Niklas and Eisert, Peter and Fu, Ke Xue and Zeffiro, Trevor and Xia, Wenyao and others},
journal={arXiv preprint arXiv:2101.01133},
year={2021}
}
```

---
