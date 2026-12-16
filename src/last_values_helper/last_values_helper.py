import readline
import os
import sys
import json

LAST_VALUES_FILE = 'last_values.json'

def get_values_path():
    folder = os.path.dirname(os.path.abspath(sys.modules['__main__'].__file__))
    return os.path.join(folder, LAST_VALUES_FILE)

def load_last_values():
    path = get_values_path()
    if not os.path.exists(path):
        return {}
    with open(path, 'r') as f:
        return json.load(f)

def save_last_value(key, value):
    values = load_last_values()
    values[key] = value
    with open(get_values_path(), 'w') as f:
        json.dump(values, f, indent=2)

def ask_last(label, key):
    last = load_last_values().get(key)
    value = None
    while not value:
        value = input(f"{label} ({last}): ").strip() or last
    save_last_value(key, value)
    return value
