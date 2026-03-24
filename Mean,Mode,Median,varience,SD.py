import statistics as stats
# sample data 
data = [5,8,12,15,8,7,8,10]
# Mean
mean_value= stats.mean(data)
# Median 
median_value = stats.median(data)
# Mode
mode_value = stats.mode(data)
print("Data:", data)
print("Mean:", mean_value)
print("Median:", median_value)
print("Mode:", mode_value)

# Varience 
variance_value = stats.variance(data)

# Standard Deviation
stdev_value = stats.stdev(data)
print("Varience:", variance_value)
print("Standard Deviation:", stdev_value) 
