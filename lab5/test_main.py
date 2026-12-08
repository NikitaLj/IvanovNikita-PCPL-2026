from unittest.mock import patch

from main import main, read_float

def test_console_output_for_two_roots(capsys):
    main(["1", "0", "-1"])
    output = capsys.readouterr().out
    assert "Действительные корни:" in output
    assert "-1.0" in output
    assert "1.0" in output

def test_bad_cli_value_reprompt_with_mock(capsys):
    # Mock заменяет вызов input и моделирует повторный ввод после ошибки.
    with patch("builtins.input", side_effect=["2.5"]) as mock_input:
        result = read_float("A", "не число")

    assert result == 2.5
    mock_input.assert_called_once_with("Введите коэффициент A: ")
    assert "Некорректное значение A: не число" in capsys.readouterr().out

def test_invalid_input_then_valid_with_mock():
    with patch("builtins.input", side_effect=["ошибка", "3"]) as mock_input:
        result = read_float("B")

    assert result == 3.0
    assert mock_input.call_count == 2
