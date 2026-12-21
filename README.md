# Dataset from: Biophysically Constrained Learning from Healthy Neural Priors Improves Motor Decoding in Pathological Cortical Networks

## What this dataset is

BIDS (raw) iEEG dataset: Dataset from: Biophysically Constrained Learning from Healthy Neural Priors Improves Motor Decoding in Pathological Cortical Networks. This deposit contains 8 participant(s); 8 iEEG recording(s); task(s): fingermovement. Source record: https://doi.org/10.5281/zenodo.20363751.
Source: zenodo record 20363751 (CC-BY-4.0), files Data.npy and Label.npy, paper doi:10.1126/sciadv.adx5564
(West China Hospital, Sichuan University; awake craniotomy for glioma). 8 patients (4 with glioma
infiltrating the motor cortex, MCG; 4 without, nMCG), one 8x8 grid (64 contacts) each.

Task: cued thumb flexion, index flexion, pinky flexion and multifinger grasp, 5 repetitions each (20 epochs per patient).

Preprocessing by the authors (paper, Methods): notch 50/100 Hz, FIR band-pass 4-140 Hz, global-mean interpolation of
artefact channels, common average reference. The release stores the signal in 8 bands (broadband 4-140 Hz plus seven
FIR sub-bands); only the broadband copy (band index 0) is written here. Values are symmetric around zero (voltage, not
an envelope); units are not stated (channels.tsv units n/a; std about 50, consistent with microvolts).

Sampling rate: not stated in the release; 500 Hz inferred from the spectral position of the authors' fixed band edges
(see code/). Each epoch is 5000 samples = 10 s. The order of epochs in the run is the source array order
(repetition-major); the true presentation order and the cue time inside each epoch are not given.
Movement codes 0-3 come from Label.npy; their mapping to the four movements is not stated.

Total epoch time 0.444 h (8 x 20 x 10 s).

## Citation and contact

Yihan Wu, Tao Chang, Siliang Chen, Yuxin Quan, Qiang Sun, Marc M. Van Hulle, Yanhui Liu, Ning Jiang, Dario Farina, Yuan Yang, Qing Mao, Jiayuan He. "Dataset from: Biophysically Constrained Learning from Healthy Neural Priors Improves Motor Decoding in Pathological Cortical Networks". https://doi.org/10.5281/zenodo.20363751 (associated article: https://doi.org/10.1126/sciadv.adx5564). This deposit is a signal-identical BIDS conversion of the intraoperative hd-ECoG finger-movement subset from that Zenodo release.

## Source and provenance
- Data deposit: https://doi.org/10.5281/zenodo.20363751 (Zenodo record 20363751)
- Associated article: https://doi.org/10.1126/sciadv.adx5564 (Wu Y. et al., 2026, *Science Advances*)
- Subset packaged here: intraoperative high-density ECoG (64 contacts, 8 participants) broadband band index 0 from `Data.npy` and movement codes from `Label.npy`.
Licence / terms: CC-BY-4.0 (zenodo record licence).
Dates in `code/` text (archive/converter stamps, not recording dates) have the day set to 01.

## Who may use the data
(https://doi.org/10.5281/zenodo.20363751).

## Ethics

Institutional Review Board of West China Hospital, Sichuan University (approval no. 2023-1231); written informed consent; Declaration of Helsinki (Wu et al. 2026, Science Advances, doi:10.1126/sciadv.adx5564, PMC13693691).

## Licence and ethics status (2026-12-04)

- Licence recorded for this deposit: CC-BY-4.0 (matching the CC-BY-4.0 licence stated by Zenodo 20363751).
- Ethics approvals recorded in dataset_description.json: Institutional Review Board of West China Hospital, Sichuan University (approval no. 2023-1231); written informed consent; Declaration of Helsinki (Wu et al. 2026, Science Advances, doi:10.1126/sciadv.adx5564, PMC13693691)..

## At a glance

- 8 participant(s); task(s): fingermovement (conversion is signal-identical; details in Conversion below).

## Conversion

Converted to BIDS iEEG (`DatasetType`: `raw`) via `convert_wu.py` from `Data.npy` (broadband 4–140 Hz, band index 0) and `Label.npy` into epoched BrainVision recordings (8 participants, 20 x 10 s epochs each, 500 Hz inferred sampling frequency) without altering the released signal arrays.

## Directory layout

- Root files: `dataset_description.json`, `README.md`, `CHANGES`, `LICENSE`, `participants.tsv`, `participants.json`, `task-fingermovement_events.json`.
- `sub-01/`..`sub-08/ieeg/`: 8 subject directories containing 8 epoched BrainVision iEEG recordings (`*_task-fingermovement_ieeg.eeg/.vhdr/.vmrk`, 64 channels per recording at 500 Hz, with empty `[Comment]` headers) and per-file `*_ieeg.json`, `*_channels.tsv`, `*_events.tsv`, `*_electrodes.tsv`, and `*_coordsystem.json`.
- `code/`: Conversion and inspection scripts (`convert_wu.py`, `probe_wu.py`, `README.md`, `PATHS.md`, `summary.json`).
- `derivatives/neuralreport/`: 4-file NeuralReport quality-control summary (`report.html`, `summary.json`, `dataset_description.json`, `README.md`).
