### 🩺 3D-IRCADB

**Study**: Soler, et al. (2010). 3D image reconstruction for comparison of algorithm database. URL: https://www. ircad.
fr/research/data-sets/liver-segmentation-3d-ircadb-01.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                     |
|-------------------------|-------------------------------------------------------------|
| **📛 Title**            | 3D-IRCADB                                                   |
| **🔗 Source**           | https://cloud.ircad.fr/index.php/s/JN3z7EynBiwYyjy/download |
| **🩺 Target Organ**     | Liver (Liver)                                               |
| **📅 Last Accessed**    | December 31, 2026                                           |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Liver)                                     |
| **📐 Image Size**       | ❓ Not specified in the source record                       |
| **📁 Data Format**      | DICOM (.dcm)                                                |
| **👥 Demographics**     | ❓ Not specified in the source record                       |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                       |

| Category                | Details                                                           |
|-------------------------|-------------------------------------------------------------------|
| **🖼️ Total Images**     | 20 portal-venous CT phases from 20 patients (22 exported volumes) |
| **🏥 Imaging Modality** | Computed Tomography (CT)                                          |
| **🔐 License**          | ❓ Not specified in the source record                             |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of liver.
- **Target Structures**: 40 label(s) in the source record (Liver)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2010.
- ✅ Carries voxel-level annotations for liver, assembled for segmentation research.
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
@article{soler20103d,
title={3D image reconstruction for comparison of algorithm database},
author={Soler, Luc and Hostettler, Alexandre and Agnus, Vincent and Charnoz, Arnaud and Fasquel, Jean-Baptiste and Moreau, Johan and Osswald, Anne-Blandine and Bouhadjar, Mourad and Marescaux, Jacques},
journal={URL: https://www. ircad. fr/research/data-sets/liver-segmentation-3d-ircadb-01},
year={2010}
}
```

---
