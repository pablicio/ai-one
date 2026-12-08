# Sunshare Co-op true-up

The credit true-up of the three plants, from the raw data to
GED's file. Version 0.3.0.

## Every month, by the 5th

1. Copy the new inverter and GED files into
   `data/raw/`, in the same folders as the others.
2. Open the container's terminal in the project folder.
3. Update the manifest: `python raw_manifest.py`.
4. Run: `sh run.sh YYYY-MM` (the month that just ended).
5. Check the last line: it has to be `INFO    done`.
6. Send `results/YYYY-MM/ged_submission_YYYY-MM.csv` through
   GED's portal and staple the protocol to the printed log.

## If ERROR appears

- `changed:` a raw file changed after the manifest.
  Don't touch anything and tell Tainá.
- `changed columns`: a manufacturer changed the format.
  Don't send anything and tell Tainá.
- a test failed (`F` on the dots line): don't send anything.

## Where each thing is

- `trueup/`: the package, with the rules; `tests/`: the tests.
- `trueup.toml`: folders and rate (the rate changes in January).
- `results/YYYY-MM/`: submission, source and log of each month.
- `experiments/log.csv`: the rule comparisons.
