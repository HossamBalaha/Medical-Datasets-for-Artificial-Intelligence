### ❤️ PTB-XL: Large Publicly Available Electrocardiography Dataset

**Study**: Wagner, P., Strodthoff, N., Bousseljot, R.-D., et al. (2020). PTB-XL: A Large Publicly Available ECG Dataset.
*Scientific Data*, 7, 154.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                        |
|-------------------------|----------------------------------------------------------------|
| **📛 Title**            | PTB-XL: A Large Publicly Available Electrocardiography Dataset |
| **🔗 Source**           | https://physionet.org/content/ptb-xl/1.0.3/                    |
| **❤️ Target Organ**     | Heart / Cardiovascular                                         |
| **📅 Last Accessed**    | November 23, 2026                                              |
| **🎯 Supported Tasks**  | 🏷️ Multiclass / Multi-label Classification                     |
| **📐 Image Size**       | 10-second waveforms (500 Hz or 100 Hz sampling)                |
| **📁 Data Format**      | WFDB (.dat, .hea) + CSV metadata                               |
| **👥 Demographics**     | ✅ 18,869 patients (52% male, 48% female, ages 0-95)           |
| **🔄 Train/Test Split** | ✅ Yes (Recommended 10-fold stratified cross-validation)       |

#### 📊 Dataset Composition

| Category                | Details                                              |
|-------------------------|------------------------------------------------------|
| **🖼️ Total Records**    | 21,799 clinical 12-lead ECG records                  |
| **🏥 Imaging Modality** | Electrocardiography (ECG)                            |
| **📦 Total Size**       | ~3.0 GB (uncompressed)                               |
| **🏥 Source**           | Physikalisch-Technische Bundesanstalt (PTB), Germany |

#### 🏷️ Classification Task Details

- **Task Type**: Multi-label classification of ECG abnormalities
- **Number of Classes**: 71 different SCP-ECG statements, aggregated into 5 superclasses:
    - ✅ NORM: Normal ECG (9,514 records)
    - 🟥 MI: Myocardial Infarction (5,469 records)
    - 🟨 STTC: ST/T Change (5,235 records)
    - 🟦 CD: Conduction Disturbance (4,898 records)
    - 🟩 HYP: Hypertrophy (2,649 records)

#### 💡 Usage Notes

- ✅ The largest freely accessible, comprehensively annotated ECG dataset for machine learning.
- ✅ Includes rich metadata: demographics, infarction characteristics, likelihoods, and signal quality metrics.
- ✅ Provides recommended 10-fold stratified cross-validation splits that respect patient assignments (no patient
  leakage).
- 📚 Required to cite the original *Scientific Data* publication and the PhysioNet citation.
- 🔐 Distributed under Creative Commons Attribution 4.0 International Public License.

#### ⚠️ Usage Considerations

| Aspect                    | Recommendation                                                                                                     |
|---------------------------|--------------------------------------------------------------------------------------------------------------------|
| **🔍 Multi-label Nature** | Records can have multiple co-occurring pathologies; use appropriate loss functions (e.g., BCE with logits).        |
| **📐 Sampling Rate**      | Choose between 500 Hz (`records500/`) for high-fidelity analysis or 100 Hz (`records100/`) for faster prototyping. |
| **🧪 Patient Leakage**    | Strictly use the provided `strat_fold` assignments to ensure no patient appears in both train and test sets.       |

#### 💡 Suggested Preprocessing Pipeline

1. **Load WFDB data**: Use libraries like `wfdb` (Python) to read the 12-lead waveform data and header metadata.
2. **Filter by quality**: Optionally exclude records with high `noise`, `baseline_drift`, or `electrodes_problems`
   flags.
3. **Resampling & Truncation**: Resample to a consistent frequency (e.g., 100 Hz) and pad/truncate to a fixed length
   (e.g., 1000 samples).
4. **Normalization**: Apply z-score normalization per lead to standardize amplitude variations.
5. **Stratified evaluation**: Report macro-averaged AUC-ROC and F1-score across the 5 diagnostic superclasses or 71
   SCP-ECG statements.

#### 📚 Citation

If you use this dataset, please cite:

```bibtex
@article{wagner2020ptbxl,
    title = {PTB-XL, a large publicly available electrocardiography dataset},
    author = {Wagner, Patrick and Strodthoff, Nils and Bousseljot, Ralf-Dieter and Kreiseler, Dirk and Lunze, Fabian I and Samek, Wojciech and Schaeffter, Tobias},
    journal = {Scientific Data},
    volume = {7},
    number = {1},
    pages = {154},
    year = {2020},
    publisher = {Nature Publishing Group}
}
```

---
