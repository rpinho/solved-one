"""Resolve compatible and incompatible Hall settings for a public example."""
from dataclasses import fields
import json

import numpy as np
from spglib import get_symmetry_dataset, SpglibError


def prepare(installed, work, seed):
    # Public eight-atom reproducer from spglib issue #290.
    scale = np.random.default_rng(seed).uniform(0.99, 1.01)
    lattice = scale * np.diag([6.00928334, 5.47298311, 5.04311406])
    positions = [
        [0.85658281, 0.07195311, 0.25], [0.14341719, 0.92804689, 0.75],
        [0.14341719, 0.57195311, 0.25], [0.85658281, 0.42804689, 0.75],
        [0.26017905, 0.01230454, 0.25], [0.73982095, 0.98769546, 0.75],
        [0.73982095, 0.51230454, 0.25], [0.26017905, 0.48769546, 0.75],
    ]
    cell = (lattice, positions, [9] * 4 + [81] * 4)
    cubic = (np.eye(3) * (4 * scale), [[0, 0, 0], [0.5, 0.5, 0.5]], [1, 1])

    def sample():
        def call():
            output = {}
            for name, structure, hall in (
                ("incompatible", cell, 275), ("compatible", cell, 269), ("automatic", cubic, 0)
            ):
                try:
                    dataset = get_symmetry_dataset(structure, hall_number=hall)
                except SpglibError as exc:
                    output[name] = json.dumps((type(exc).__name__, str(exc))).encode()
                    continue
                if dataset is None:
                    output[name] = b"null"
                    continue
                for field in fields(dataset):
                    value = getattr(dataset, field.name)
                    index = name + "-" + field.name
                    if isinstance(value, np.ndarray):
                        output[index] = (value,)
                    else:
                        output[index] = json.dumps(value).encode()
            return output

        return call

    return sample
