# Blocked items

Moved here after three failed attempts. Fix the item (or split it) and move it
back to BACKLOG.md to retry.
- `q1e-residual-diagnostics` Wire the existing residual diagnostics into the Q1E report. Acceptance: the report exposes residual normality and runs-test results, covered by a test. Demo: `python main.py q1e --input examples/stability_data.csv --limit 90 --diagnostics`. Files: main.py, stability_shelf_life/report.py, tests/test_report.py
  blocked: 3 attempts failed (2026-10-20)
- `q1e-outlier-diagnostic` Flag outlier points in the Q1E fit. Acceptance: a synthetic outlier is flagged and the report lists it; a test covers the flag. Demo: `python main.py q1e --input examples/stability_data.csv --limit 90 --diagnostics`. Files: main.py, stability_shelf_life/model.py, tests/test_model.py
  blocked: 3 attempts failed (2026-10-20)
- `q1e-pooling-cli` Expose the existing batch pooling as `--pool-batches`. Acceptance: the flag returns a pooled estimate and per-batch results still print; a test covers both. Demo: `python main.py q1e --input examples/stability_data.csv --limit 90 --pool-batches`. Files: main.py, stability_shelf_life/pooling.py, tests/test_pooling.py
  blocked: 3 attempts failed (2026-10-20)
- `q1e-confidence-band-cli` Expose the existing ASCII confidence band as `--plot`. Acceptance: the command renders the band for every batch and a test checks the output contains the limit line. Demo: `python main.py q1e --input examples/stability_data.csv --limit 90 --plot`. Files: main.py, stability_shelf_life/ascii_plot.py, tests/test_ascii_plot.py
  blocked: 3 attempts failed (2026-10-22)
- `q1e-forced-model` Add `--model {auto,zero,first}`. Acceptance: forcing a model changes the fit and is reported; a test covers auto and forced. Demo: `python main.py q1e --input examples/stability_data.csv --limit 90 --model first`. Files: main.py, tests/test_cli.py
  blocked: 3 attempts failed (2026-10-28)
- `q1e-extrapolation-warning` Warn when shelf life exceeds the study duration. Acceptance: a short study triggers the warning and a long one does not; tested. Demo: `python main.py q1e --input examples/stability_data.csv --limit 90`. Files: main.py, stability_shelf_life/report.py, tests/test_report.py
  blocked: 3 attempts failed (2026-10-28)
- `q1e-parameter-validation` Validate limits and potency ranges. Acceptance: out-of-range limits raise a clear StabilityError and are tested. Demo: `python main.py q1e --input examples/stability_data.csv --limit 150`. Files: stability_shelf_life/io.py, tests/test_io.py
  blocked: 3 attempts failed (2026-10-29)
- `q1e-error-codes` Add stable error codes to StabilityError. Acceptance: each validation error carries a code and a test asserts the code. Demo: `python main.py q1e --input examples/stability_data.csv --limit 150`. Files: stability_shelf_life/io.py, tests/test_io.py
  blocked: 3 attempts failed (2026-10-29)
- `q1e-decision-tree` Add an ICH Q1E decision summary to the report. Acceptance: the report states the decision (accept/reject/extrapolate) with reasons; tested. Demo: `python main.py q1e --input examples/stability_data.csv --limit 90 --json`. Files: stability_shelf_life/report.py, tests/test_report.py
  blocked: 3 attempts failed (2026-11-03)
- `q1a-significant-change` Implement ICH Q1A(R2) significant-change logic. Acceptance: a significant change is detected from the slope comparison and reported; tested. Demo: `python main.py q1e --input examples/stability_data.csv --limit 90 --significant-change`. Files: stability_shelf_life/model.py, tests/test_model.py
  blocked: 3 attempts failed (2026-11-03)
- `storage-zone-presets` Add storage-zone presets (I–IVb). Acceptance: `--zone IVb` selects the correct long-term and accelerated conditions; tested. Demo: `python main.py q1e --input examples/stability_data.csv --zone IVb`. Files: main.py, tests/test_cli.py
  blocked: 3 attempts failed (2026-11-03)
