import numpy as np 
import statistics

values = [10, 12, 12, 13, 100]

print('Mean:', np.mean(values))
print('Median:', np.median(values))
print('Mode:', statistics.mode(values))