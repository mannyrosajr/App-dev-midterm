import pytest
import requests
from unittest.mock import patch, MagicMock
from src.api import get_random_joke, get_categories, search_jokes

@patch('src.api.requests.get')
def test_get_random_joke_success(mock_get):
    """
    Tests successful fetching of a random joke.
    """
    # Configure the mock to simulate a successful API response
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        'icon_url': 'https://assets.chucknorris.host/img/avatar/chuck-norris.png',
        'id': 'sP0m5oBwR_i92V3Sg2-ihA',
        'url': '',
        'value': 'Chuck Norris can kill two stones with one bird.'
    }
    mock_get.return_value = mock_response

    # Call the function
    joke = get_random_joke()

    # Assert that the function returns the correct joke
    assert joke == 'Chuck Norris can kill two stones with one bird.'
    # Assert that requests.get was called once with the correct URL
    mock_get.assert_called_once_with("https://api.chucknorris.io/jokes/random")

@patch('src.api.requests.get')
def test_get_random_joke_failure(mock_get):
    """
    Tests the handling of an API failure.
    """
    # Configure the mock to simulate a request exception
    mock_get.side_effect = requests.exceptions.RequestException("API is down")

    # Assert that the function raises the expected exception
    with pytest.raises(Exception, match="Error fetching joke from API: API is down"):
        get_random_joke()

@patch('src.api.requests.get')
def test_get_categories_success(mock_get):
    """
    Tests successful fetching of joke categories.
    """
    # Configure the mock to simulate a successful API response
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = ["animal", "career", "celebrity", "dev"]
    mock_get.return_value = mock_response

    # Call the function
    categories = get_categories()

    # Assert that the function returns the correct list of categories
    assert categories == ["animal", "career", "celebrity", "dev"]
    # Assert that requests.get was called once with the correct URL
    mock_get.assert_called_once_with("https://api.chucknorris.io/jokes/categories")

@patch('src.api.requests.get')
def test_get_categories_failure(mock_get):
    """
    Tests the handling of an API failure when fetching categories.
    """
    # Configure the mock to simulate a request exception
    mock_get.side_effect = requests.exceptions.RequestException("API is down")

    # Assert that the function raises the expected exception
    with pytest.raises(Exception, match="Error fetching categories from API: API is down"):
        get_categories()

@patch('src.api.requests.get')
def test_search_jokes_success(mock_get):
    """
    Tests successful search for jokes.
    """
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        'total': 1,
        'result': [{'value': 'Chuck Norris can search for anything.'}]
    }
    mock_get.return_value = mock_response

    jokes = search_jokes('anything')

    assert jokes == ['Chuck Norris can search for anything.']
    mock_get.assert_called_once_with("https://api.chucknorris.io/jokes/search", params={'query': 'anything'})

@patch('src.api.requests.get')
def test_search_jokes_no_results(mock_get):
    """
    Tests a search that yields no results.
    """
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        'total': 0,
        'result': []
    }
    mock_get.return_value = mock_response

    jokes = search_jokes('nothing')

    assert jokes == []
    mock_get.assert_called_once_with("https://api.chucknorris.io/jokes/search", params={'query': 'nothing'})

@patch('src.api.requests.get')
def test_search_jokes_failure(mock_get):
    """
    Tests the handling of an API failure when searching for jokes.
    """
    mock_get.side_effect = requests.exceptions.RequestException("API is down")

    with pytest.raises(Exception, match="Error searching for jokes: API is down"):
        search_jokes('fail')
