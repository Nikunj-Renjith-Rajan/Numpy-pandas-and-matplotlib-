#We need to find the outliers here and then remove them
import numpy as np
import matplotlib.pyplot as plt

dataset=np.array([42,44,45,46,47,47,48,48,49,49,50,50,50,51,51,51,52,52,52,53,53,53,54,54,54,55,55,55,56,56,56,57,57,58,58,59,59,60,60,61,61,62,63,64,65,66,67,68,69,70,20,95])
dataset.sort()

q1=np.percentile(dataset,25)
q2=np.median(dataset)
q3=np.percentile(dataset,75)
iqr=q3-q1
lf=q1-(1.5*iqr)                 #lower fence
uf=q3+(1.5*iqr)                 #upper fence

outliers=dataset[(dataset>uf) | (dataset<lf)]
print(f"The set of outliers is {outliers}")

result = dataset[~np.isin(dataset, outliers)]
print(result)

plt.boxplot([dataset,result])           #We can clearly see that the outliers are removed in the second plot
plt.show()
