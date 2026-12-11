import numpy as np

rng=np.random.default_rng(55)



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

