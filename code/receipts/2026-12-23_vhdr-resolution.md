# BrainVision samples are the upstream µV values x 10^7; resolution 0.1 µV decoded them 10^6 too large

**Claim.** Every `.eeg` of nm001690 stores the upstream Cz values (FieldTrip `hdr.chanunit` `uV`) multiplied by 10^7 as float32, while every `.vhdr` declares a resolution of 0.1 µV, so readers decode values 10^6 times too large (MNE returns the µV numbers as volts). A resolution of 0.0000001 µV decodes the upstream µV values.

**Source.**
- figshare 10.6084/m9.figshare.29519639.v1 ("EEG at wakeful rest"): the 37 `S<n>.mat` files (FieldTrip `raw`: `trial` = Cz, `hdr.label`, `hdr.chanunit`), identified by the MD5 that the figshare API lists for each file (`computed_md5`).
- nm001690 `main` at 79f488e6a57bb9ef056345eaca52e5d03b365584: `participants.tsv` (`upstream_file`), the git-annex key of every `sub-*/eeg/*_eeg.eeg`, and every `*_eeg.vhdr`. The `.eeg` contents were fetched from data.nemar.org (v1.0.0) and checked against the annex key (SHA256).

**Method** (`2026-12-23_vhdr-resolution.py`, SciPy `loadmat`, NumPy, MNE 1.13.2 `read_raw_brainvision`).
- stored / source: float32 samples of the `.eeg` divided by the upstream Cz samples, sample by sample.
- decoded = stored x resolution (BrainVision definition), with the resolution of `main` (0.1 µV) and of this PR (0.0000001 µV), divided by the source.
- MNE read of the `.eeg` with this PR's `.vhdr`, x 10^6 (V to µV), divided by the source.

**Result.**

