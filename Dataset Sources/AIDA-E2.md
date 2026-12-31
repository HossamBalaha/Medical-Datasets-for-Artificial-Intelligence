### 🩺 AIDA-E2

**Study**: Kiesslich, et al. (2005). In vivo histology of Barrett's esophagus and associated neoplasias by confocal
laser endomicroscopy. Gastrointestinal Endoscopy.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                |
|-------------------------|----------------------------------------|
| **📛 Title**            | AIDA-E2                                |
| **🔗 Source**           | https://isbi-aida.grand-challenge.org/ |
| **🩺 Target Organ**     | Gastrointestinal (Digestive Tract)     |
| **📅 Last Accessed**    | December 31, 2026                      |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification           |
| **📐 Image Size**       | ❓ Not specified in the source record  |
| **📁 Data Format**      | JPEG images                            |
| **👥 Demographics**     | ❓ Not specified in the source record  |
| **🔄 Train/Test Split** | ❓ Not specified in the source record  |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 262 confocal endomicroscopy frames    |
| **🏥 Imaging Modality** | Confocal Endoscopy                    |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Classification Task Details

- **Task Type**: Classification of digestive tract.
- **Number of Classes**: Multiclass (3 tissue classes)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2015.
- ✅ Carries diagnostic labels for digestive tract classification.
- 🔐 License: ❓ Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect                  | Recommendation                                                                                                                                                                      |
|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Class Balance**       | The class frequencies are uneven; report per-class precision, recall, and F1 alongside the overall accuracy, and consider class weighting or resampling.                            |
| **External Validation** | A single-center or single-scanner collection transfers poorly; validate any trained model on an external cohort before drawing clinical conclusions.                                |
| **Split Discipline**    | Follow the publisher's official train/validation/test split when one ships with the data; for challenge collections, keep the held-out set untouched for leaderboard comparability. |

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
@article{kiesslich2005vivo,
title={In vivo histology of Barrett's esophagus and associated neoplasias by confocal laser endomicroscopy},
author={Kiesslich, Ralf and Gossner, Liebwin and Dahlmann, Alexandra and Vieth, Michael and Stolte, Manfred and Hofmann, Arthur and Jung, Michael and Nafe, Bernhard and Galle, Peter R and Ell, Christian and others},
journal={Gastrointestinal Endoscopy},
volume={61},
number={5},
pages={AB101},
year={2005},
publisher={Elsevier}
}
@article{grisan2013oc,
title={OC. 10.2 COMPUTER AIDED DIAGNOSIS OF BARRETT'S ESOPHAGUS AND ASSOCIATED NEOPLASIA USING CONFOCAL LASER ENDOMICROSCOPY},
author={Grisan, Enrico and Veronese, E and Trovato, C and Diamantis, G and Battaglia, Giorgio and Crosta, C},
journal={Digestive and Liver Disease},
volume={45},
pages={S77},
year={2013},
publisher={Elsevier}
}
@inproceedings{grisan2012computer,
title={Computer aided diagnosis of barrett's esophagus using confocal laser endomicroscopy: preliminary data},
author={Grisan, Enrico and Veronese, Elisa and Diamantis, Giorgio and Trovato, Cristina and Crosta, Cristiano and Battaglia, Giorgio},
booktitle={Gastrointestinal Endoscopy},
volume={75},
number={4},
pages={126--126},
year={2012},
organization={MOSBY-ELSEVIER 360 PARK AVENUE SOUTH, NEW YORK, NY 10010-1710 USA}
}
@inproceedings{veronese2013hybrid,
title={Hybrid patch-based and image-wide classification of confocal laser endomicroscopy images in Barrett's esophagus surveillance},
author={Veronese, Elisa and Grisan, Enrico and Diamantis, Giorgio and Battaglia, Giorgio and Crosta, Cristiano and Trovato, Cristina},
booktitle={2013 IEEE 10th international symposium on biomedical imaging},
pages={362--365},
year={2013},
organization={IEEE}
}
```

---