- `intermediate-condition` Support an intermediate storage condition. Acceptance: the intermediate condition is parsed and reported; tested. Demo: `python main.py q1e --input examples/stability_data.csv --condition intermediate`. Files: stability_shelf_life/io.py, tests/test_io.py
  blocked: 3 attempts failed (2026-11-06)
- `arrhenius-rate-ci` Add confidence intervals to Arrhenius predictions. Acceptance: the rate CI is finite and narrower with more points; tested. Demo: `python main.py arrhenius --input examples/accelerated_data.csv --storage-temp 25 --json`. Files: stability_shelf_life/model.py, tests/test_model.py
  blocked: 3 attempts failed (2026-11-09)
- `arrhenius-zero-order` Support zero-order accelerated kinetics. Acceptance: the zero-order path matches a known rate and is tested. Demo: `python main.py arrhenius --input examples/accelerated_data.csv --storage-temp 25 --model zero`. Files: stability_shelf_life/model.py, tests/test_model.py
  blocked: 3 attempts failed (2026-11-09)
- `overall-batch-shelf-life` Report one regulatory shelf life across batches. Acceptance: the overall value is the minimum lower bound and is tested. Demo: `python main.py q1e --input examples/stability_data.csv --limit 90 --overall`. Files: stability_shelf_life/pooling.py, stability_shelf_life/report.py, tests/test_pooling.py
  blocked: 3 attempts failed (2026-11-11)
- `q1e-storage-zone-report` Include the storage zone and conditions in the report. Acceptance: the JSON names the zone and both conditions; tested. Demo: `python main.py q1e --input examples/stability_data.csv --zone II --json`. Files: stability_shelf_life/report.py, tests/test_report.py
  blocked: 3 attempts failed (2026-11-11)
- `q1e-data-summary` Add per-batch descriptive statistics before fitting. Acceptance: n, mean, SD, min and max are printed per batch; tested. Demo: `python main.py q1e --input examples/stability_data.csv --limit 90`. Files: stability_shelf_life/report.py, tests/test_report.py
  blocked: 3 attempts failed (2026-11-11)
- `q1e-model-comparison` Report AIC/BIC for zero- and first-order fits. Acceptance: both criteria are reported and the selected model is the lower AIC; tested. Demo: `python main.py q1e --input examples/stability_data.csv --limit 90 --json`. Files: stability_shelf_life/model.py, tests/test_model.py
  blocked: 3 attempts failed (2026-11-12)
- `q1e-ci-level` Make the confidence level configurable. Acceptance: `--confidence 0.90` changes the bound and is tested against 0.95. Demo: `python main.py q1e --input examples/stability_data.csv --limit 90 --confidence 0.90`. Files: stability_shelf_life/model.py, tests/test_model.py
  blocked: 3 attempts failed (2026-11-12)
- `q1e-weighted-regression` Add optional regression weights. Acceptance: weights change the fit as expected and are tested. Demo: `python main.py q1e --input examples/stability_data.csv --limit 90 --weights 1,2,1,1`. Files: stability_shelf_life/model.py, tests/test_model.py
  blocked: 3 attempts failed (2026-11-12)
- `q1e-lack-of-fit` Add a lack-of-fit test for the kinetic model. Acceptance: a curved synthetic series is flagged and a linear one is not; tested. Demo: `python main.py q1e --input examples/stability_data.csv --limit 90 --diagnostics`. Files: stability_shelf_life/model.py, tests/test_model.py
  blocked: 3 attempts failed (2026-11-13)
- `q1e-locale-decimals` Accept comma decimal separators. Acceptance: a comma-decimal CSV loads correctly and is tested. Demo: `python main.py q1e --input examples/stability_data_comma.csv --limit 90`. Files: stability_shelf_life/io.py, tests/test_io.py
  blocked: 3 attempts failed (2026-11-16)
- `audit-metadata` Add audit metadata to every JSON report. Acceptance: version, timestamp, input hash and CLI parameters are present; tested. Demo: `python main.py q1e --input examples/stability_data.csv --limit 90 --json`. Files: stability_shelf_life/report.py, tests/test_report.py
  blocked: 3 attempts failed (2026-11-16)
