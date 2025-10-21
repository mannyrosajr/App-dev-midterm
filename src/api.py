import requests

RANDOM_JOKE_URL = "https://api.chucknorris.io/jokes/random"
CATEGORIES_URL = "https://api.chucknorris.io/jokes/categories"
SEARCH_URL = "https://api.chucknorris.io/jokes/search"

def get_random_joke():
    """
    Fetches a random Chuck Norris joke from the API.

    Returns:
        str: A random joke.
    
    Raises:
        Exception: If the API request fails.
    """
    try:
        response = requests.get(RANDOM_JOKE_URL)
        response.raise_for_status()  # Raises an HTTPError for bad responses (4xx or 5xx)
        data = response.json()
        return data['value']
    except requests.exceptions.RequestException as e:
        raise Exception(f"Error fetching joke from API: {e}")

def get_categories():
    """
    Fetches the list of joke categories from the API.

    Returns:
        list: A list of category strings.
    
    Raises:
        Exception: If the API request fails.
    """
    try:
        response = requests.get(CATEGORIES_URL)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        raise Exception(f"Error fetching categories from API: {e}")

def search_jokes(query):
    """
    Searches for jokes containing a specific query.

    Args:
        query (str): The search term.

    Returns:
        list: A list of joke strings that match the query.
    
    Raises:
        Exception: If the API request fails.
    """
    try:
        params = {'query': query}
        response = requests.get(SEARCH_URL, params=params)
        response.raise_for_status()
        data = response.json()
        # The API returns a list of joke objects in the 'result' key.
        # We extract just the 'value' from each object.
        return [item['value'] for item in data.get('result', [])]
    except requests.exceptions.RequestException as e:
        raise Exception(f"Error searching for jokes: {e}")
