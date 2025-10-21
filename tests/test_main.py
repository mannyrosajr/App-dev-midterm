import pytest
from unittest.mock import patch
from src.main import main

@patch('src.main.get_random_joke')
def test_main_random_success(mock_get_joke, capsys, monkeypatch):
    """
    Tests the CLI's successful output for the 'random' command.
    """
    # Configure the mock to return a specific joke
    mock_get_joke.return_value = "Chuck Norris is the reason Waldo is hiding."

    # Use monkeypatch to simulate command-line arguments
    monkeypatch.setattr('sys.argv', ['main.py', 'random'])

    # Run the main function
    main()

    # Capture the output
    captured = capsys.readouterr()
    
    # Assert that the correct joke was printed to stdout
    assert "Chuck Norris is the reason Waldo is hiding." in captured.out

@patch('src.main.get_random_joke')
def test_main_random_failure(mock_get_joke, capsys, monkeypatch):
    """
    Tests the CLI's error output for the 'random' command.
    """
    # Configure the mock to raise an exception
    mock_get_joke.side_effect = Exception("API is unavailable")

    # Use monkeypatch to simulate command-line arguments
    monkeypatch.setattr('sys.argv', ['main.py', 'random'])

    # Run the main function and check for sys.exit
    with pytest.raises(SystemExit) as e:
        main()
    
    # Assert that the exit code is 1
    assert e.type == SystemExit
    assert e.value.code == 1

    # Capture the output
    captured = capsys.readouterr()

    # Assert that the correct error message was printed to stdout
    assert "Error: API is unavailable" in captured.out

@patch('src.main.get_categories')
def test_main_categories_success(mock_get_categories, capsys, monkeypatch):
    """
    Tests the CLI's successful output for the 'categories' command.
    """
    mock_get_categories.return_value = ["dev", "food", "sport"]
    monkeypatch.setattr('sys.argv', ['main.py', 'categories'])
    main()
    captured = capsys.readouterr()
    assert "Available Categories:" in captured.out
    assert "- dev" in captured.out
    assert "- food" in captured.out
    assert "- sport" in captured.out

@patch('src.main.get_categories')
def test_main_categories_failure(mock_get_categories, capsys, monkeypatch):
    """
    Tests the CLI's error output for the 'categories' command.
    """
    mock_get_categories.side_effect = Exception("API is down")
    monkeypatch.setattr('sys.argv', ['main.py', 'categories'])
    with pytest.raises(SystemExit) as e:
        main()
    assert e.type == SystemExit
    assert e.value.code == 1
    captured = capsys.readouterr()
    assert "Error: API is down" in captured.out

@patch('src.main.search_jokes')
def test_main_search_success(mock_search_jokes, capsys, monkeypatch):
    """
    Tests the CLI's successful output for the 'search' command.
    """
    mock_search_jokes.return_value = ["Chuck Norris can search."]
    monkeypatch.setattr('sys.argv', ['main.py', 'search', 'anything'])
    main()
    captured = capsys.readouterr()
    assert "Found 1 joke(s) for query: 'anything'" in captured.out
    assert "1. Chuck Norris can search." in captured.out

@patch('src.main.search_jokes')
def test_main_search_no_results(mock_search_jokes, capsys, monkeypatch):
    """
    Tests the CLI's output for a search with no results.
    """
    mock_search_jokes.return_value = []
    monkeypatch.setattr('sys.argv', ['main.py', 'search', 'nothing'])
    main()
    captured = capsys.readouterr()
    assert "No jokes found for query: 'nothing'" in captured.out

@patch('src.main.search_jokes')
def test_main_search_failure(mock_search_jokes, capsys, monkeypatch):
    """
    Tests the CLI's error output for the 'search' command.
    """
    mock_search_jokes.side_effect = Exception("API is down")
    monkeypatch.setattr('sys.argv', ['main.py', 'search', 'fail'])
    with pytest.raises(SystemExit) as e:
        main()
    assert e.type == SystemExit
    assert e.value.code == 1
    captured = capsys.readouterr()
    assert "Error: API is down" in captured.out

def test_main_no_command(capsys, monkeypatch):
    """
    Tests that the CLI prints help when no command is given.
    """
    # Use monkeypatch to simulate no command-line arguments
    monkeypatch.setattr('sys.argv', ['main.py'])

    # Run the main function and check for sys.exit
    with pytest.raises(SystemExit) as e:
        main()

    # Assert that the exit code is 1
    assert e.type == SystemExit
    assert e.value.code == 1

    # Capture the output
    captured = capsys.readouterr()

    # Assert that the help message was printed to stderr
    assert "usage: main.py [-h] {random,categories,search} ..." in captured.err
