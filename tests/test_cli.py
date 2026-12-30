from grammalecte_dictionary_generator.cli import parse_args, main
import pytest
import sys
import os
import json
from pathlib import Path


def test_parse_args_empty(capsys):
    with pytest.raises(SystemExit) as exc_info:
        parse_args([])

    assert exc_info.value.code == 2
    assert "the following arguments are required: input" in capsys.readouterr().err


def test_parse_args_env_var_not_set(capsys):
    backup = os.getenv("GRAMMALECTE_DIR")
    os.environ["GRAMMALECTE_DIR"] = ""
    with pytest.raises(SystemExit) as exc_info:
        parse_args(["table.csv"])

    assert exc_info.value.code == 2
    assert (
        "error: The environnement variable $GRAMMALECTE_DIR is not defined and you did not specify --grammalecte-dir"
        in capsys.readouterr().err
    )

    try:
        parse_args(["table.csv", "--grammalecte-dir", "/some/path"])
    except Exception:
        pytest.fail("There should not be a parser error here.")
    # restore env
    os.environ["GRAMMALECTE_DIR"] = backup


def test_cli(monkeypatch, tmp_path):
    input_file = Path("tests/tables/ref.csv")
    output_file = Path(tmp_path / "dictionary.json")
    ref_file = Path("tests/tables/ref.json")

    if not os.getenv("GRAMMALECTE_DIR"):
        pytest.fail("GRAMMALECTE_DIR is not set")

    monkeypatch.setattr(
        sys, "argv", ["build_dictionary.py", str(input_file), str(output_file)]
    )

    assert main() == 0
    assert output_file.exists()

    expected = json.loads(output_file.read_text(encoding="utf-8"))
    generated = json.loads(ref_file.read_text(encoding="utf-8"))

    for field in expected:
        if field != "sDate":
            if field == "l2grams":
                assert sorted(generated[field]) == sorted(expected[field]), field
            else:
                assert generated[field] == expected[field], field
