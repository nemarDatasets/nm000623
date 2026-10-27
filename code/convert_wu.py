#!/usr/bin/env python3
"""find9 lit lane: Wu et al. 2026 Sci Adv (doi:10.1126/sciadv.adx5564) zenodo 20363751 -> private BIDS-iEEG draft.
Run INSIDE a Voyager Job. NO upload.

Source Data.npy float64 (8 subjects, 8 filter bands, 5 repetitions, 4 movements, 64 channels, 5000 samples); Label.npy
(8,8,5,4) = movement code 0..3 (equal to the last index). Band index 0 is the broadband (4-140 Hz) signal; 1..7 are the
theta/alpha/beta/30-60/60-90/90-120/120-140 Hz FIR band-passed versions (identified by spectral occupancy in probe_wu.py;
the paper lists the eight bands). Sampling rate is not stated in the release: 500 Hz is inferred from the band edges
(theta energy at FFT bins 43-78 of 5000 = 4.3-7.8 Hz at 500 Hz; 120-140 Hz band at bins 1198-1377). 5000 samples = 10 s.
Only band 0 (broadband voltage after the authors' notch, 4-140 Hz band-pass, CAR) is written as the iEEG time series;
the 7 narrow-band copies are derived and not written. Per subject: one epoched run of 20 epochs (5 reps x 4 movements),
in source array order (rep-major); the true presentation order is not given."""
import json, os, shutil, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bv import wtsv, wjson, write_brainvision, signal_test

R = "/voyager/ceph/groups/sdp190/bpinto/ieeg-nemar-20261001"
D = f"{R}/work/find9/lit/wu2026-ecog-glioma"
SRC = f"{D}/files/Data.npy"
OUT = f"{D}/bids_draft"
FS = 500.0
TASK = "fingermovement"
GROUP = {0: "nMCG", 3: "nMCG", 5: "nMCG", 7: "nMCG", 1: "MCG", 2: "MCG", 4: "MCG", 6: "MCG"}  # zenodo description


