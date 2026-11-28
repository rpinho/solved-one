# Copyright 2012-2017 Stanford University and the Authors
# SPDX-License-Identifier: LGPL-2.1-or-later
"""Check pair order and independently reduced distances from MDTraj PR #2241."""

import itertools
from pathlib import Path

import mdtraj as md
import numpy as np


def test_closest_heavy_pair_order():
    pdb = Path(md.__file__).parents[1] / "mdtraj-tests" / "data" / "1vii_sustiva_water.pdb"
    trajectory = md.load(pdb)[:2]
    assert trajectory.n_frames == 2
    requested = [(12, 4), (0, 10), (4, 12), (0, 10)]
    actual, pairs = md.compute_contacts(trajectory, requested)
    expected = []
    for left, right in requested:
        members = [
            [a.index for a in trajectory.topology.residue(r).atoms if a.element != md.element.hydrogen]
            for r in (left, right)
        ]
        atom_pairs = list(itertools.product(*members))
        expected.append(md.compute_distances(trajectory, atom_pairs).min(axis=1))
    np.testing.assert_array_equal(pairs, requested)
    np.testing.assert_array_equal(actual, np.column_stack(expected))
