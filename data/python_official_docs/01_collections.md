Title: Cached Content

Description: Fetched from cache

Source: https://docs.python.org/3/library/collections.html

---
collections — Container datatypes — Python 3.14.5 documentation



### Navigation

* [index](../genindex.html "General Index")
* [modules](../py-modindex.html "Python Module Index") |
* [next](collections.abc.html "collections.abc — Abstract Base Classes for Containers") |
* [previous](calendar.html "calendar — General calendar-related functions") |
* ![Python logo](../_static/py.svg)
* [Python](https://www.python.org/) »

* [3.14.5 Documentation](../index.html) »
* [The Python Standard Library](index.html) »
* [Data Types](datatypes.html) »
* `collections` — Container datatypes
* |
* Theme
  Auto
  Light
  Dark
   |

# `collections` — Container datatypes[¶](#module-collections "Link to this heading")

**Source code:** [Lib/collections/\_\_init\_\_.py](https://github.com/python/cpython/tree/3.14/Lib/collections/__init__.py)

---

This module implements specialized container datatypes providing alternatives to
Python’s general purpose built-in containers, [`dict`](stdtypes.html#dict "dict"), [`list`](stdtypes.html#list "list"),
[`set`](stdtypes.html#set "set"), and [`tuple`](stdtypes.html#tuple "tuple").

|  |  |
| --- | --- |
| [`namedtuple()`](#collections.namedtuple "collections.namedtuple") | factory function for creating tuple subclasses with named fields |
| [`deque`](#collections.deque "collections.deque") | list-like container with fast appends and pops on either end |
| [`ChainMap`](#collections.ChainMap "collections.ChainMap") | dict-like class for creating a single view of multiple mappings |
| [`Counter`](#collections.Counter "collections.Counter") | dict subclass for counting [hashable](../glossary.html#term-hashable) objects |
| [`OrderedDict`](#collections.OrderedDict "collections.OrderedDict") | dict subclass that remembers the order entries were added |
| [`defaultdict`](#collections.defaultdict "collections.defaultdict") | dict subclass that calls a factory function to supply missing values |
| [`UserDict`](#collections.UserDict "collections.UserDict") | wrapper around dictionary objects for easier dict subclassing |
| [`UserList`](#collections.UserList "collections.UserList") | wrapper around list objects for easier list subclassing |
| [`UserString`](#collections.UserString "collections.UserString") | wrapper around string objects for easier string subclassing |

## [`ChainMap`](#collections.ChainMap "collections.ChainMap") objects[¶](#chainmap-objects "Link to this heading")

Added in version 3.3.

A [`ChainMap`](#collections.ChainMap "collections.ChainMap") class is provided for quickly linking a number of mappings
so they can be treated as a single unit. It is often much faster than creating
a new dictionary and running multiple [`update()`](stdtypes.html#dict.update "dict.update") calls.

The class can be used to simulate nested scopes and is useful in templating.

*class* collections.ChainMap(*\*maps*)[¶](#collections.ChainMap "Link to this definition")
:   A `ChainMap` groups multiple dicts or other mappings together to
    create a single, updateable view. If no *maps* are specified, a single empty
    dictionary is provided so that a new chain always has at least one mapping.

    The underlying mappings are stored in a list. That list is public and can
    be accessed or updated using the *maps* attribute. There is no other state.

    Lookups search the underlying mappings successively until a key is found. In
    contrast, writes, updates, and deletions only operate on the first mapping.

    A `ChainMap` incorporates the underlying mappings by reference. So, if
    one of the underlying mappings gets updated, those changes will be reflected
    in `ChainMap`.

    All of the usual dictionary methods are supported. In addition, there is a
    *maps* attribute, a method for creating new subcontexts, and a property for
    accessing all but the first mapping:

    maps[¶](#collections.ChainMap.maps "Link to this definition")
    :   A user updateable list of mappings. The list is ordered from
        first-searched to last-searched. It is the only stored state and can
        be modified to change which mappings are searched. The list should
        always contain at least one mapping.

    new\_child(*m=None*, *\*\*kwargs*)[¶](#collections.ChainMap.new_child "Link to this definition")
    :   Returns a new `ChainMap` containing a new map followed by
        all of the maps in the current instance. If `m` is specified,
        it becomes the new map at the front of the list of mappings; if not
        specified, an empty dict is used, so that a call to `d.new_child()`
        is equivalent to: `ChainMap({}, *d.maps)`. If any keyword arguments
        are specified, they update passed map or new empty dict. This method
        is used for creating subcontexts that can be updated without altering
        values in any of the parent mappings.

        Changed in version 3.4: The optional `m` parameter was added.

        Changed in version 3.10: Keyword arguments support was added.

    parents[¶](#collections.ChainMap.parents "Link to this definition")
    :   Property returning a new `ChainMap` containing all of the maps in
        the current instance except the first one. This is useful for skipping
        the first map in the search. Use cases are similar to those for the
        [`nonlocal`](../reference/simple_stmts.html#nonlocal) keyword used in [nested scopes](../glossary.html#term-nested-scope). The use cases also parallel those for the built-in
        [`super()`](functions.html#super "super") function. A reference to `d.parents` is equivalent to:
        `ChainMap(*d.maps[1:])`.

    Note, the iteration order of a `ChainMap` is determined by
    scanning the mappings last to first:

    ```
    >>> baseline = {'music': 'bach', 'art': 'rembrandt'}
    >>> adjustments = {'art': 'van gogh', 'opera': 'carmen'}
    >>> list(ChainMap(adjustments, baseline))
    ['music', 'art', 'opera']
    ```

    This gives the same ordering as a series of [`dict.update()`](stdtypes.html#dict.update "dict.update") calls
    starting with the last mapping:

    ```
    >>> combined = baseline.copy()
    >>> combined.update(adjustments)
    >>> list(combined)
    ['music', 'art', 'opera']
    ```

    Changed in version 3.9: Added support for `|` and `|=` operators, specified in [**PEP 584**](https://peps.python.org/pep-0584/).

See also

* The [MultiContext class](https://github.com/enthought/codetools/blob/4.0.0/codetools/contexts/multi_context.py)
  in the Enthought [CodeTools package](https://github.com/enthought/codetools) has options to support
  writing to any mapping in the chain.
* Django’s [Context class](https://github.com/django/django/blob/main/django/template/context.py)
  for templating is a read-only chain of mappings. It also features
  pushing and popping of contexts similar to the
  [`new_child()`](#collections.ChainMap.new_child "collections.ChainMap.new_child") method and the
  [`parents`](#collections.ChainMap.parents "collections.ChainMap.parents") property.
* The [Nested Contexts recipe](https://code.activestate.com/recipes/577434-nested-contexts-a-chain-of-mapping-objects/) has options to control
  whether writes and other mutations apply only to the first mapping or to
  any mapping in the chain.
* A [greatly simplified read-only version of Chainmap](https://code.activestate.com/recipes/305268/).

### [<code class="xr](#collections.ChainMap "collections.ChainMap")