from factorial_app.__main__ import main


def test_cli_single_value(capsys):
    assert main(["5"]) == 0
    assert capsys.readouterr().out.strip() == "5! = 120"


def test_cli_sequence(capsys):
    assert main(["3", "--sequence"]) == 0
    assert capsys.readouterr().out.splitlines() == ["0! = 1", "1! = 1", "2! = 2", "3! = 6"]


def test_cli_negative_number(capsys):
    assert main(["-4"]) == 1
    assert "negative" in capsys.readouterr().err
