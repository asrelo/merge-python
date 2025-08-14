# merge-python

> (recursive)? merging of objects

Port of the package [`merge`](https://www.npmjs.com/package/merge) on NPM to Python.

## Usage

### API

```python
result = merge(*items)
merge(item, *other_items, inplace=True)
```

### Examples

```python
>>> object_a = {}
>>> merge.merge(object_a, {'value': 1}, {'str': 'hello world'}, inplace=True)
{'value': 1, 'str': 'hello world'}
>>> object_b = merge.merge(object_a, {'value': 2})
>>> object_a
{'value': 1, 'str': 'hello world'}
>>> object_b
{'value': 2, 'str': 'hello world'}
```

```python
>>> object_a = {}
>>> merge.recursive(
...   object_a,
...   {'level': {'value': 1}},
...   {'level': {'str': 'hello world'}},
...   inplace=True,
... )
{'level': {'value': 1, 'str': 'hello world'}}
>>> object_b = merge.recursive(object_a, {'level': {'value': 2}})
>>> object_a['level']
{'value': 1, 'str': 'hello world'}
>>> object_b['level']
{'value': 2, 'str': 'hello world'}
```

## License

Distributed under the MIT License. See LICENSE file in each package for more information.

Port of the package [`merge`](https://www.npmjs.com/package/merge) on NPM to Python.
The original package is acquired under the MIT license; see `legal/merge/LICENSE`.
