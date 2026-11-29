"""Simulate repeated two-photon experiments on a CPU backend."""
import json
import math

import numpy as np
import perceval as pcvl


REPETITIONS = 1280


def prepare(installed, work, seed):
    rng = np.random.default_rng(seed)
    mesh_phase = pcvl.P("mesh_phase")
    noisy_phase = pcvl.P("noisy_phase")

    def cell(index):
        return pcvl.catalog["mzi phase last"].build_circuit(
            theta_a=0.42, theta_b=0.42, phi_a=mesh_phase if index == 0 else math.pi + 0.1 * index,
            phi_b=math.pi / 2,
        )

    experiment = pcvl.Experiment(pcvl.GenericInterferometer(24, cell))
    experiment.with_input(pcvl.FockState([1, 1] + [0] * 22))
    changed = pcvl.Experiment(
        pcvl.Circuit(2).add(0, pcvl.BS()).add(0, pcvl.PS(noisy_phase)).add(0, pcvl.BS())
    )
    changed.with_input(pcvl.FockState([1, 0]))

    def sample():
        pcvl.random_seed(809)
        computer = pcvl.SimulatedComputer("SLOS")
        computer.compute_physical_logical_perf(True)
        phase_control = pcvl.SimulatedComputer("SLOS")
        phase_control.noise = pcvl.NoiseModel(phase_imprecision=0.05)

        def call():
            mesh_phase.set_value(math.pi + rng.uniform(0.09, 0.29))
            noisy_phase.set_value(rng.uniform(0.09, 0.29))
            for name, engine, device in (
                ("ideal", computer, experiment), ("phase", phase_control, changed)
            ):
                result = engine.probs(device, compilation_seed=809)
                states = sorted((str(state), float(prob).hex()) for state, prob in result["results"].items())
                performance = np.array([result[key] for key in sorted(result) if key.endswith("perf")])
                yield name, json.dumps(states).encode(), performance

        def repeated():
            # One JSON line and one typed performance array per circuit per repetition.
            records = {"ideal": [], "phase": []}
            for _ in range(REPETITIONS):
                for name, states, performance in call():
                    records[name].append((states, performance))
            output = {}
            for name, runs in records.items():
                states, performance = zip(*runs)
                output[name + "-states"] = b"\n".join(states)
                output[name + "-performance"] = performance
            return output

        return repeated

    return sample
