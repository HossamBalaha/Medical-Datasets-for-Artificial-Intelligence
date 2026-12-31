### 🫁 LNDb

**Study**: Pedrosa de Oliveira, et al. (2022). LNDb Dataset. Zenodo.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                               |
|-------------------------|---------------------------------------|
| **📛 Title**            | LNDb                                  |
| **🔗 Source**           | https://lndb.grand-challenge.org/     |
| **🫁 Target Organ**     | Lungs (Lung Nodule)                   |
| **📅 Last Accessed**    | December 31, 2026                     |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Lung nodules)        |
| **📐 Image Size**       | ❓ Not specified in the source record |
| **📁 Data Format**      | NIfTI compressed volumes (.nii.gz)    |
| **👥 Demographics**     | ❓ Not specified in the source record |
| **🔄 Train/Test Split** | ✅ Yes (236 training / 58 test)       |

| Category                | Details                                      |
|-------------------------|----------------------------------------------|
| **🖼️ Total Images**     | 294 chest CT studies (236 training, 58 test) |
| **🏥 Imaging Modality** | Computed Tomography (CT)                     |
| **🔐 License**          | ❓ Not specified in the source record        |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of lung nodule.
- **Target Structures**: 1 label(s) in the source record (Lung Nodule)

#### 💡 Usage Notes

- 📅 The source record dates the collection to November 2019.
- ✅ Carries voxel-level annotations for lung nodule, assembled for segmentation research.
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
@dataset{pedrosa2022lndb,
title={LNDb Dataset},
author={Pedrosa, João and Guilherme and Carlos and Márcio and Patrícia and André and João and Eduardo and Isabel and António and Aurélio},
year={2022},
publisher={Zenodo},
version={ICIA R 2020},
note={17th International Conference on Image Analysis and Recognition},
url={https://doi.org/10.5281/zenodo.7153205}
}
```

---
