### 🫁 RIDER-LungCT-Seg

**Study**: Aerts, et al. (2014). Decoding Tumour Phenotype by Non-Invasive Imaging Using a Quantitative Radiomics
Approach. Nature Communications.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                |
|-------------------------|------------------------------------------------------------------------|
| **📛 Title**            | RIDER-LungCT-Seg                                                       |
| **🔗 Source**           | https://www.cancerimagingarchive.net/analysis-result/rider-lungct-seg/ |
| **🫁 Target Organ**     | Lungs (Tumor)                                                          |
| **📅 Last Accessed**    | December 31, 2026                                                      |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Lung tumors on repeat scans)                          |
| **📐 Image Size**       | ❓ Not specified in the source record                                  |
| **📁 Data Format**      | DICOM (.dcm)                                                           |
| **👥 Demographics**     | ❓ Not specified in the source record                                  |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                  |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 59                                    |
| **🏥 Imaging Modality** | Computed Tomography (CT)              |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of tumor.
- **Target Structures**: 1 label(s) in the source record (Tumor)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2020.
- ✅ Carries voxel-level annotations for tumor, assembled for segmentation research.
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
@article{aerts2014decoding,
title={Decoding tumour phenotype by noninvasive imaging using a quantitative radiomics approach},
author={Aerts, Hugo JWL and Velazquez, Emmanuel Rios and Leijenaar, Ralph TH and Parmar, Chintan and Grossmann, Patrick and Carvalho, Sara and Bussink, Johan and Monshouwer, Ren{\'e} and Haibe-Kains, Benjamin and Rietveld, Derek and others},
journal={Nature communications},
volume={5},
number={1},
pages={4006},
year={2014},
publisher={Nature Publishing Group UK London}
}
```

---
