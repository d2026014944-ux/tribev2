from pathlib import Path


def test_claude_md_exists_with_akita_way_sections() -> None:
    content = Path("CLAUDE.MD").read_text(encoding="utf-8")
    assert "Disciplina > Intuição" in content
    assert "Segurança e Isolamento" in content
    assert "Checklist obrigatório antes de deploy" in content


def test_dockerfile_installs_project() -> None:
    content = Path("Dockerfile").read_text(encoding="utf-8")
    assert "pip install -e ." in content
    assert "ffmpeg" in content


def test_ci_workflow_runs_compile_and_pytest() -> None:
    content = Path(".github/workflows/ci.yml").read_text(encoding="utf-8")
    assert "python -m compileall tribev2" in content
    assert "pytest -q" in content
