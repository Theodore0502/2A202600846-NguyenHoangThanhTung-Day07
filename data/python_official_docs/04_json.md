Title: Cached Content

Description: Fetched from cache

Source: https://docs.python.org/3/library/json.html

---
json — JSON encoder and decoder — Python 3.14.5 documentation



### Navigation

* [index](../genindex.html "General Index")
* [modules](../py-modindex.html "Python Module Index") |
* [next](mailbox.html "mailbox — Manipulate mailboxes in various formats") |
* [previous](email.iterators.html "email.iterators: Iterators") |
* ![Python logo](../_static/py.svg)
* [Python](https://www.python.org/) »

* [3.14.5 Documentation](../index.html) »
* [The Python Standard Library](index.html) »
* [Internet Data Handling](netdata.html) »
* `json` — JSON encoder and decoder
* |
* Theme
  Auto
  Light
  Dark
   |

# `json` — JSON encoder and decoder[¶](#module-json "Link to this heading")

**Source code:** [Lib/json/\_\_init\_\_.py](https://github.com/python/cpython/tree/3.14/Lib/json/__init__.py)

---

[JSON (JavaScript Object Notation)](https://json.org), specified by
[**RFC 7159**](https://datatracker.ietf.org/doc/html/rfc7159.html) (which obsoletes [**RFC 4627**](https://datatracker.ietf.org/doc/html/rfc4627.html)) and by
[ECMA-404](https://ecma-international.org/publications-and-standards/standards/ecma-404/),
is a lightweight data interchange format inspired by
[JavaScript](https://en.wikipedia.org/wiki/JavaScript) object literal syntax
(although it is not a strict subset of JavaScript [[1]](#rfc-errata) ).

Note

The term “object” in the context of JSON processing in Python can be
ambiguous. All values in Python are objects. In JSON, an object refers to
any data wrapped in curly braces, similar to a Python dictionary.

Warning

Be cautious when parsing JSON data from untrusted sources. A malicious
JSON string may cause the decoder to consume considerable CPU and memory
resources. Limiting the size of data to be parsed is recommended.

This module exposes an API familiar to users of the standard library
[`marshal`](marshal.html#module-marshal "marshal: Convert Python objects to streams of bytes and back (with different constraints).") and [`pickle`](pickle.html#module-pickle "pickle: Convert Python objects to streams of bytes and back.") modules.

Encoding basic Python object hierarchies:

```
>>> import json
>>> json.dumps(['foo', {'bar': ('baz', None, 1.0, 2)}])
'["foo", {"bar": ["baz", null, 1.0, 2]}]'
>>> print(json.dumps("\"foo\bar"))
"\"foo\bar"
>>> print(json.dumps('\u1234'))
"\u1234"
>>> print(json.dumps('\\'))
"\\"
>>> print(json.dumps({"c": 0, "b": 0, "a": 0}, sort_keys=True))
{"a": 0, "b": 0, "c": 0}
>>> from io import StringIO
>>> io = StringIO()
>>> json.dump(['streaming API'], io)
>>> io.getvalue()
'["streaming API"]'
```

Compact encoding:

```
>>> import <span clas
```