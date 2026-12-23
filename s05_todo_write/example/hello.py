"""Simple greeting example module."""


def greet(name: str) -> None:
    """Print a greeting for the given name.

    Args:
        name: The name of the person to greet.
    """
    message = f"Hello, {name}"
    print(message)


def main() -> None:
    """Entry point for running the module directly."""
    greet("Claude")


if __name__ == "__main__":
    main()
