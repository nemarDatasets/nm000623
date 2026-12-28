[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm000623-blue)](https://doi.org/10.82901/nemar.nm000623)

# Dataset from: Biophysically Constrained Learning from Healthy Neural Priors Improves Motor Decoding in Pathological Cortical Networks

This is a derivative (preprocessed) BIDS iEEG dataset: the authors filtered, re-referenced and epoched the signals before release. It contains 8 participants and 8 recordings (one per participant, 64 channels, 500 Hz, 0.444 h in total) of intraoperative high-density electrocorticography (ECoG) during a cued finger-movement task (`task-fingermovement`).

The recordings were made at West China Hospital, Sichuan University, during awake craniotomy for glioma. In 4 patients the glioma infiltrated the motor cortex (group `MCG`); in the other 4 it did not (`nMCG`).

## Source

- Data: Zenodo record 20363751, published 2026-05-24, https://doi.org/10.5281/zenodo.20363751 (https://zenodo.org/records/20363751)
- Article: Wu Y. et al. (2026), "Biophysically constrained learning from healthy neural priors improves motor decoding in pathological cortical networks", *Science Advances*, https://doi.org/10.1126/sciadv.adx5564

## Scope

The Zenodo record holds four files: `Data.npy`, `Label.npy`, `maskedEEGNet.py` and `train_test.py`. `Data.npy` contains all 8 participants in 8 frequency bands: one broadband copy (4-140 Hz) and seven narrower sub-bands. Only the broadband copy, with the movement codes from `Label.npy`, is converted here. The seven sub-band copies and the two model scripts are not included.

## Task

Patients followed visual cues to perform thumb flexion, index finger flexion, pinky finger flexion or a multifinger grasp, 5 repetitions each (20 epochs per participant). In the article a trial is 3 s of execution, 3 s of isometric hold, 2 s of recovery and 3 s of rest.

`trial_type` in the events files is `movement_0` to `movement_3`, the code in `Label.npy`. The release does not say which code is which movement.

## Preprocessing and recording details

- Applied by the authors: notch filter at 50 and 100 Hz, 4-140 Hz band-pass, global-mean interpolation of artifact-contaminated channels, common average reference.
- The interpolated channels are not explicitly labeled in the upstream release, so 30 practically-zero channels (likely the interpolated ones) were identified by per-channel RMS and marked `status="bad"` with `status_description="practically zero in all epochs"` (see "Practically-Zero Channels" below; 482 good / 30 bad).
- Electrodes: 8 x 8 platinum-iridium grid, 2 mm contacts, 5 mm spacing. For patients with several grids the authors selected one. Contact coordinates are not released.
- Sampling rate: neither the acquisition rate nor the rate of the deposited arrays is stated. The 500 Hz used here is inferred from where the authors' filter band edges fall in the spectrum (`code/probe_wu.py`).
- Units are not stated, so `units` is `n/a` in the channels files.
- Each epoch has 5000 samples (10 s at 500 Hz). Epochs are concatenated in the array order of the release; the original presentation order and the cue time within an epoch are not given.

## Conversion

`code/convert_wu.py` wrote the arrays to BrainVision files, one epoched run per participant. Values were converted from 64-bit to 32-bit floating point; no filtering, resampling or scaling was applied.

## Ethics

From the article (Materials and Methods, "Ethics statement and participants"):

> This study was conducted in strict accordance with the Declaration of Helsinki and was approved by the Institutional Review Board of West China Hospital, Sichuan University (approval no. 2023-1231). All participants provided written informed consent before enrollment.

## License

CC-BY-4.0, as stated in the Zenodo record. See `LICENSE`.

## Citation

Yihan Wu, Yuan Yang, Jiayuan He (2026). "Dataset from: Biophysically Constrained Learning from Healthy Neural Priors Improves Motor Decoding in Pathological Cortical Networks". Zenodo. https://doi.org/10.5281/zenodo.20363751

`Authors` lists the three creators registered for the Zenodo record; the article has 12 authors. Please also cite the article.

## Directory layout

- `sub-01/` to `sub-08/`: one BrainVision recording each (`.eeg`, `.vhdr`, `.vmrk`) with its sidecar, channels, events, electrodes and coordinate system files.
- `code/`: conversion scripts.
- `derivatives/neuralreport/`: automated quality-control summary.

## Practically-Zero Channels (Bad Channel Marking)

Thirty of the 512 iEEG channels (across sub-01 through sub-06) contain practically zero signal in all 20 epochs (RMS `2.6e-7` to `7.5e-5`, compared with `> 3.6` for active channels) and are probably the channels that the original authors interpolated. They were identified by computing per-channel RMS across the full BrainVision `.eeg` recordings and are marked `status="bad"` with `status_description="practically zero in all epochs"` in each subject's `*_channels.tsv` file (leaving 482 good channels and 30 bad channels across the 8 subjects):

- `sub-01` (1): `G05`
- `sub-02` (7): `G37`, `G18`, `G14`, `G13`, `G12`, `G59`, `G08`
- `sub-03` (8): `G22`, `G51`, `G07`, `G06`, `G05`, `G63`, `G03`, `G02`
- `sub-04` (2): `G28`, `G56`
- `sub-05` (10): `G14`, `G32`, `G46`, `G45`, `G37`, `G38`, `G39`, `G40`, `G61`, `G60`
- `sub-06` (2): `G05`, `G50`
