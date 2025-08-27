import numpy as np
import matplotlib.pyplot as plt

mean = 0
std_dev = 1
sample_size = 1000


random_numbers = np.random.normal(loc=mean , scale= std_dev , size= sample_size)
plt.plot( random_numbers  )
