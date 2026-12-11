import numpy as np
import matplotlib.pyplot as plt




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


def f(x,y):
    return x*np.e**(-y)



rng=np.random.default_rng(55)

inputs_dict = {
    "normal": ("normal", 0.0, 1.0),       # X is Normal with mean 0 and sigma 1
    "poisson": ("poisson", 1.0),          # Y is Poisson with mean 1
    "constant": ("constant", 1),          # A is a constant value 1
    "empirical": ("empirical", [2, 3]),   # B is picked randomly from the measurements
    
}
from collections.abc import Callable

def monte_carlo(rng: np.random.Generator, f:Callable, inputs: list[tuple], n_samples: int ) -> np.array:
    """Propagates uncertain results through a function f through monte carlo
    
    args: 
        f (function):
            The function to propragate through

        distribution: The type of distribution, that takes one tuple per distribution. Written as:
            [("normal",mean,error),("poisson",lam)]

        n_samples: 
            Amount of samples to draw

        Returns: 
            f(*samples): The samples from the distribution through f
        Raises:
            ValueError: If distribution is not poisson or normal
                
    """
    

    samples = []
  

    for distribution in inputs:
        kind = distribution[0]

        if kind == "constant":
            value = distribution[1]
            samples.append(np.full(n_samples,value))


        elif kind == "normal":
            mean = distribution [1]
            error = distribution [2]
            samples.append(rng.normal(loc=mean, scale=error, size=n_samples))

        elif kind == "poisson":
            lam=distribution[1]
            samples.append(rng.poisson(lam=lam,size=n_samples))
        elif kind == "empirical":
            observations = np.asarray(distribution[1])
            samples.append(rng.choice(observations, size=n_samples, replace=True))

        else:
            raise ValueError("Unknown distribution")
    return f(*samples)


f_values=monte_carlo(rng,f,[inputs_dict["normal"],inputs_dict["constant"]],100000)
print(f_values)
print(len(f_values))




plt.hist(f_values, bins=500)
plt.xlabel("f(x, y)")
plt.ylabel("Count")
plt.show()