# Chuck Norris Jokes CLI

A simple command-line tool to fetch and display Chuck Norris jokes using the [Chuck Norris API](https://api.chucknorris.io/). This project was built as part of an AI-assisted development curriculum.

## Features

*   Get a random Chuck Norris joke.
*   List all available joke categories.
*   Search for jokes containing a specific word.

## Installation

1.  Clone the repository:
    ```bash
    git clone <your-repo-url>
    cd <your-repo-name>
    ```

2.  Install the dependencies:
    ```bash
    python3 -m pip install -r requirements.txt
    ```

## Usage

### Get a random joke
```bash
python3 -m src.main random
```
**Example Output:**
```
Chuck Norris can kill two stones with one bird.
```

### List all joke categories
```bash
python3 -m src.main categories
```
**Example Output:**
```
Available Categories:
- animal
- career
- celebrity
- dev
...
```

### Search for a joke
```bash
python3 -m src.main search <your-query>
```
**Example Search:**
```bash
$ python3 -m src.main search money
Found 2 joke(s) for query: 'money'
1. Chuck Norris's credit card has no limit. It is also the only credit card accepted on Mars.
2. Chuck Norris does not need to know about class composition. He can kick your ass without it.
```

## API

This project uses the free and open [Chuck Norris Jokes API](https://api.chucknorris.io/).

## Testing

To run the automated tests, use `pytest`:

```bash
python3 -m pytest
```

## CI/CD

This project uses GitHub Actions to automatically run tests on every push and pull request.

[![Tests](https://github.com/your-username/your-repo-name/actions/workflows/tests.yml/badge.svg)](https://github.com/your-username/your-repo-name/actions/workflows/tests.yml)

---
*This README was generated with AI assistance.*
