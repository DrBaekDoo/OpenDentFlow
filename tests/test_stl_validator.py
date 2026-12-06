import struct
from pathlib import Path
from opendentflow.stl_validator import inspect_stl


def test_valid_binary_stl(tmp_path: Path):
    stl_file = tmp_path / "sample_crown.stl"
    header = b"OpenDentFlow Test STL".ljust(80, b"\x00")
    triangle_count = struct.pack("<I", 1)
    dummy_triangle = b"\x00" * 50
    stl_file.write_bytes(header + triangle_count + dummy_triangle)

    report = inspect_stl(stl_file)
    assert report.is_valid is True
    assert report.is_binary is True
    assert report.triangle_count == 1
