"""Simulate repeated two-photon experiments on a CPU backend."""
import json
import math

import numpy as np
import perceval as pcvl


def prepare(installed, work, seed):
    phase = np.random.default_rng(seed).uniform(0.09, 0.29)

    def cell(index):
        return pcvl.catalog["mzi phase last"].build_circuit(
            theta_a=0.42, theta_b=0.42, phi_a=math.pi + 0.1 * index, phi_b=math.pi / 2,
        )

    experiment = pcvl.Experiment(pcvl.GenericInterferometer(24, cell))
    experiment.with_input(pcvl.FockState([1, 1] + [0] * 22))
    changed = pcvl.Experiment(
        pcvl.Circuit(2).add(0, pcvl.BS()).add(0, pcvl.PS(phase)).add(0, pcvl.BS())
    )
    changed.with_input(pcvl.FockState([1, 0]))

    def sample():
        pcvl.random_seed(809)
        computer = pcvl.SimulatedComputer("SLOS")
        computer.compute_physical_logical_perf(True)
        phase_control = pcvl.SimulatedComputer("SLOS")
        phase_control.noise = pcvl.NoiseModel(phase_imprecision=0.05)

        def call():
            output = {}
            for name, engine, device in (
                ("ideal", computer, experiment), ("phase", phase_control, changed)
            ):
                result = engine.probs(device, compilation_seed=809)
                states = sorted((str(state), float(prob).hex()) for state, prob in result["results"].items())
                output[name + "-states"] = json.dumps(states).encode()
                output[name + "-performance"] = (
                    np.array([result[key] for key in sorted(result) if key.endswith("perf")]),
                )
            return output

        return call

    return sample
