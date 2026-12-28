# A Python Package for Ease-of-use Uncertainty Propagation

# Why this exists:
This package exists to help propagate errors for when you have data that does not give an accurate error. By propagating with Monte Carlo simulation you can find a more accurate result for the error on your data.
It allows you to propagate data from whataver distribution you like, put it in a function and propagate the error

## Installation
1. Download the package and go into the folder "Mandatory project"

2. Activate the your conda environment (It needs numpy and matplotlib, and needs to be python 3.10 or newer)

3. Install the package

...
pip install -e. 
...
## Main API
### Random input blueprint
All inputs are based on the class 'RandomInput'. To be a RandomInput you must have a method called sample(rng) that returns one random value

### Inputs
- `Constant(value)`: always returns the same value, for example `Constant(9.82)`
- `Empirical(observations)`: picks a random value from a list of measurements, for example `Empirical([2.1, 2.3, 2.2])`
- `Model(model)`: uses a function you have written yourself. The function must take an `rng` and return one random value
- `Normal(mean, std)`: normal distribution, for example `Normal(50, 2)` for 50 ± 2
- `Uniform(low, high)`: all values between `low` and `high` are equally likely
- `Poisson(lam)`: Poisson distribution with mean `lam`

### The propagation formula
- - `rng`: random number generator from NumPy, for example `np.random.default_rng(42)`
- `f`: the function you want to propagate the errors through
- `inputs`: a list of inputs, in the same order as the arguments of `f`
- `n_samples`: how many random values to draw from each input
It draws `n_samples` random values from each input and puts them in `f`. You get an array with all the results, where the mean is your result and the standard deviation is the error.

## Minimal Example
Here we find how far a cannonball flies when the speed and the angle are uncertain:

```python
import numpy as np
from montecarlo.propagation import Normal, Uniform, Constant, propagate

# The function we want to propagate the errors through
def cannon_range(v, angle, g):
    return v**2 * np.sin(2 * angle) / g

# One input for each argument, in the same order as in the function
inputs = [
    Normal(50, 2),      # v: 50 +- 2 m/s
    Uniform(0.7, 0.8),  # angle: between 0.7 and 0.8 radians
    Constant(9.82)      # g: always 9.82 m/s^2
]

# Draw 10000 samples and calculate the range for each of them
rng = np.random.default_rng(42)
results = propagate(rng, cannon_range, inputs, 10000)

print(f"Range: {np.mean(results):.1f} +- {np.std(results):.1f} m")
```

This prints:

```
Range: 253.7 +- 20.4 m
```
