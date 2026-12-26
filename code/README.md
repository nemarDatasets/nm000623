# Conversion code

- `convert_wu.py`: writes the BIDS recordings from `Data.npy` and `Label.npy`.
- `bv.py`: TSV, JSON and BrainVision writers imported by `convert_wu.py`.
- `probe_wu.py`: spectral probe of the 8 released bands, used to identify the broadband copy and to infer the sampling rate.
- `summary.json`: counts and duration of the converted recordings.

Requires Python 3 and `numpy`. Set the `<PATH_TO_DATA>` placeholder first (see `PATHS.md`).
The scripts were edited after the conversion to replace local paths and to match later metadata corrections; the signal processing is unchanged.
