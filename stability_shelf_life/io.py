"""CSV input handling and validation for stability data."""

from __future__ import annotations

import csv
import itertools
import math
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional

from .model import StabilityError

# ICH stability modelling needs at least three time points per batch so the
# regression retains positive residual degrees of freedom. A single batch is
# valid input at this layer; pooling validates the batch count separately.
MIN_TIMEPOINTS_PER_BATCH = 3
MIN_BATCHES = 1


#: Units encoded in the stability CSV column names, carried through to the
#: rendered report so every quantity is labelled unambiguously.
UNITS: Dict[str, str] = {
    "time": "months",
    "potency": "percent",
    "temperature": "°C",
}


@dataclass(frozen=True)
class StabilityBatch:
    batch_id: str
    times: List[float]
    values: List[float]


@dataclass(frozen=True)
class AcceleratedData:
    times: List[float]
    temperatures: List[float]
    values: List[float]
    batch_ids: Optional[List[str]] = None


def _open_csv(path: str):
    data_file = Path(path)
    if not data_file.exists():
        raise StabilityError(f"data file not found: {path}")
    try:
        handle = data_file.open("r", encoding="utf-8-sig", newline="")
    except OSError as exc:
        raise StabilityError(f"could not open data file: {exc}") from exc
    return handle


def _sniff_delimiter(sample: str) -> str:
    """Detect a comma, semicolon or tab delimiter from a header sample."""
    if not sample:
        return ","
    counts = {
        ",": sample.count(","),
        ";": sample.count(";"),
        "\t": sample.count("\t"),
    }
    delimiter = max(counts, key=counts.get)
    return delimiter if counts[delimiter] > 0 else ","


def _require_columns(fieldnames, required, path):
    if fieldnames is None:
        raise StabilityError(f"{path}: CSV header is missing")
    missing = set(required) - set(fieldnames)
    if missing:
        raise StabilityError(f"{path}: missing column(s): {', '.join(sorted(missing))}")


def load_stability_data(
    path: str, allow_replicates: bool = False
) -> Dict[str, StabilityBatch]:
    """Load single-condition stability data (ICH Q1E layout).

    Expected columns: ``time_months``, ``assay_percent``, ``batch_id``.
    Returns a mapping of batch id to time/value series.
    """
    with _open_csv(path) as handle:
        first_line = handle.readline()
        delimiter = _sniff_delimiter(first_line)
        lines = itertools.chain([first_line], handle) if first_line else handle
        reader = csv.DictReader(lines, delimiter=delimiter)
        _require_columns(reader.fieldnames, {"time_months", "assay_percent", "batch_id"}, path)

        data: Dict[str, List[List[float]]] = defaultdict(lambda: [[], []])
        for row_num, row in enumerate(reader, start=2):
            try:
                t = float(row["time_months"])
                v = float(row["assay_percent"])
            except (TypeError, ValueError) as exc:
                raise StabilityError(
                    f"{path} row {row_num}: non-numeric time or assay value"
                ) from exc

            batch_id = (row["batch_id"] or "").strip()
            if not batch_id:
                raise StabilityError(f"{path} row {row_num}: empty batch_id")
            if not (math.isfinite(t) and math.isfinite(v)):
                raise StabilityError(f"{path} row {row_num}: non-finite time or assay value")
            if t < 0:
                raise StabilityError(f"{path} row {row_num}: negative time")
            if v <= 0:
                raise StabilityError(f"{path} row {row_num}: assay value must be positive")

            data[batch_id][0].append(t)
            data[batch_id][1].append(v)

    if not data:
        raise StabilityError(f"{path}: no data rows found")

    result: Dict[str, StabilityBatch] = {}
    for batch_id, (times, values) in data.items():
        if len(set(times)) != len(times):
            if not allow_replicates:
                raise StabilityError(f"batch {batch_id}: duplicate time points")
            grouped: Dict[float, List[float]] = defaultdict(list)
            for t, v in zip(times, values):
                grouped[t].append(v)
            times = sorted(grouped)
            values = [
                sum(grouped[t]) / len(grouped[t]) for t in times
            ]
        if len(times) < MIN_TIMEPOINTS_PER_BATCH:
            raise StabilityError(
                f"batch {batch_id}: at least {MIN_TIMEPOINTS_PER_BATCH} "
                f"time points are required, found {len(times)}"
            )
        result[batch_id] = StabilityBatch(
            batch_id=batch_id, times=times, values=values
        )
    if len(result) < MIN_BATCHES:
        raise StabilityError(
            f"{path}: at least {MIN_BATCHES} batches are required, "
            f"found {len(result)}"
        )
    return result


def load_accelerated_data(path: str) -> AcceleratedData:
    """Load multi-temperature accelerated data (Arrhenius layout).

    Expected columns: ``temperature_c``, ``time_months``, ``potency``.
    """
    with _open_csv(path) as handle:
        first_line = handle.readline()
        delimiter = _sniff_delimiter(first_line)
        lines = itertools.chain([first_line], handle) if first_line else handle
        reader = csv.DictReader(lines, delimiter=delimiter)
        _require_columns(
            reader.fieldnames, {"temperature_c", "time_months", "potency"}, path
        )

        times: List[float] = []
        temperatures: List[float] = []
        values: List[float] = []
        batch_ids: List[str] = []
        has_batch = "batch_id" in (reader.fieldnames or [])
        for row_num, row in enumerate(reader, start=2):
            try:
                temp = float(row["temperature_c"])
                t = float(row["time_months"])
                v = float(row["potency"])
            except (TypeError, ValueError) as exc:
                raise StabilityError(
                    f"{path} row {row_num}: non-numeric value"
                ) from exc

            if not math.isfinite(temp):
                raise StabilityError(f"{path} row {row_num}: non-finite temperature")
            if temp <= -273.15:
                raise StabilityError(f"{path} row {row_num}: temperature below absolute zero")
            if not (math.isfinite(t) and math.isfinite(v)):
                raise StabilityError(f"{path} row {row_num}: non-finite time or assay value")
            if t < 0:
                raise StabilityError(f"{path} row {row_num}: negative time")
            if v <= 0:
                raise StabilityError(f"{path} row {row_num}: potency must be positive")

            if has_batch:
                batch_id = (row.get("batch_id") or "").strip()
                if not batch_id:
                    raise StabilityError(
                        f"{path} row {row_num}: empty batch_id"
                    )
                batch_ids.append(batch_id)

            times.append(t)
            temperatures.append(temp)
            values.append(v)

    if not times:
        raise StabilityError(f"{path}: no data rows found")
    return AcceleratedData(
        times=times,
        temperatures=temperatures,
        values=values,
        batch_ids=batch_ids if has_batch else None,
    )
