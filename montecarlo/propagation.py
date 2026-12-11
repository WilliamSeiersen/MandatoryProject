import numpy as np





def normal(mean: float , error: float, n_samples: int) -> np.ndarray:

    """ Draws n_samples from a random gaussian distribution with a centered mean, and a standard deviation error
    Args:
        mean - float:
        The mean of the normal distribution and center of the distribution

        error - float
        Standard deviation of the normal distribution

        n_samples: int
        Number of random variables to draw
    
    Returns:
        data - np.ndarray
        An array of with n_samples drawn from the normal distribution

        
    
    """
    data = rng.normal(loc=mean, scale=error, size=n_samples)
    return data



from collections.abc import Callable

def monte_carlo(f:Callable, distribution:list[tuple], n_samples: int ) -> np.array:
    rng=np.random.default_rng(55)

    samples = []

    if distribution[0] == "Normal" or distribution[0] == "normal":
        mean = distribution [1]
        error = distribution [2]
        samples.append(rng.normal(loc=mean, scale=error, size=n_samples))
    elif distribution[0] == "Poisson" or distribution[0] == "poisson":
        lam=distribution[1]
        samples.append(rng.poisson(lam=lam,size=n_samples))
    else:
        raise ValueError(f"Unknown distribution {distribution[0]}")
    return f(*samples)

