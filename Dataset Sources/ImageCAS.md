### ❤️ ImageCAS

**Study**: Zeng, et al. (2023). Imagecas: A large-scale dataset and benchmark for coronary artery segmentation based on
computed tomography angiography images. Computerized Medical Imaging and Graphics.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                                                                |
|-------------------------|------------------------------------------------------------------------------------------------------------------------|
| **📛 Title**            | ImageCAS                                                                                                               |
| **🔗 Source**           | https://github.com/XiaoweiXu/ImageCAS-A-Large-Scale-Dataset-and-Benchmark-for-Coronary-Artery-Segmentation-based-on-CT |
| **❤️ Target Organ**     | Heart (Coronary Arteries)                                                                                              |
| **📅 Last Accessed**    | December 31, 2026                                                                                                      |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Coronary arteries)                                                                                    |
| **📐 Image Size**       | ❓ Not specified in the source record                                                                                  |
| **📁 Data Format**      | NIfTI compressed volumes (.nii.gz)                                                                                     |
| **👥 Demographics**     | ❓ Not specified in the source record                                                                                  |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                                                                  |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 1,000 coronary CTA volumes            |
| **🏥 Imaging Modality** | Computed Tomography Angiography (CTA) |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of coronary arteries.
- **Target Structures**: 1 label(s) in the source record (Coronary Arteries)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2023.
- ✅ Carries voxel-level annotations for coronary arteries, assembled for segmentation research.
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
@article{zeng2023imagecas,
title={Imagecas: A large-scale dataset and benchmark for coronary artery segmentation based on computed tomography angiography images},
author={Zeng, An and Wu, Chunbiao and Lin, Guisen and Xie, Wen and Hong, Jin and Huang, Meiping and Zhuang, Jian and Bi, Shanshan and Pan, Dan and Ullah, Najeeb and others},
journal={Computerized Medical Imaging and Graphics},
volume={109},
pages={102287},
year={2023},
publisher={Elsevier}
}
```

---
