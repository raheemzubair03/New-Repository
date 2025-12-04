import numpy as np

# Example dataset: years of experience (x) and salary in thousands (y)
x = np.array([1, 3, 5])  # years of experience
y = np.array([30, 50, 70])  # corresponding salaries in thousands

# Step 1: Compute means
x_mean = np.mean(x)
y_mean = np.mean(y)

# Step 2: Compute slope (m) and intercept (b)
m = np.sum((x - x_mean) * (y - y_mean)) / np.sum((x - x_mean)**2)
b = y_mean - m * x_mean

print(f"Slope (m): {m}")
print(f"Intercept (b): {b}")

# Step 3: Define a prediction function
def predict_salary(years_experience):
    return m * years_experience + b

# Step 4: Predict salaries for 7, 10, and 0 years
predictions = {
    "7 years": predict_salary(7),
    "10 years": predict_salary(10),
    "0 years": predict_salary(0)
}

for years, salary in predictions.items():
    print(f"Predicted salary for {years}: {salary} thousands")

# Optional: Using numpy's polyfit for verification
m_np, b_np = np.polyfit(x, y, 1)
print(f"Verification using numpy.polyfit -> slope: {m_np}, intercept: {b_np}")