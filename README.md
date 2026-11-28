# ENG355_WP3_GRP5

- Demo: [Context: http://localhost:5000/]

- Documentation: [Context: http://localhost:5000/docs]

- API: [Context: http://localhost:5000/api/sqrt?animal=cat]

## Menagerie: Getting Started

**Menagerie** is a Python library for doing math with animals. It gives you an `Animal` object that you can add, subtract, divide, and raise to powers, just like a number. The result is always another `Animal`.

> **Note:** Menagerie is a demo library built for a writing class. No animals were harmed, though several were confused.

## Contents

- [Installation](#installation)
- [Importing Menagerie](#importing-menagerie)
- [Quickstart](#quickstart)
- [What kind of data does Menagerie handle?](#what-kind-of-data-does-menagerie-handle)
- [Breeding animals with `+`](#breeding-animals-with-)
- [Subtracting animals with `-`](#subtracting-animals-with--)
- [Dividing animals with `/`](#dividing-animals-with-)
- [Raising animals to a power with `**`](#raising-animals-to-a-power-with-)
- [Errors and exceptions](#errors-and-exceptions)
- [Quick reference](#quick-reference)
- [Where to go next](#where-to-go-next)

---

## Installation

Menagerie works with Python 3.9 and later. Install it with `pip`:

```bash
pip install menagerie
```

To check that it installed correctly, print the version:

```bash
python -c "import menagerie; print(menagerie.__version__)"
```

---

## Importing Menagerie

By convention, Menagerie is imported under the alias `mg`:

```python
>>> import menagerie as mg
```

The rest of this guide uses `mg` and assumes you have run this line.

---

## Quickstart

Create two animals and put them together:

```python
>>> import menagerie as mg
>>> eagle = mg.Animal("eagle")
>>> lion = mg.Animal("lion")
>>> eagle + lion
Animal('griffin')
```

Every animal has a `name`, and `print()` shows it:

```python
>>> griffin = eagle + lion
>>> griffin.name
'griffin'
>>> print(griffin)
griffin
```

That is most of the library. The sections below cover each operator in more detail.

---

## What kind of data does Menagerie handle?

Menagerie has one core object, the `Animal`. You create one by passing a name:

```python
>>> cat = mg.Animal("cat")
>>> cat
Animal('cat')
```

Names are case-insensitive and leading or trailing whitespace is ignored:

```python
>>> mg.Animal("  Cat ") == mg.Animal("cat")
True
```

You can combine `Animal` objects with the operators `+`, `-`, `/`, and `**`. Each operator returns a new `Animal`, so you can chain operations together. Your original animals are never changed.

```python
>>> cat.name
'cat'
>>> cat - cat
Animal("Schrödinger's box (contents unknown)")
>>> cat.name  # still a cat
'cat'
```

---

## Breeding animals with `+`

Adding two animals produces the hybrid you would get if you crossed them.

```python
>>> tiger = mg.Animal("tiger")
>>> lion = mg.Animal("lion")
>>> tiger + lion
Animal('liger')
```

Addition is **commutative**, so the order does not matter:

```python
>>> lion + tiger
Animal('liger')
>>> (tiger + lion) == (lion + tiger)
True
```

Some hybrids need a little imagination. Menagerie returns the *scientifically accurate* version of an animal when there is one:

```python
>>> horse = mg.Animal("horse")
>>> narwhal = mg.Animal("narwhal")
>>> horse + narwhal
Animal('unicorn (the "scientifically accurate" version)')
```

Here are a few more crosses to try:

| Expression         | Result       |
| ------------------ | ------------ |
| `eagle + lion`     | `griffin`    |
| `tiger + lion`     | `liger`      |
| `horse + narwhal`  | `unicorn (the "scientifically accurate" version)` |
| `human + horse`    | `centaur`    |
| `zebra + horse`    | `zorse`      |

If Menagerie does not know a hybrid, it raises a [`NoSuchHybridError`](#errors-and-exceptions).

---

## Subtracting animals with `-`

Subtracting an animal from itself gives you a famous answer:

```python
>>> cat - cat
Animal("Schrödinger's box (contents unknown)")
```

Menagerie cannot tell you what is inside the box until you open it. Opening it is outside the scope of this library.

---

## Dividing animals with `/`

Dividing an animal by itself tells you how many of it you have:

```python
>>> dog = mg.Animal("dog")
>>> dog / dog
Animal('1 good boy')
```

You can also divide an animal by a plain number:

```python
>>> dog / 2
Animal('two half-dogs, both confused')
```

> **Note:** Dividing by zero is not supported. See [Errors and exceptions](#errors-and-exceptions).

---

## Raising animals to a power with `**`

Use the `**` operator to raise an animal to a power. Python's `^` is the *bitwise XOR* operator, so Menagerie uses `**` as ordinary Python does.

```python
>>> fish = mg.Animal("fish")
>>> fish ** 2
Animal('a school of fish')
```

Raise it higher, and things get nested:

```python
>>> fish ** 3
Animal('fishception')
>>> fish ** 3 == mg.Animal("a fish inside a fish inside a fish")
True
```

`fishception` and `a fish inside a fish inside a fish` are aliases for the same animal.

---

## Errors and exceptions

Menagerie raises its own exceptions so you can catch them easily. All of them inherit from `menagerie.MenagerieError`.

| Exception              | Raised when                                       |
| ---------------------- | ------------------------------------------------- |
| `NoSuchHybridError`    | You combine two animals that have no known hybrid |
| `DivisionByZooError`   | You divide an animal by `0`                       |
| `UnknownAnimalError`   | You create an `Animal` whose name is not recognized |

```python
>>> mg.Animal("eagle") + mg.Animal("goldfish")
Traceback (most recent call last):
  ...
menagerie.NoSuchHybridError: no known hybrid for 'eagle' + 'goldfish'
```

To handle an error, catch it as you would any other exception:

```python
>>> try:
...     mg.Animal("dog") / 0
... except mg.DivisionByZooError:
...     print("Please do not divide dogs by zero.")
Please do not divide dogs by zero.
```

---

## Quick reference

| Operation       | Python code       | Result                                             |
| --------------- | ----------------- | -------------------------------------------------- |
| Breed           | `eagle + lion`    | `griffin`                                          |
| Breed           | `tiger + lion`    | `liger`                                            |
| Breed           | `horse + narwhal` | `unicorn (the "scientifically accurate" version)`  |
| Subtract        | `cat - cat`       | `Schrödinger's box (contents unknown)`             |
| Divide          | `dog / dog`       | `1 good boy`                                       |
| Raise to power  | `fish ** 2`       | `a school of fish`                                 |

---

## Where to go next

- **API reference**: every class, operator, and exception, with full signatures.
- **User guide**: chaining operations, aliases, and building your own hybrids.
- **Contributing**: how to teach Menagerie a new animal.

If you find a hybrid that is missing, please open an issue. We take our crossbreeding seriously.
