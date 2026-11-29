from .generator import random_series, sine_series, trend_series
from .io_file import load_series_auto, load_series_csv, load_series_txt
from .io_json import load_series_json, save_series_json
from .moving_average import (
    benchmark_moving_average,
    centered_moving_average,
    exponential_moving_average,
    simple_moving_average,
    simple_moving_average_deque,
)
from .stats import mean, median, spread, summarize
__all__ = [
    "random_series",
    "sine_series",
    "trend_series",
    "mean",
    "median",
    "spread",
    "summarize",
    "simple_moving_average",
    "simple_moving_average_deque",
    "centered_moving_average",
    "exponential_moving_average",
    "benchmark_moving_average",
    "save_series_json",
    "load_series_json",
    "load_series_txt",
    "load_series_csv",
    "load_series_auto",
]
__version__ = "1.1.0"
