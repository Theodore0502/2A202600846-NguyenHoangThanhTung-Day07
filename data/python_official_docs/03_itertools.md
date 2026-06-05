Title: Live Content

Description: Fetched live

Source: https://docs.python.org/3/library/itertools.html

---
itertools — Functions creating iterators for efficient looping — Python 3.14.5 documentation



### Navigation

* [index](../genindex.html "General Index")
* [modules](../py-modindex.html "Python Module Index") |
* [next](functools.html "functools — Higher-order functions and operations on callable objects") |
* [previous](functional.html "Functional Programming Modules") |
* ![Python logo](../_static/py.svg)
* [Python](https://www.python.org/) »

* [3.14.5 Documentation](../index.html) »
* [The Python Standard Library](index.html) »
* [Functional Programming Modules](functional.html) »
* `itertools` — Functions creating iterators for efficient looping
* |
* Theme
  Auto
  Light
  Dark
   |

# `itertools` — Functions creating iterators for efficient looping[¶](#module-itertools "Link to this heading")

---

This module implements a number of [iterator](../glossary.html#term-iterator) building blocks inspired
by constructs from APL, Haskell, and SML. Each has been recast in a form
suitable for Python.

The module standardizes a core set of fast, memory efficient tools that are
useful by themselves or in combination. Together, they form an “iterator
algebra” making it possible to construct specialized tools succinctly and
efficiently in pure Python.

For instance, SML provides a tabulation tool: `tabulate(f)` which produces a
sequence `f(0), f(1), ...`. The same effect can be achieved in Python
by combining [`map()`](functions.html#map "map") and [`count()`](#itertools.count "itertools.count") to form `map(f, count())`.

**General iterators:**

| Iterator | Arguments | Results | Example |
| --- | --- | --- | --- |
| [`accumulate()`](#itertools.accumulate "itertools.accumulate") | p [,func] | p0, p0+p1, p0+p1+p2, … | `accumulate([1,2,3,4,5]) → 1 3 6 10 15` |
| [`batched()`](#itertools.batched "itertools.batched") | p, n | (p0, p1, …, p\_n-1), … | `batched('ABCDEFG', n=3) → ABC DEF G` |
| [`chain()`](#itertools.chain "itertools.chain") | p, q, … | p0, p1, … plast, q0, q1, … | `chain('ABC', 'DEF') → A B C D E F` |
| [`chain.from_iterable()`](#itertools.chain.from_iterable "itertools.chain.from_iterable") | iterable | p0, p1, … plast, q0, q1, … | `chain.from_iterable(['ABC', 'DEF']) → A B C D E F` |
| [`compress()`](#itertools.compress "itertools.compress") | data, selectors | (d[0] if s[0]), (d[1] if s[1]), … | `compress('ABCDEF', [1,0,1,0,1,1]) → A C E F` |
| [`count()`](#itertools.count "itertools.count") | [start[, step]] | start, start+step, start+2\*step, … | `count(10) → 10 11 12 13 14 ...` |
| [`cycle()`](#itertools.cycle "itertools.cycle") | p | p0, p1, … plast, p0, p1, … | `cycle('ABCD') → A B C D A B C D ...` |
| [`dropwhile()`](#itertools.dropwhile "itertools.dropwhile") | predicate, seq | seq[n], seq[n+1], starting when predicate fails | `dropwhile(lambda x: x<5, [1,4,6,3,8]) → 6 3 8` |
| [`filterfalse()`](#itertools.filterfalse "itertools.filterfalse") | predicate, seq | elements of seq where predicate(elem) fails | `filterfalse(lambda x: x<5, [1,4,6,3,8]) → 6 8` |
| [`groupby()`](#itertools.groupby "itertools.groupby") | iterable[, key] | sub-iterators grouped by value of key(v) | `groupby(['A','B','DEF'], len) → (1, A B) (3, DEF)` |
| [`islice()`](#itertools.islice "itertools.islice") | seq, [start,] stop [, step] | elements from seq[start:stop:step] | `islice('ABCDEFG', 2, None) → C D E F G` |
| [`pairwise()`](#itertools.pairwise "itertools.pairwise") | iterable | (p[0], p[1]), (p[1], p[2]) | `pairwise('ABCDEFG') → AB BC CD DE EF FG` |
| [`repeat()`](#itertools.repeat "itertools.repeat") | elem [,n] | elem, elem, elem, … endlessly or up to n times | `repeat(10, 3) → 10 10 10` |
| [`starmap()`](#itertools.starmap "itertools.starmap") | func, seq | func(\*seq[0]), func(\*seq[1]), … | `starmap(pow, [(2,5), (3,2), (10,3)]) → 32 9 1000` |
| [`takewhile()`](#itertools.takewhile "itertools.takewhile") | predicate, seq | seq[0], seq[1], until predicate fails | `takewhile(lambda x: x<5, [1,4,6,3,8]) → 1 4` |
| [`tee()`](#itertools.tee "itertools.tee") | it, n | it1, it2, … itn splits one iterator into n | `tee('ABC', 2) → A B C, A B C` |
| [`zip_longest()`](#itertools.zip_longest "itertools.zip_longest") | p, q, … | (p[0], q[0]), (p[1], q[1]), … | `zip_longest('ABCD', 'xy', fillvalue='-') → Ax By C- D-` |

**Combinatoric iterators:**

| Iterator | Arguments | Results |
| --- | --- | --- |
| [<code class="xref py py-func docutils l](#itertools.product "itertools.product") |