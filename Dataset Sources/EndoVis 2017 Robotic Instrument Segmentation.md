### 🩺 EndoVis 2017 Robotic Instrument Segmentation

**Study**: Allan, et al. (2019). 2017 Robotic Instrument Segmentation Sub-Challenge. arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                   |
|-------------------------|---------------------------------------------------------------------------|
| **📛 Title**            | EndoVis 2017 Robotic Instrument Segmentation                              |
| **🔗 Source**           | https://endovissub2017-roboticinstrumentsegmentation.grand-challenge.org/ |
| **🩺 Target Organ**     | Gastrointestinal                                                          |
| **📅 Last Accessed**    | December 31, 2026                                                         |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Surgical instruments)                                    |
| **📐 Image Size**       | ❓ Not specified in the source record                                     |
| **📁 Data Format**      | PNG images                                                                |
| **👥 Demographics**     | ❓ Not specified in the source record                                     |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                     |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | ❓ Not specified in the source record |
| **🏥 Imaging Modality** | Endoscopy                             |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of the recorded target structures.
- **Target Structures**: As defined in the source record

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2017.
- ✅ Carries voxel-level annotations for gastrointestinal, assembled for segmentation research.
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
@article{allan20192017,
title={2017 robotic instrument segmentation challenge},
author={Allan, Max and Shvets, Alex and Kurmann, Thomas and Zhang, Zichen and Duggal, Rahul and Su, Yun-Hsuan and Rieke, Nicola and Laina, Iro and Kalavakonda, Niveditha and Bodenstedt, Sebastian and others},
journal={arXiv preprint arXiv:1902.06426},
year={2019}
}
```

---
