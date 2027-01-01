"""Tests for CSV input handling (stability_shelf_life.io)."""

import pytest

from stability_shelf_life.io import (
    UNITS,
    load_accelerated_data,
    load_stability_data,
)
from stability_shelf_life.model import StabilityError


def _write(path, text):
    path.write_text(text, encoding="utf-8")


def test_load_stability_data_multiple_batches(tmp_path):
    p = tmp_path / "data.csv"
    _write(
        p,
        "time_months,assay_percent,batch_id\n"
        "0,100.1,A01\n3,98.9,A01\n6,97.6,A01\n"
        "0,99.8,B02\n3,98.4,B02\n6,96.9,B02\n",
    )
    batches = load_stability_data(str(p))
    assert set(batches) == {"A01", "B02"}
    assert len(batches["A01"].times) == 3
    assert batches["B02"].values[0] == pytest.approx(99.8)


def test_load_stability_data_missing_column(tmp_path):
    p = tmp_path / "bad.csv"
    _write(p, "time_months,assay_percent\n0,100\n")
    with pytest.raises(StabilityError, match="missing column"):
        load_stability_data(str(p))


def test_load_stability_data_duplicate_time(tmp_path):
    p = tmp_path / "dup.csv"
    _write(p, "time_months,assay_percent,batch_id\n0,100,A01\n0,99,A01\n3,97,A01\n")
    with pytest.raises(StabilityError, match="duplicate"):
        load_stability_data(str(p))


def test_load_accelerated_data(tmp_path):
    p = tmp_path / "acc.csv"
    _write(
        p,
        "temperature_c,time_months,potency\n"
        "40,0,100\n40,3,97\n40,6,94\n"
        "50,0,100\n50,3,94\n50,6,88\n",
    )
    data = load_accelerated_data(str(p))
    assert len(data.times) == 6
    assert set(data.temperatures) == {40.0, 50.0}


def test_load_stability_data_rejects_non_finite(tmp_path):
    p = tmp_path / "nan.csv"
    p.write_text(
        "time_months,assay_percent,batch_id\n0,100,A01\n3,nan,A01\n6,97,A01\n",
        encoding="utf-8",
    )
    with pytest.raises(StabilityError, match="non-finite"):
        load_stability_data(str(p))


def test_load_accelerated_data_rejects_non_finite(tmp_path):
    p = tmp_path / "inf.csv"
    p.write_text(
        "temperature_c,time_months,potency\n40,0,100\n50,3,inf\n60,6,80\n",
        encoding="utf-8",
    )
    with pytest.raises(StabilityError, match="non-finite"):
        load_accelerated_data(str(p))


def test_load_stability_data_semicolon_delimited(tmp_path):
    p = tmp_path / "semicolon.csv"
    _write(
        p,
        "time_months;assay_percent;batch_id\n"
        "0;100.1;A01\n3;98.9;A01\n6;97.6;A01\n",
    )
    batches = load_stability_data(str(p))
    assert set(batches) == {"A01"}
    assert batches["A01"].times == [0.0, 3.0, 6.0]


def test_load_accelerated_data_tab_delimited(tmp_path):
    p = tmp_path / "tab.csv"
    _write(
        p,
        "temperature_c\ttime_months\tpotency\n"
        "40\t0\t100\n40\t3\t97\n50\t0\t100\n50\t3\t94\n",
    )
    data = load_accelerated_data(str(p))
    assert len(data.times) == 4
    assert set(data.temperatures) == {40.0, 50.0}


def test_load_stability_data_rejects_too_few_timepoints(tmp_path):
    p = tmp_path / "short.csv"
    _write(
        p,
        "time_months,assay_percent,batch_id\n"
        "0,100,A01\n3,97,A01\n",
    )
    with pytest.raises(StabilityError, match="at least 3"):
        load_stability_data(str(p))


