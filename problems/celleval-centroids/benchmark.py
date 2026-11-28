"""Build the group-centroid matrices fed to clustering comparison."""
import json

import anndata as ad
from cell_eval.metrics._anndata import ClusteringAgreement
import numpy as np
import pandas as pd
from scipy import sparse


def prepare(installed, work, seed):
    rng = np.random.default_rng(seed)
    rows, features = 24576, 3000
    groups = np.repeat([f"pert-{i:03d}" for i in range(192)], 128)
    rng.shuffle(groups)
    obs = pd.DataFrame({"guide": groups}, index=[f"cell-{i}" for i in range(rows)])
    matrix = sparse.random(
        rows, features, density=0.012, random_state=rng,
        data_rvs=lambda n: rng.integers(1, 16, size=n), dtype=np.float64,
    )
    adata = ad.AnnData(X=matrix.tocsr(), obs=obs)
    adata.obsm["alternate"] = matrix.tocsc()

    def sample():
        def call():
            output = {}
            for key in (None, "alternate"):
                centers = ClusteringAgreement._centroid_ann(adata, "guide", "pert-000", key)
                output[f"{key}-groups"] = json.dumps(centers.obs["guide"].tolist()).encode()
                output[f"{key}-centers"] = (centers.X,)
            return output

        return call

    return sample
