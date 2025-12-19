import subprocess
import sys
import tempfile
from pathlib import Path


def run_program(input_text):
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        output_path = tmp.name

    result = subprocess.run(
        [sys.executable, "src/main.py", "--output", output_path],
        input=input_text,
        text=True,
        capture_output=True
    )

    xml = ""
    if Path(output_path).exists():
        xml = Path(output_path).read_text()
        Path(output_path).unlink()

    return result.returncode, result.stderr, xml


def test_number():
    code, err, xml = run_program("42")
    assert "<number>42.0</number>" in xml


def test_array():
    code, err, xml = run_program("[1, 2, 3]")
    assert "<array>" in xml
    assert xml.count("<number>") == 3


def test_nested_array():
    code, err, xml = run_program("[1, [2, 3], 4]")
    assert xml.count("<array>") == 2


def test_constants():
    code, err, xml = run_program("(def x 5)\n[1, $(x)]")
    assert "<number>5.0</number>" in xml


def test_undefined_constant():
    code, err, xml = run_program("$(x)")
    assert code != 0 or "Undefined constant" in err
