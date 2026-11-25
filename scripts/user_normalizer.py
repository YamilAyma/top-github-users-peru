"""Normalize upstream profiles without changing the original cache."""
import re
import warnings


def normalize_users(data):
    if not isinstance(data, list) or not data:
        raise ValueError('Expected a nonempty cache list')
    unique = {}
    for user in data:
        if not isinstance(user, dict):
            raise ValueError('Invalid cached profile')
        login = user.get('login')
        if not isinstance(login, str) or not re.fullmatch(r'[A-Za-z0-9-]+', login):
            raise ValueError('Invalid GitHub login')
        for key in ('publicContributions', 'privateContributions', 'followers'):
            if type(user.get(key)) is not int or user[key] < 0:
                raise ValueError(f'Invalid {key} for {login}')
        key = login.lower()
        if key in unique:
            previous = unique[key]
            if {**previous, 'login': key} != {**user, 'login': key}:
                raise ValueError(f'Conflicting duplicate GitHub login: {login}')
            warnings.warn(f'Ignoring identical duplicate GitHub login: {login}', RuntimeWarning)
            continue
        unique[key] = user
    return list(unique.values())
