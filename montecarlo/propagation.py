import numpy as np

rng=np.random.default_rng(55)



def normal(mean: float , error: float, n_samples: float) -> float:
    return(rng.normal(loc=mean, scale=error, size=n_samples))

print(normal(2,2,15))
