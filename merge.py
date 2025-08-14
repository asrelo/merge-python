from collections.abc import Sequence, Mapping, MutableMapping
import warnings


class TypesRegistrationKeyWarning(UserWarning):
    pass


_SIMPLE_SEQUENCE_TYPES = [str, bytes]


def register_simple_sequence_type(type_):
    _SIMPLE_SEQUENCE_TYPES.append(type_)


def unregister_simple_sequence_type(type_):
    i = None
    for i, type_stored in enumerate(_SIMPLE_SEQUENCE_TYPES):
        if type_ is type_stored:
            break
    else:
        warnings.warn(f'Type is not registered, skipping: {type_!r}', TypesRegistrationKeyWarning)
    assert i is not None
    _SIMPLE_SEQUENCE_TYPES.pop(i)


def clone(input_):
    if isinstance(input_, Mapping):
        return {k: clone(v) for k, v in input_.items()}
    if isinstance(input_, Sequence) and (not isinstance(input_, tuple(_SIMPLE_SEQUENCE_TYPES))):
        return list(map(clone, input_))
    return input_


def _recursive_merge(base, extend):
    if not (isinstance(base, Mapping) and isinstance(extend, Mapping)):
        return extend
    for key, value in extend.items():
        if (key in base) and isinstance(base[key], Mapping) and isinstance(value, Mapping):
            value = _recursive_merge(base[key], value)
        base[key] = value
    return base


def _merge(item_base=None, /, *items_rest, inplace=True, recursive=False):  #pylint: disable=redefined-outer-name
    assert (item_base is not None) or (len(items_rest) == 0)
    items = []
    if item_base is not None:
        items.append(item_base)
        items.extend(items_rest)
    result: MutableMapping
    if not inplace:
        result = {}
    else:
        try:
            result = items.pop(0)
        except IndexError as err:
            raise TypeError('Expected a base mapping to do an inplace merge') from err
    for item in items:
        for key, value in item.items():
            if not inplace:
                value = clone(value)
            if recursive:
                value = _recursive_merge(result.get(key), value)
            result[key] = value
    return result


def merge(*items, inplace=False):
    return _merge(*items, inplace=inplace, recursive=False)


def recursive(*items, inplace=False):
    return _merge(*items, inplace=inplace, recursive=True)
