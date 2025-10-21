import argparse
import sys
from src.api import get_random_joke, get_categories, search_jokes

def main():
    """
    Main function to run the CLI.
    """
    parser = argparse.ArgumentParser(description="A Chuck Norris jokes CLI tool.")
    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Command: random
    subparsers.add_parser('random', help='Get a random Chuck Norris joke.')

    # Command: categories
    subparsers.add_parser('categories', help='List all available joke categories.')

    # Command: search
    search_parser = subparsers.add_parser('search', help='Search for jokes with a specific query.')
    search_parser.add_argument('query', type=str, help='The text to search for in jokes.')

    # If no arguments are provided, default to showing help.
    if len(sys.argv) == 1:
        parser.print_help(sys.stderr)
        sys.exit(1)
        
    args = parser.parse_args()

    if args.command == 'random':
        try:
            joke = get_random_joke()
            print(joke)
        except Exception as e:
            print(f"Error: {e}")
            sys.exit(1)
    elif args.command == 'categories':
        try:
            categories = get_categories()
            print("Available Categories:")
            for category in categories:
                print(f"- {category}")
        except Exception as e:
            print(f"Error: {e}")
            sys.exit(1)
    elif args.command == 'search':
        try:
            jokes = search_jokes(args.query)
            if not jokes:
                print(f"No jokes found for query: '{args.query}'")
            else:
                print(f"Found {len(jokes)} joke(s) for query: '{args.query}'")
                for i, joke in enumerate(jokes, 1):
                    print(f"{i}. {joke}")
        except Exception as e:
            print(f"Error: {e}")
            sys.exit(1)

if __name__ == "__main__":
    main()
