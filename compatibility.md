# Compatibility

Most of the programs in this repository will work on every Python version 2.x and 3.x.

However, some programs use certain functions and syntax that is not compatible with all versions of Python.

For example, the walrus operator `:=` that allows for assignment within list comprehension was only introduced in Python 3.8 (Oct 2019), and the `reduce()` function in Python 2.X was [removed in Python 3.0](https://docs.python.org/3.0/whatsnew/3.0.html#builtins) (but can still be accessed via an import of `functools.reduce()`).

Programs that use version-specific syntax will likely have a comment in the solution denoting this. Regardless, here's a list of all the programs that are version-dependent : 

| Problem Number        | Version Requirement | Reason     | Alternative? |
|-----------------------|---------------------|------------|--------------|
| [0020](codes/0020.py) | <= 2.7              | `reduce()` | `functools`  |
| [0056](codes/0056.py) | <= 2.7              | `reduce()` | `functools`  |
| [0091](codes/0091.py) | <= 2.7              | `reduce()` | `functools`  |
| [0136](codes/0136.py) | <= 2.7              | `reduce()` | `functools`  |
| [0198](codes/0198.py) | <= 2.7              | `reduce()` | `functools`  |
| [0213](codes/0213.py) | <= 2.7              | `reduce()` | `functools`  |
| [0217](codes/0217.py) | <= 2.7              | `filter()` returns a list | `any()` in Python 3 |
| [0268](codes/0268.py) | <= 2.7              | `reduce()` | `functools`  |
| [0389](codes/0389.py) | <= 2.7              | `reduce()` | `functools`  |
| [0397](codes/0397.py) | <= 2.7              | `reduce()` | `functools`  |
| [0400](codes/0400.py) | <= 2.7              | `reduce()` | `functools`  |
| [0495](codes/0495.py) | <= 2.7              | `reduce()` | `functools`  |
| [0554](codes/0554.py) | >= 3.4              | `accumulate()` and `max()` default argument | Alternative Solutions Included |
| [0639](codes/0639.py) | <= 2.7              | `reduce()` | `functools`  |
| [0740](codes/0740.py) | <= 2.7              | `reduce()` | `functools`  |
| [0898](codes/0898.py) | <= 2.7              | `reduce()` | `functools`  |
| [0922](codes/0922.py) | <= 2.7              | `reduce()` | `functools`  |
| [1018](codes/1018.py) | >= 3.2              | `accumulate()` | Alternative Solutions Included |
| [1201](codes/1201.py) | <= 2.7              | `reduce()` and tuple unpacking in lambda | `functools` and index tuple inside lambda or unpack with `:=` |
| [1221](codes/1221.py) | >= 3.2              | `accumulate()` | No Alternative  |
| [1253](codes/1253.py) | <= 2.7              | `zip()` returns a list | Wrap `zip()` with `list()` in Python 3 |
| [1281](codes/1281.py) | <= 2.7              | `reduce()` | `functools`  |
| [1338](codes/1338.py) | >= 3.2              | `accumulate()` | No Alternative  |
| [1409](codes/1409.py) | <= 2.7              | `reduce()` | `functools`  |
| [1423](codes/1423.py) | >= 3.8              | `:=`       | No Alternative |
| [1441](codes/1441.py) | <= 2.7              | `reduce()` | `functools`  |
| [1442](codes/1442.py) | <= 2.7              | `reduce()` | `functools`  |
| [1481](codes/1481.py) | >= 3.2              | `accumulate()` | No Alternative  |
| [1486](codes/1486.py) | <= 2.7              | `reduce()` | `functools`  |
| [1513](codes/1513.py) | <= 2.7              | `reduce()` | `functools`  |
| [1525](codes/1525.py) | <= 2.7              | `reduce()` | `functools`  |
| [1710](codes/1710.py) | >= 3.2              | `accumulate()` | No Alternative  |
| [1759](codes/1759.py) | <= 2.7              | `reduce()` | `functools`  |
| [1807](codes/1807.py) | <= 2.7              | `reduce()` | `functools`  |
| [1817](codes/1817.py) | <= 2.7              | `reduce()` | `functools`  |
| [1833](codes/1833.py) | <= 2.7              | `reduce()` and tuple unpacking in lambda | `functools` and index tuple inside lambda or unpack with `:=` |
| [1835](codes/1835.py) | <= 2.7              | `reduce()` | `functools`  |
| [1899](codes/1899.py) | <= 2.7              | `zip()` returns an indexable list | Wrap `zip()` with `list()` in Python 3 |
| [2038](codes/2038.py) | <= 2.7              | `reduce()` | `functools`  |
| [2110](codes/2110.py) | <= 2.7              | `reduce()` | `functools`  |
| [2248](codes/2248.py) | <= 2.7              | `reduce()` | `functools`  |
| [2260](codes/2260.py) | <= 2.7              | `reduce()` and tuple unpacking in lambda | `functools` and index tuple inside lambda or unpack with `:=` |
| [2284](codes/2284.py) | <= 2.7              | `reduce()` | `functools`  |
| [2295](codes/2295.py) | <= 2.7              | `reduce()` | `functools`  |
| [2348](codes/2348.py) | <= 2.7              | `reduce()` | `functools`  |
| [2390](codes/2390.py) | <= 2.7              | `reduce()` | `functools`  |
| [2391](codes/2391.py) | <= 2.7              | `reduce()` and `map()` returns a reusable list | `functools` and wrap `map()` with `list()` in Python 3 |
| [2527](codes/2527.py) | <= 2.7              | `reduce()` | `functools`  |
| [2559](codes/2559.py) | >= 3.2              | `accumulate()` | No Alternative  |
| [2574](codes/2574.py) | >= 3.2              | `accumulate()` | No Alternative  |
| [2595](codes/2595.py) | <= 2.7              | `reduce()` | `functools`  |
| [2708](codes/2708.py) | <= 2.7              | `reduce()` | `functools`  |
| [2732](codes/2732.py) | <= 2.7              | Indexing `dict.keys()` and `dict.values()` | Wrap views with `list()` |
| [2788](codes/2788.py) | <= 2.7              | `reduce()` | `functools`  |
| [2810](codes/2810.py) | <= 2.7              | `reduce()` | `functools`  |
| [3028](codes/3028.py) | >= 3.2              | `accumulate()` | No Alternative  |
| [3069](codes/3069.py) | <= 2.7              | `reduce()` and tuple unpacking in lambda | `functools` and index tuple inside lambda or unpack with `:=` |
| [3168](codes/3168.py) | >= 3.2              | `accumulate()` | No Alternative  |
| [3181](codes/3181.py) | <= 2.7              | `reduce()` | `functools`  |
| [3304](codes/3304.py) | >= 3.8              | `:=`       | No Alternative |
| [3335](codes/3335.py) | <= 2.7              | `reduce()` | `functools`  |
| [3364](codes/3364.py) | >= 3.4              | `accumulate()` and `min()` default argument | No Alternative  |
| [3622](codes/3622.py) | <= 2.7              | `reduce()` | `functools`  |
| [3644](codes/3644.py) | <= 2.7              | `reduce()` | `functools`  |
| [3688](codes/3688.py) | <= 2.7              | `reduce()` | `functools`  |
| [3702](codes/3702.py) | <= 2.7              | `reduce()` | `functools`  |
| [3708](codes/3708.py) | <= 2.7              | `reduce()` | `functools`  |
| [3903](codes/3903.py) | <= 2.7              | `reduce()` | `functools`  |
| [3904](codes/3904.py) | <= 2.7              | `reduce()` | `functools`  |
| [3968](codes/3968.py) | <= 2.7              | `reduce()` | `functools`  |
