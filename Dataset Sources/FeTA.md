### 🧠 FeTA

**Study**: Payette, et al. (2021). An automatic multi-tissue human fetal brain segmentation benchmark using the fetal
tissue annotation dataset. Sci Data 8: 167. .
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                   |
|-------------------------|-----------------------------------------------------------|
| **📛 Title**            | FeTA                                                      |
| **🔗 Source**           | https://www.synapse.org/#!Synapse:syn25649159/wiki/610007 |
| **🧠 Target Organ**     | Central Nervous System (Brain)                            |
| **📅 Last Accessed**    | December 18, 2026                                         |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Brain organs)                            |
| **📐 Image Size**       | ❓ Not specified in the source record                     |
| **📁 Data Format**      | ❓ Not specified in the source record                     |
| **👥 Demographics**     | ❓ Not specified in the source record                     |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                     |

#### 📊 Dataset Composition

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 160                                   |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI)      |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of brain organs.
- **Target Structures**: 7 label(s) in the source record (Brain organs).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for brain organs, built for segmentation research.
- 📅 The source record dates the collection to 2024.
- 🔐 License: ❓ Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect                | Recommendation                                                                                                                                                                      |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Structure Balance** | The target structures differ in size and prevalence; report per-structure Dice and surface distances, not only the case-level mean.                                                 |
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
@misc{payette2021automatic,
title={An automatic multi-tissue human fetal brain segmentation benchmark using the fetal tissue annotation dataset. Sci Data 8: 167},
author={Payette, K and de Dumast, P and Kebiri, H and Ezhov, I and Paetzold, JC and Shit, S and Iqbal, A and Khan, R and Kottke, R and Grehten, P and others},
year={2021}
}
```

---