- `markdown-export` Add `--format markdown`. Acceptance: the report renders a valid Markdown table and is tested. Demo: `python main.py q1e --input examples/stability_data.csv --limit 90 --format markdown`. Files: stability_shelf_life/report.py, tests/test_report.py
  blocked: 3 attempts failed (2026-11-17)
- `csv-export` Add `--format csv`. Acceptance: the report emits one row per batch with the expected columns; tested. Demo: `python main.py q1e --input examples/stability_data.csv --limit 90 --format csv`. Files: stability_shelf_life/report.py, tests/test_report.py
  blocked: 3 attempts failed (2026-11-17)
- `html-provenance` Add provenance to the HTML report. Acceptance: the HTML names the tool version, input and parameters; tested. Demo: `python main.py q1e --input examples/stability_data.csv --limit 90 --format html`. Files: stability_shelf_life/report.py, tests/test_report.py
  blocked: 3 attempts failed (2026-11-17)
- `arrhenius-table` Add an Arrhenius summary table. Acceptance: the table lists temperature, rate and predicted shelf life; tested. Demo: `python main.py arrhenius --input examples/accelerated_data.csv --storage-temp 25 --format markdown`. Files: stability_shelf_life/report.py, tests/test_report.py
  blocked: 3 attempts failed (2026-11-18)
- `q1e-table-provenance` Add provenance to the Q1A/Q1E summary table. Acceptance: the table names the source file and parameters; tested. Demo: `python main.py q1e --input examples/stability_data.csv --limit 90 --format markdown`. Files: stability_shelf_life/report.py, tests/test_report.py
  blocked: 3 attempts failed (2026-11-18)
- `report-diagnostics` Include residual diagnostics in every output format. Acceptance: text, JSON and Markdown carry the diagnostics; tested. Demo: `python main.py q1e --input examples/stability_data.csv --limit 90 --diagnostics --json`. Files: stability_shelf_life/report.py, tests/test_report.py
  blocked: 3 attempts failed (2026-11-18)
- `report-outliers` Include outlier flags in every output format. Acceptance: flagged points appear in text, JSON and Markdown; tested. Demo: `python main.py q1e --input examples/stability_data.csv --limit 90 --diagnostics --json`. Files: stability_shelf_life/report.py, tests/test_report.py
  blocked: 3 attempts failed (2026-11-19)
- `report-pooling` Include the pooling section in every output format. Acceptance: the pooled decision appears in text, JSON and Markdown; tested. Demo: `python main.py q1e --input examples/stability_data.csv --limit 90 --pool-batches --json`. Files: stability_shelf_life/report.py, tests/test_report.py
  blocked: 3 attempts failed (2026-11-19)
- `py-typed` Add the `py.typed` marker. Acceptance: the package ships `py.typed` and the packaging test checks it. Demo: `python -c "import stability_shelf_life, pathlib; print(pathlib.Path(stability_shelf_life.__file__).with_name('py.typed').exists())"`. Files: pyproject.toml, stability_shelf_life/py.typed
  blocked: 3 attempts failed (2026-11-20)
- `performance-fit-cache` Cache repeated fits within a run. Acceptance: a repeated fit returns the cached result and the test asserts it. Demo: `python main.py q1e --input examples/stability_data.csv --limit 90 --limit 95`. Files: stability_shelf_life/model.py, tests/test_model.py
  blocked: 3 attempts failed (2026-12-18)
- `error-messages` Make validation errors actionable. Acceptance: each error names the file, row, column and expected value; tested. Demo: `python main.py q1e --input examples/stability_data.csv --limit 150`. Files: stability_shelf_life/io.py, tests/test_io.py
  blocked: 3 attempts failed (2026-12-21)
- `q1e-batch-label` Add human-readable batch labels to output. Acceptance: labels appear in text and JSON and fall back to batch_id; tested. Demo: `python main.py q1e --input examples/stability_data.csv --limit 90 --json`. Files: stability_shelf_life/report.py, tests/test_report.py
  blocked: 3 attempts failed (2026-12-21)