def main():
    if os.path.exists(f"{OUT}/.nemar"):
        sys.exit("REFUSE: tree has .nemar")
    a = np.load(SRC, mmap_mode="r")
    lab = np.load(f"{D}/files/Label.npy")
    ns_sub, nb, nrep, nmov, nch, ns = a.shape
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT, mode=0o700)
    rep = {"runs": []}; parts = []
    for s in range(ns_sub):
        x = np.asarray(a[s, 0], dtype=np.float64)  # rep, mov, ch, t
        ep = [(r, m) for r in range(nrep) for m in range(nmov)]
        data = np.concatenate([x[r, m] for r, m in ep], axis=1)  # ch x (20*ns)
        sub = f"sub-{s + 1:02d}"; d = f"{OUT}/{sub}/ieeg"; os.makedirs(d, exist_ok=True)
        ent = f"{sub}_task-{TASK}"
        names = [f"G{c + 1:02d}" for c in range(nch)]
        back = write_brainvision(d, ent + "_ieeg", data, FS, names, ns, len(ep), unit="n/a",
                                 comment=f"Wu et al. 2026 Data.npy subject index {s}, band 0 (broadband 4-140 Hz); {len(ep)} discontinuous 10-s epochs", tool="find9-lit")
        rt = float(np.max(np.abs(back.astype(np.float64) - data.astype(np.float32).astype(np.float64))))
        del back
        wtsv(f"{d}/{ent}_channels.tsv", ["name", "type", "units", "low_cutoff", "high_cutoff", "sampling_frequency", "reference", "group", "status", "description"],
             [[n, "ECOG", "n/a", 4, 140, FS, "common average", "grid8x8", "good", f"contact {c + 1} of the 8x8 grid (source channel index {c}); units not stated in the release"] for c, n in enumerate(names)])
        wtsv(f"{d}/{sub}_electrodes.tsv", ["name", "x", "y", "z", "size", "group"], [[n, "n/a", "n/a", "n/a", 3.14, "grid8x8"] for n in names])
        wjson(f"{d}/{sub}_coordsystem.json", {"iEEGCoordinateSystem": "Other", "iEEGCoordinateUnits": "n/a",
              "iEEGCoordinateSystemDescription": "No contact coordinates are released (the paper shows grid positions in a figure only). size = contact area in mm^2 (2 mm diameter)."})
        ev = []
        for k, (r, m) in enumerate(ep):
            assert int(lab[s, 0, r, m]) == m
            ev.append([round(k * ns / FS, 4), round(ns / FS, 4), f"movement_{m}", k * ns, m, r + 1, k + 1])
        wtsv(f"{d}/{ent}_events.tsv", ["onset", "duration", "trial_type", "sample", "movement_code", "repetition", "epoch_index"], ev)
        wjson(f"{d}/{ent}_ieeg.json", {
            "TaskName": TASK,
            "TaskDescription": "Intraoperative (awake craniotomy) cued fine motor task: thumb flexion, index finger flexion, pinky finger flexion and a composite multifinger grasp, each 5 times; trial = 3 s execution, 3 s isometric hold, 2 s return, 3 s rest (Wu et al. 2026).",
            "Instructions": "Follow the video cue on the screen.", "SamplingFrequency": FS, "PowerLineFrequency": 50,
            "SoftwareFilters": {"notch": {"frequencies_hz": [50, 100]}, "bandpass_fir": {"low_hz": 4, "high_hz": 140}},
            "RecordingType": "epoched", "EpochLength": ns / FS, "RecordingDuration": data.shape[1] / FS,
            "ECOGChannelCount": nch, "SEEGChannelCount": 0, "EEGChannelCount": 0, "EOGChannelCount": 0, "ECGChannelCount": 0, "EMGChannelCount": 0,
            "MiscChannelCount": 0, "TriggerChannelCount": 0, "iEEGReference": "common average (authors' preprocessing)", "iEEGGround": "n/a",
            "iEEGPlacementScheme": "one 8x8 platinum-iridium grid (2 mm contacts, 5 mm spacing) over motor cortex / tumour margin", "ElectrodeManufacturer": "n/a",
            "ElectricalStimulation": False,
            "SubjectArtefactDescription": "20 discontinuous 10-s epochs concatenated in source array order (repetition-major, movement-minor); New Segment marker per epoch. Sampling rate inferred (500 Hz), not stated in the release."})
        st = signal_test(data[:, : min(data.shape[1], 100000)], FS)
        parts.append([sub, "homo sapiens", GROUP[s], s, nch, len(ep)])
        rec = dict(sub=sub, n_channels=nch, n_epochs=len(ep), file_s=data.shape[1] / FS, roundtrip_max_abs_err_vs_float32=rt, stats=st,
                   spot=[{"epoch": k, "ch": names[c], "sample": int(i), "value": float(data[c, k * ns + i])} for k, c, i in ((0, 0, 0), (10, 31, 2500), (19, 63, 4999))])
        rep["runs"].append(rec); print("RUN", json.dumps(rec), flush=True)
    wtsv(f"{OUT}/participants.tsv", ["participant_id", "species", "group", "source_index", "n_channels", "n_epochs"], parts)
    wjson(f"{OUT}/participants.json", {"species": {"Description": "species"},
          "group": {"Description": "nMCG = glioma not infiltrating motor cortex; MCG = glioma infiltrating motor cortex (zenodo record: nMCG index 0,3,5,7; MCG 1,2,4,6)"},
          "source_index": {"Description": "index along the first axis of Data.npy"}, "n_channels": {"Description": "channels"}, "n_epochs": {"Description": "epochs"}})
    wjson(f"{OUT}/task-{TASK}_events.json", {
        "onset": {"Description": "epoch start in the concatenated run", "Units": "s"}, "duration": {"Description": "epoch length", "Units": "s"},
        "trial_type": {"Description": "movement code from Label.npy (0-3). The paper's movements are thumb flexion, index flexion, pinky flexion and multifinger grasp; the code-to-movement mapping is not stated in the release."},
        "sample": {"Description": "0-based sample of the epoch start"}, "movement_code": {"Description": "Label.npy value"},
        "repetition": {"Description": "repetition (block) 1-5 (axis 2 of Data.npy)"}, "epoch_index": {"Description": "1-based epoch in the run"}})
    wjson(f"{OUT}/dataset_description.json", {
        "Name": "Intraoperative high-density ECoG during finger movements in glioma patients (Wu et al. 2026, zenodo 20363751) - broadband epochs",
        "BIDSVersion": "1.10.0", "DatasetType": "raw", "License": "CC-BY-4.0",
        "Authors": ["Yihan Wu", "Tao Chang", "Siliang Chen", "Yuxin Quan", "Qiang Sun", "Marc M. Van Hulle", "Yanhui Liu", "Ning Jiang", "Dario Farina", "Yuan Yang", "Qing Mao", "Jiayuan He"],
        "HowToAcknowledge": "Cite Wu Y. et al. (2026) Biophysically constrained learning from healthy neural priors improves motor decoding in pathological cortical networks, Science Advances, doi:10.1126/sciadv.adx5564, and the dataset doi:10.5281/zenodo.20363751.",
        "ReferencesAndLinks": ["https://doi.org/10.5281/zenodo.20363751", "https://doi.org/10.1126/sciadv.adx5564"],
        "SourceDatasets": [{"DOI": "10.5281/zenodo.20363751"}],
        "GeneratedBy": [{"Name": "convert_wu.py", "Description": "find9 literature lane; Data.npy band 0 -> one epoched BrainVision run per subject"}]})
    file_h = sum(r["file_s"] for r in rep["runs"]) / 3600
    open(f"{OUT}/README", "w").write(f"""# Intraoperative hd-ECoG during finger movements (Wu et al. 2026, Science Advances)

Source: zenodo record 20363751 (CC-BY-4.0), files Data.npy and Label.npy, paper doi:10.1126/sciadv.adx5564
(West China Hospital, Sichuan University; awake craniotomy for glioma). {len(parts)} patients (4 with glioma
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

Total epoch time {file_h:.3f} h ({len(parts)} x 20 x 10 s).
""")
    open(f"{OUT}/.bidsignore", "w").write("code/\n")
    os.makedirs(f"{OUT}/code", exist_ok=True)
    shutil.copyfile(os.path.abspath(__file__), f"{OUT}/code/convert_wu.py")
    shutil.copyfile(os.path.join(os.path.dirname(os.path.abspath(__file__)), "probe_wu.py"), f"{OUT}/code/probe_wu.py")
    rep.update(n_subjects=len(parts), n_recordings=len(rep["runs"]), file_hours=file_h)
    wjson(f"{D}/conversion_report.json", rep)
    print("SUMMARY", json.dumps({k: v for k, v in rep.items() if k != "runs"}))
    print("CONVERT_OK" if all(r["roundtrip_max_abs_err_vs_float32"] < 1e-3 for r in rep["runs"]) else "CONVERT_CHECK_FAIL")


if __name__ == "__main__":
    main()
