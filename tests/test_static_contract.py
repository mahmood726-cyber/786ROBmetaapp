from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]


def test_shiny_app_declares_expected_helpers_and_entrypoint():
    app = (ROOT / "app.R").read_text(encoding="utf-8")
    for token in (
        "get_domain_cols <- function",
        "convert_to_numeric <- function",
        "rob_summary <- function",
        "shinyApp(ui, server)",
    ):
        assert token in app


def test_sample_rob_inputs_are_parseable_csv():
    rob2 = pd.read_csv(ROOT / "samplerob2")
    robins = pd.read_csv(ROOT / "samplerobins")

    assert {"Study", "Overall", "Weight"}.issubset(rob2.columns)
    assert {"Study", "Overall", "Weight"}.issubset(robins.columns)
    assert len(rob2) >= 5
    assert len(robins) >= 5


def test_no_hardcoded_local_paths_in_runtime_app():
    app = (ROOT / "app.R").read_text(encoding="utf-8")
    forbidden = ("C" + ":/", "C" + ":\\", "D" + ":/", "D" + ":\\", "/Users/", "/home/")
    assert not any(marker in app for marker in forbidden)