- `readme-showcase-q1` Refresh the showcase section with the quarter's new commands. Acceptance: the section lists the month 1–3 commands and is checked by a test. Demo: `grep -q "What shipped this quarter" README.md`. Files: README.md, tests/test_readme.py
  blocked: 3 attempts failed (2026-12-22)
- `q1e-aic-bic-report` Expose AIC/BIC per kinetic model in q1e JSON and text. Acceptance: every model entry includes finite aic and bic fields and text prints them; a CLI test asserts both. Demo: `python main.py q1e --input examples/stability_data.csv --limit 90 --json`. Files: main.py, tests/test_cli.py — GMP reviewers need the model-selection rationale, not just the chosen model.
  blocked: 3 attempts failed (2026-12-22)
- `q1e-round-down-months` Add --round-down to floor shelf-life bounds to whole months. Acceptance: reported lower bound is integer months and not greater than the analytic bound; a CLI test asserts it. Demo: `python main.py q1e --input examples/stability_data.csv --limit 90 --round-down --json`. Files: main.py, tests/test_cli.py — Conservative expiry-date rounding is a common GMP reporting convention.
  blocked: 3 attempts failed (2026-12-30)
- `q1e-forced-model` Add --model to force zero- or first-order kinetics. Acceptance: --model zero-order selects zero-order even when AIC prefers first-order; a CLI test asserts the choice. Demo: `python main.py q1e --input examples/stability_data.csv --limit 90 --model zero-order --json`. Files: main.py, tests/test_cli.py — Sponsors may need to match a pre-specified kinetic model independent of AIC.
  blocked: 3 attempts failed (2026-12-30)
- `q1e-table-bootstrap` Add the bootstrap lower bound to the --table summary. Acceptance: with --bootstrap the table header includes Bootstrap lower (months) and rows are numeric; a CLI test asserts it. Demo: `python main.py q1e --input examples/stability_data.csv --limit 90 --bootstrap 50 --table summary.txt`. Files: main.py, tests/test_cli.py — The summary table is the most shared artefact but lacks the robustness check.
  blocked: 3 attempts failed (2026-12-31)
- `q1e-ascii-plot-cli` Add --ascii-plot to print the confidence-band plot. Acceptance: stdout contains a fitted-line row and the limit label; a CLI test checks both. Demo: `python main.py q1e --input examples/stability_data.csv --limit 90 --ascii-plot`. Files: main.py, tests/test_cli.py — The renderer exists but cannot be reached from the CLI.
  blocked: 3 attempts failed (2026-12-31)
- `q1e-markdown-report` Add --markdown to write a Markdown report. Acceptance: the file starts with an ICH Q1E heading and contains a shelf-life table; a CLI test parses it. Demo: `python main.py q1e --input examples/stability_data.csv --limit 90 --markdown report.md`. Files: main.py, tests/test_cli.py — Markdown reports paste cleanly into review records and issue trackers.
  blocked: 3 attempts failed (2026-12-31)
- `q1e-pool-alpha-cli` Add --pool-alpha to configure the ICH Q1E pooling threshold. Acceptance: the JSON pooling section echoes the configured alpha and a CLI test verifies it. Demo: `python main.py q1e --input examples/stability_data.csv --limit 90 --pool-batches --pool-alpha 0.10 --json`. Files: main.py, tests/test_cli.py — The pooling cutoff is fixed at 0.25 even though study teams sometimes pre-specify it.
  blocked: 3 attempts failed (2027-01-01)
- `q1e-slope-alpha-cli` Add --slope-alpha to configure the batch slope-difference threshold. Acceptance: the JSON slope_difference entry echoes the configured alpha; a CLI test verifies it. Demo: `python main.py q1e --input examples/stability_data.csv --limit 90 --slope-alpha 0.10 --json`. Files: main.py, tests/test_cli.py — The slope test convention is fixed at 0.05 and should be explicit for GMP review.
  blocked: 3 attempts failed (2027-01-01)
