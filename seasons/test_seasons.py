from datetime import date, timedelta
from seasons import calculate_minutes, number_to_words


def test_calculate_minutes_one_year():
    today = date.today()
    one_year_ago = today - timedelta(days=365)
    result = calculate_minutes(one_year_ago)
    assert result in [525600, 527040]


def test_calculate_minutes_two_years():
    today = date.today()
    two_years_ago = today - timedelta(days=730)
    result = calculate_minutes(two_years_ago)
    assert result in [1051200, 1052640]  

def test_number_to_words_one_year():
    assert (
        number_to_words(525600)
        == "five hundred twenty-five thousand, six hundred"
    )
    assert (
        number_to_words(527040)
        == "five hundred twenty-seven thousand, forty"
    )


def test_number_to_words_two_years():
    assert (
        number_to_words(1051200)
        == "one million, fifty-one thousand, two hundred"
    )
    assert (
        number_to_words(1052640)
        == "one million, fifty-two thousand, six hundred forty"
    )


def test_invalid_format(monkeypatch, capsys):
    import seasons

    monkeypatch.setattr("builtins.input", lambda _: "01-01-2000")
    try:
        seasons.main()
    except SystemExit:
        captured = capsys.readouterr()
        assert "Invalid date format" in captured.out
