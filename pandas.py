import pandas as pd
import matplotlib.pyplot as plt
df = pd.DataFrame(dict(data=[2, 4, 1, 5, 9, 6, 0, 7]))
fig, ax = plt.subplots()
print(&#39; Mean:&#39;)
print(df.mean(axis = 0))
df[&#39;data&#39;].plot(kind=&#39;bar&#39;, color=&#39;red&#39;)
plt.axhline(y = 4.25, color = &#39;b&#39;, linestyle = &#39;-&#39;)
plt.legend([&#39;mean&#39;])
plt.show()



















import pandas as pd
import matplotlib.pyplot as plt

# Create a DataFrame
df = pd.DataFrame(dict(data=[2, 4, 1, 5, 9, 6, 0, 7]))

# Calculate the mean
mean_value = df.mean(axis=0)

# Print the mean
print('Mean:')
print(mean_value)

# Plot the data
fig, ax = plt.subplots()
df['data'].plot(kind='bar', color='red')
plt.axhline(y=mean_value['data'], color='b', linestyle='-')
plt.legend(['mean'])
plt.show()
