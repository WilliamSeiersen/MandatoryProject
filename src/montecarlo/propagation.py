import numpy as np
import matplotlib.pyplot as plt


from collections.abc import Callable
from typing import Any
import numpy as np 

rng=np.random.default_rng(55)


class RandomInput:


    """Basic class for representing random variables""" 
    def sample(self, rng: np.random.Generator) -> Any:
        ... # leave unspecified - this is going to be different across different kinds of inputs



class Model(RandomInput): # By putting `RandomInput` in () we indicate to python that `Model` must follow its blueprint
                          # This is called "inheritance"; `Model` is now a daugther class of `RandomInput`
                          #   and we can use `RandomInput` when we type hint it. 
    def __init__(self, model: Callable[[np.random.Generator], Any]) -> None:
        self.model = model # store the function as an attribute

    def sample(self, rng: np.random.Generator) -> Any:
        return self.model(rng) # when asking for a random number, return call the provided model function

class Constant(RandomInput):
    """Input that always returns the same (I.e constant)"""
    def __init__(self,value: any) -> None:
        self.value = value
    def sample(self,rng: np.random.Generator) -> Any:
        return self.value


class Empirical(RandomInput):
    """Input that picks random values from a set of obvservations"""
    def __init__(self, observations: list | tuple | set) -> None:
        self.observations = observations

    def sample(self,rng: np.random.Generator) -> Any:
        return rng.choice(self.observations)










# definition of a Normal class - think of the class as a blue print for _any_ normal distribution
class Normal:
    def __init__(self, mean: float, std: float) -> None:
        # store mean and std as attributes
        self.mean = mean 
        self.std = std

    def sample(self, rng: np.random.Generator) -> float:
        # draw random numbers using the provided mean and std by calling the `sample` method
        return rng.normal(self.mean, self.std)












# declare a variable X to be a normal distributed input:
X = Normal(0.0, 1.0) # stores 0.0 and 1.0 as the self.mean and self.std attributes
# X is an "instance" of the class, made using the blue print we defined above

# Ask for a random number from the distribution:
x = X.sample(rng) # provide an rng and get a number back

class Uniform:
    def __init__(self,low: float, high: float) -> None:
        self.low = low
        self.high = high
    def sample(self,rng: np.random.Generator) -> float:
        return rng.uniform(self.low,self.high)


class Poisson:
    def __init__(self,lam: int) -> None:
        self.lam = lam
    def sample(self,rng: np.random.Generator) -> float:
        return rng.poisson(self.lam)
    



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







from collections.abc import Callable

inputs_dict = {
    "normal": ("normal", 35.0, 1.0),       # X is Normal with mean 0 and sigma 1
    "poisson": ("poisson", 1.0),          # Y is Poisson with mean 1
    "constant": ("constant", 1),          # A is a constant value 1
    "empirical": ("empirical", [2, 3]),  # B is picked randomly from the measurements
    "Uniorm":("uniform",1,-1)            #C Draws values randomly between -1 and 1 with each value equally likely" 
    
    }


def propagate(rng: np.random.Generator, f:Callable, inputs: list[tuple], n_samples: int ) -> np.array:
    """Propagates uncertain results through a function f through monte carlo
    
    args: 
        f (function):
            The function to propragate through

        distribution: The type of distribution, that takes one tuple per distribution. Written as:
            [("normal",mean,error),("poisson",lam)] or whatever distribution yo uwant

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

        elif kind == "uniform":
            low=distribution[1]
            high=distribution[2]
            samples.append(rng.uniform(low,high,size=n_samples))


        else:
            raise ValueError("Unknown distribution")
    return f(*samples)





def plot_histogram(data: np.ndarray, bins: int, xlabel:  str, ylabel: str, mean: float, sigma: float, color: str, label: str,title: str) -> None:
    """ Plot a histogram over the data with lines at ±σ marking sigma and a line marking the mean
    Args: 
        data: The values to plot
        bins: Amount of bins
        xlabel: The xlabel
        ylabel: The ylabel
        mean: The mean value of the data
        sigma. The standard deviation of the data
        color: The color of the bars
        label: The label on the histogram
        title: The title of the plot

    Returns:
            none. It plots the histogram


    """
    plt.hist(data,bins=bins,label=label,color=color)
    plt.axvline(mean, color="red", linestyle="--", label=f"Mean: {mean:.2f}")
    plt.axvline(mean + sigma, color="red", linestyle=":", label=f"±σ: {sigma:.2f}")
    plt.axvline(mean - sigma, color="red", linestyle=":")
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.title(title)
    plt.legend()








