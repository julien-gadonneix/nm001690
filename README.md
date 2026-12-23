[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm001690-blue)](https://doi.org/10.82901/nemar.nm001690)

# EEG at wakeful rest (Karvat et al., 2025)

Processed (derivative) single-channel EEG: one continuous eyes-closed wakeful-rest recording of the Cz electrode from each of 37 volunteers, converted to BIDS from the figshare record "EEG at wakeful rest" by Golan Karvat, Nir Ofir and Ayelet Landau (version v1, https://doi.org/10.6084/m9.figshare.29519639.v1, CC-BY-4.0). The upstream record is "Dataset II" of Karvat, Crespo-Garcia, Vishne, Anderson and Landau, "Universal rhythmic architecture uncovers distinct modes of neural dynamics" (preprint https://doi.org/10.1101/2024.12.05.627113; published as "Universal rhythmic architecture uncovers two modes of neural dynamics", https://doi.org/10.1038/s41467-026-73553-8).

## What is included
- 37 recordings, `sub-S02` ... `sub-S45`, task `eyesclosedrest` (wakeful rest with eyes closed), 512 Hz, one channel (Cz), each about 136 s; total 1.398 h measured from the sample counts. The `S<number>` label is the participant number in the upstream file name (`S<number>.mat`); the upstream numbers run from 2 to 45 with gaps, and 37 files are present, matching the 37 participants the paper reports for Datasets I-II after exclusions (45 were originally recorded).
- Every upstream file in the record was converted; none was omitted. The record holds no other files.
- Data are BrainVision `.eeg/.vhdr/.vmrk`, binary float32, microvolts (the unit given in the upstream header). Samples are the upstream double-precision values multiplied by 10^7 and written as float32; the header resolution (0.0000001 µV) scales them back to the upstream microvolts. No resampling or filtering was applied by the conversion.
- `derivatives/neuralreport/` holds an automated quality-control report generated during curation; it is not upstream data.

## Processing state of the source (why this is a derivative)
The upstream files are FieldTrip `raw` structures holding only the Cz channel, already demeaned (the processing history stored in the file shows a demean step) and, per the paper's Methods for Datasets I-III, re-referenced offline to the average of the earlobe electrodes. The deposit does not state whether other filters were applied before export; the stored configuration lists no high-pass, low-pass, band-pass or notch filter at the export step. The original continuous 66-channel recordings are not in the record.

## Acquisition (from the paper, Datasets I-III)
Sampled at 512 Hz with a g.tec g.GAMMAcap and g.HIamp amplifier (62 scalp electrodes plus two active earlobe electrodes). The deposited sampling rate is also 512 Hz. Power-line frequency, ground and hardware filters are not stated in the record and are marked n/a. The recordings contain no event markers, so there are no `events.tsv` files.

## Participants
37 participants (paper, Datasets I-II: 27 women, 10 men; age 22.9 +/- 2.6 years). The files carry no per-participant demographics, so `participants.tsv` lists only the participant label and source file name.

## Ethics
The paper states for Datasets I-III: "All procedures were approved by the institutional review board of the Hebrew University of Jerusalem, and participants provided informed consent." The same sentence is recorded in `EthicsApprovals`.

## Licence
CC-BY-4.0, as on the figshare record (DataCite rights: Creative Commons Attribution 4.0 International). See `LICENSE`.