| participant | source file | md5 = figshare | .eeg sha256 = annex key | samples (.eeg) | samples (source) | source channel | source unit | stored / source, median | max |stored / (1e7 x source) - 1| | resolution (main) | decoded / source (main) | resolution (PR) | max |decoded / source - 1| (PR) | max |MNE uV / source - 1| (PR) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sub-S02 | S02.mat | True | True | 69633 | 69633 | Cz | uV | 1e+07 | 5.9e-08 | 0.1 | 1e+06 | 1e-07 | 5.9e-08 | 5.9e-08 |
| sub-S03 | S03.mat | True | True | 69633 | 69633 | Cz | uV | 1e+07 | 6.0e-08 | 0.1 | 1e+06 | 1e-07 | 6.0e-08 | 6.0e-08 |
| sub-S05 | S05.mat | True | True | 69634 | 69634 | Cz | uV | 1e+07 | 5.9e-08 | 0.1 | 1e+06 | 1e-07 | 5.9e-08 | 5.9e-08 |
| sub-S06 | S06.mat | True | True | 69633 | 69633 | Cz | uV | 1e+07 | 6.0e-08 | 0.1 | 1e+06 | 1e-07 | 6.0e-08 | 6.0e-08 |
| sub-S08 | S08.mat | True | True | 69633 | 69633 | Cz | uV | 1e+07 | 5.9e-08 | 0.1 | 1e+06 | 1e-07 | 5.9e-08 | 5.9e-08 |
| sub-S10 | S10.mat | True | True | 69634 | 69634 | Cz | uV | 1e+07 | 5.9e-08 | 0.1 | 1e+06 | 1e-07 | 5.9e-08 | 5.9e-08 |
| sub-S11 | S11.mat | True | True | 69633 | 69633 | Cz | uV | 1e+07 | 5.9e-08 | 0.1 | 1e+06 | 1e-07 | 5.9e-08 | 5.9e-08 |
| sub-S12 | S12.mat | True | True | 69633 | 69633 | Cz | uV | 1e+07 | 5.9e-08 | 0.1 | 1e+06 | 1e-07 | 5.9e-08 | 5.9e-08 |
| sub-S13 | S13.mat | True | True | 69634 | 69634 | Cz | uV | 1e+07 | 5.9e-08 | 0.1 | 1e+06 | 1e-07 | 5.9e-08 | 5.9e-08 |
| sub-S14 | S14.mat | True | True | 69633 | 69633 | Cz | uV | 1e+07 | 5.9e-08 | 0.1 | 1e+06 | 1e-07 | 5.9e-08 | 5.9e-08 |
| sub-S16 | S16.mat | True | True | 69634 | 69634 | Cz | uV | 1e+07 | 5.9e-08 | 0.1 | 1e+06 | 1e-07 | 5.9e-08 | 5.9e-08 |
| sub-S17 | S17.mat | True | True | 69633 | 69633 | Cz | uV | 1e+07 | 5.9e-08 | 0.1 | 1e+06 | 1e-07 | 5.9e-08 | 5.9e-08 |
| sub-S18 | S18.mat | True | True | 69634 | 69634 | Cz | uV | 1e+07 | 5.9e-08 | 0.1 | 1e+06 | 1e-07 | 5.9e-08 | 5.9e-08 |
| sub-S19 | S19.mat | True | True | 69634 | 69634 | Cz | uV | 1e+07 | 5.9e-08 | 0.1 | 1e+06 | 1e-07 | 5.9e-08 | 5.9e-08 |
| sub-S20 | S20.mat | True | True | 69629 | 69629 | Cz | uV | 1e+07 | 6.0e-08 | 0.1 | 1e+06 | 1e-07 | 6.0e-08 | 6.0e-08 |
| sub-S21 | S21.mat | True | True | 69633 | 69633 | Cz | uV | 1e+07 | 5.9e-08 | 0.1 | 1e+06 | 1e-07 | 5.9e-08 | 5.9e-08 |
| sub-S22 | S22.mat | True | True | 69633 | 69633 | Cz | uV | 1e+07 | 5.9e-08 | 0.1 | 1e+06 | 1e-07 | 5.9e-08 | 5.9e-08 |
| sub-S23 | S23.mat | True | True | 69633 | 69633 | Cz | uV | 1e+07 | 5.9e-08 | 0.1 | 1e+06 | 1e-07 | 5.9e-08 | 5.9e-08 |
| sub-S26 | S26.mat | True | True | 69633 | 69633 | Cz | uV | 1e+07 | 5.9e-08 | 0.1 | 1e+06 | 1e-07 | 5.9e-08 | 5.9e-08 |
| sub-S27 | S27.mat | True | True | 69633 | 69633 | Cz | uV | 1e+07 | 5.9e-08 | 0.1 | 1e+06 | 1e-07 | 5.9e-08 | 5.9e-08 |
| sub-S28 | S28.mat | True | True | 69633 | 69633 | Cz | uV | 1e+07 | 5.9e-08 | 0.1 | 1e+06 | 1e-07 | 5.9e-08 | 5.9e-08 |
| sub-S29 | S29.mat | True | True | 69634 | 69634 | Cz | uV | 1e+07 | 5.9e-08 | 0.1 | 1e+06 | 1e-07 | 5.9e-08 | 5.9e-08 |
| sub-S30 | S30.mat | True | True | 69634 | 69634 | Cz | uV | 1e+07 | 6.0e-08 | 0.1 | 1e+06 | 1e-07 | 6.0e-08 | 6.0e-08 |
| sub-S31 | S31.mat | True | True | 69634 | 69634 | Cz | uV | 1e+07 | 5.9e-08 | 0.1 | 1e+06 | 1e-07 | 5.9e-08 | 5.9e-08 |
| sub-S32 | S32.mat | True | True | 69633 | 69633 | Cz | uV | 1e+07 | 5.9e-08 | 0.1 | 1e+06 | 1e-07 | 5.9e-08 | 5.9e-08 |
| sub-S33 | S33.mat | True | True | 69633 | 69633 | Cz | uV | 1e+07 | 5.9e-08 | 0.1 | 1e+06 | 1e-07 | 5.9e-08 | 5.9e-08 |
| sub-S34 | S34.mat | True | True | 69633 | 69633 | Cz | uV | 1e+07 | 5.9e-08 | 0.1 | 1e+06 | 1e-07 | 5.9e-08 | 5.9e-08 |
| sub-S36 | S36.mat | True | True | 69633 | 69633 | Cz | uV | 1e+07 | 5.9e-08 | 0.1 | 1e+06 | 1e-07 | 5.9e-08 | 5.9e-08 |
| sub-S37 | S37.mat | True | True | 69633 | 69633 | Cz | uV | 1e+07 | 5.9e-08 | 0.1 | 1e+06 | 1e-07 | 5.9e-08 | 5.9e-08 |
| sub-S38 | S38.mat | True | True | 69633 | 69633 | Cz | uV | 1e+07 | 5.9e-08 | 0.1 | 1e+06 | 1e-07 | 5.9e-08 | 5.9e-08 |
| sub-S39 | S39.mat | True | True | 69633 | 69633 | Cz | uV | 1e+07 | 6.0e-08 | 0.1 | 1e+06 | 1e-07 | 6.0e-08 | 6.0e-08 |
| sub-S40 | S40.mat | True | True | 69633 | 69633 | Cz | uV | 1e+07 | 5.9e-08 | 0.1 | 1e+06 | 1e-07 | 5.9e-08 | 5.9e-08 |
| sub-S41 | S41.mat | True | True | 69633 | 69633 | Cz | uV | 1e+07 | 5.9e-08 | 0.1 | 1e+06 | 1e-07 | 5.9e-08 | 5.9e-08 |
| sub-S42 | S42.mat | True | True | 69634 | 69634 | Cz | uV | 1e+07 | 6.0e-08 | 0.1 | 1e+06 | 1e-07 | 6.0e-08 | 6.0e-08 |
| sub-S43 | S43.mat | True | True | 69633 | 69633 | Cz | uV | 1e+07 | 5.9e-08 | 0.1 | 1e+06 | 1e-07 | 5.9e-08 | 5.9e-08 |
| sub-S44 | S44.mat | True | True | 69633 | 69633 | Cz | uV | 1e+07 | 5.9e-08 | 0.1 | 1e+06 | 1e-07 | 5.9e-08 | 5.9e-08 |
| sub-S45 | S45.mat | True | True | 69633 | 69633 | Cz | uV | 1e+07 | 5.9e-08 | 0.1 | 1e+06 | 1e-07 | 5.9e-08 | 5.9e-08 |

Relative deviations of 6e-8 are float32 rounding.

**Coverage.** 37 of 37 recordings, 37 of 37 upstream files, 37 of 37 `.eeg` annex keys, 37 of 37 `.vhdr`.
