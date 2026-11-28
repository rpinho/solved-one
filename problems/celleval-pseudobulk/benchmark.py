"""Aggregate sparse single-cell counts by perturbation without changing values."""
import json

import anndata as ad
from cell_eval._types import PerturbationAnndataPair
import numpy as np
import pandas as pd
from scipy import sparse


def prepare(installed, work, seed):
    rng = np.random.default_rng(seed)
    rows, genes = 12000, 2400
    labels = np.tile([f"pert-{i:02d}" for i in range(32)], rows // 32)
    rng.shuffle(labels)
    obs = pd.DataFrame({"perturbation": labels}, index=[f"cell-{i}" for i in range(rows)])
    counts = sparse.random(
        rows, genes, density=0.02, random_state=rng,
        data_rvs=lambda n: rng.integers(1, 8, size=n).astype("f4"), dtype=np.float32,
    )
    inputs = {"CSR": ad.AnnData(X=counts.tocsr(), obs=obs),
              "CSC": ad.AnnData(X=counts.tocsc(), obs=obs)}

    def sample():
        def call():
            output = {}
            for name, adata in inputs.items():
                groups, counts = PerturbationAnndataPair._bulk_anndata(adata, "perturbation")
                output[name + "-groups"] = json.dumps(groups.tolist()).encode()
                output[name + "-means"] = (counts,)
            return output

        return call

    return sample