def test_load_accelerated_data_accepts_optional_batch_id(tmp_path):
    p = tmp_path / "acc_batch.csv"
    _write(
        p,
        "temperature_c,time_months,potency,batch_id\n"
        "40,0,100,A01\n40,3,97,A01\n40,6,94,A01\n"
        "50,0,100,A01\n50,3,94,A01\n50,6,88,A01\n"
        "40,0,99,B02\n40,3,96,B02\n40,6,93,B02\n"
        "50,0,99,B02\n50,3,93,B02\n50,6,87,B02\n",
    )
    data = load_accelerated_data(str(p))
    assert data.batch_ids is not None
    assert len(data.batch_ids) == len(data.times)
    by_batch = {}
    for batch_id, t in zip(data.batch_ids, data.times):
        by_batch.setdefault(batch_id, []).append(t)
    assert set(by_batch) == {"A01", "B02"}
    assert by_batch["A01"] == [0.0, 3.0, 6.0, 0.0, 3.0, 6.0]


def test_load_accelerated_data_without_batch_id_has_none(tmp_path):
    p = tmp_path / "acc_no_batch.csv"
    _write(
        p,
        "temperature_c,time_months,potency\n"
        "40,0,100\n40,3,97\n40,6,94\n",
    )
    data = load_accelerated_data(str(p))
    assert data.batch_ids is None


def test_units_name_months_percent_temperature():
    assert UNITS["time"] == "months"
    assert UNITS["potency"] == "percent"
    assert UNITS["temperature"] == "°C"


def test_report_names_units():
    from stability_shelf_life.report import render_html_report

    document = render_html_report(
        {"limit": 90.0, "batches": [], "slope_difference": []}
    )
    assert "months" in document
    assert "percent" in document


def test_load_stability_data_streams_without_seeking(tmp_path, monkeypatch):
    from stability_shelf_life import io as io_module

    p = tmp_path / "big.csv"
    rows = ["time_months,assay_percent,batch_id"]
    for i in range(1000):
        rows.append(f"{i},100.0,A01")
    p.write_text("\n".join(rows) + "\n", encoding="utf-8")

    seeks = {"count": 0}

    class CountingFile:
        def __init__(self, handle):
            self._handle = handle

        def readline(self, *args):
            return self._handle.readline(*args)

        def seek(self, *args):
            seeks["count"] += 1
            return self._handle.seek(*args)

        def __iter__(self):
            return iter(self._handle)

        def __enter__(self):
            return self

        def __exit__(self, *args):
            return self._handle.__exit__(*args)

    def patched_open(path):
        handle = open(path, "r", encoding="utf-8-sig", newline="")
        return CountingFile(handle)

    monkeypatch.setattr(io_module, "_open_csv", patched_open)
    batches = load_stability_data(str(p))
    assert seeks["count"] == 0
    assert len(batches["A01"].times) == 1000


def test_load_stability_data_large_file_result_unchanged(tmp_path):
    p = tmp_path / "large.csv"
    rows = ["time_months,assay_percent,batch_id"]
    for i in range(500):
        rows.append(f"{i},{100.0 - i * 0.01:.2f},A01")
    p.write_text("\n".join(rows) + "\n", encoding="utf-8")
    batches = load_stability_data(str(p))
    assert len(batches["A01"].times) == 500
    assert batches["A01"].times[0] == 0.0
    assert batches["A01"].times[-1] == 499.0
    assert batches["A01"].values[0] == pytest.approx(100.0)


def test_load_stability_data_averages_replicates_with_flag(tmp_path):
    p = tmp_path / "replicates.csv"
    _write(
        p,
        "time_months,assay_percent,batch_id\n"
        "0,100,A01\n0,99,A01\n3,97,A01\n6,94,A01\n",
    )
    with pytest.raises(StabilityError, match="duplicate"):
        load_stability_data(str(p))
    batches = load_stability_data(str(p), allow_replicates=True)
    batch = batches["A01"]
    assert batch.times == [0.0, 3.0, 6.0]
    assert batch.values[0] == pytest.approx(99.5)
    assert batch.values[1] == pytest.approx(97.0)
    assert batch.values[2] == pytest.approx(94.0)
