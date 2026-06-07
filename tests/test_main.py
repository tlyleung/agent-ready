import pytest

from agent_ready.main import main


def test_main_prints_greeting(capsys: pytest.CaptureFixture[str]) -> None:
    """main() writes the greeting to stdout."""
    main()

    captured = capsys.readouterr()
    assert captured.out == "Hello World!\n"
