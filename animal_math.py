"""Animal math functions.

Every function in this file that doesn't start with an underscore is available
at /api/<function name>. Arguments arrive as strings. Raise ValueError to send
an error message back to the user.
"""

_SQUARE_ROOTS = {
    "cat": "kitten",
    "dog": "puppy",
    "cow": "calf",
}

# Hybrids are stored as frozensets so the order of the two animals doesn't
# matter: add("tiger", "lion") and add("lion", "tiger") both work.
_HYBRIDS = {
    frozenset(["eagle", "lion"]): "griffin",
    frozenset(["griffin", "horse"]): "hippogriff",
    frozenset(["horse", "bird"]): "pegasus",
    frozenset(["horse", "fish"]): "hippocampus",
    frozenset(["human", "horse"]): "centaur",
    frozenset(["human", "fish"]): "mermaid",
    frozenset(["human", "bull"]): "minotaur",
    frozenset(["human", "lion"]): "sphinx",
    frozenset(["human", "goat"]): "satyr",
    frozenset(["rooster", "snake"]): "cockatrice",
    frozenset(["jackrabbit", "antelope"]): "jackalope",
    frozenset(["lion", "scorpion"]): "manticore",
    frozenset(["horse", "narwhal"]): 'unicorn (the "scientifically accurate" version)',
    frozenset(["tiger", "lion"]): "liger",
    frozenset(["zebra", "horse"]): "zorse",
    frozenset(["dolphin", "whale"]): "wholphin",
    frozenset(["sheep", "goat"]): "geep",
    frozenset(["polar bear", "grizzly"]): "pizzly",
}

_POWERS = {
    ("fish", 2): "a school of fish",
    ("fish", 3): "fishception",
}


def _clean(animal):
    """Normalize an animal name: trim whitespace and lowercase it."""
    return animal.strip().lower()


def _to_int(value, what):
    """Convert a string argument to an int, or raise a friendly ValueError."""
    try:
        return int(value.strip())
    except ValueError:
        raise ValueError(f"{what} must be a whole number, got '{value}'")


def sqrt(animal):
    """Return the square root of an animal (its baby)."""
    animal = animal.strip().lower()
    if animal not in _SQUARE_ROOTS:
        raise ValueError(f"'{animal}' has no known square root")
    return _SQUARE_ROOTS[animal]


def add(a, b):
    """Add two animals together to get their hybrid."""
    a, b = _clean(a), _clean(b)
    hybrid = _HYBRIDS.get(frozenset([a, b]))
    if hybrid is None:
        raise ValueError(f"no known hybrid for '{a}' + '{b}'")
    return hybrid


def subtract(a, b):
    """Subtract one animal from another. An animal minus itself is a mystery."""
    a, b = _clean(a), _clean(b)
    if a == b:
        return "Schrödinger's box (contents unknown)"
    raise ValueError(f"don't know how to subtract '{b}' from '{a}'")


def divide(a, b):
    """Divide an animal by itself or by a whole number."""
    a, b = _clean(a), _clean(b)
    if b.lstrip("-").isdigit():
        n = int(b)
        if n == 0:
            raise ValueError(f"cannot divide '{a}' by zero")
        if a == "dog" and n == 2:
            return "two half-dogs, both confused"
        raise ValueError(f"don't know how to divide '{a}' by {n}")
    if a == b == "dog":
        return "1 good boy"
    raise ValueError(f"don't know how to divide '{a}' by '{b}'")


def power(animal, exponent):
    """Raise an animal to a whole-number power."""
    animal = _clean(animal)
    n = _to_int(exponent, "exponent")
    result = _POWERS.get((animal, n))
    if result is None:
        raise ValueError(f"don't know how to raise '{animal}' to the power {n}")
    return result
