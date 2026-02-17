from pathlib import Path

from app.analyzer import summarize_codebase


def test_summarize_codebase_with_files(tmp_path: Path) -> None:
    src = tmp_path / "src"
    src.mkdir()
    (src / "service.py").write_text("print('ok')")

    summary = summarize_codebase(str(tmp_path))

    assert "빠른 이해 지도" in summary.title
    assert any("src" in item for item in summary.one_page_map)
    assert any("service" in item for item in summary.glossary)
