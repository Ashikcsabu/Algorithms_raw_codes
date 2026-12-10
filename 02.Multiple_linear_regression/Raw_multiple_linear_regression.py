
import numpy as np

# Input number of features
features = int(input("Enter number of independent variables: "))

# Input number of observations
n = int(input("Enter number of observations: "))

# Input feature values
X = []

for i in range(features):
    x = list(map(float, input(f"Enter X{i+1} values: ").split(",")))

    if len(x) != n:
        raise ValueError("Number of values must match observations.")

    X.append(x)

# Input target variable
y = list(map(float, input("Enter Y values: ").split(",")))

if len(y) != n:
    raise ValueError("Y values must match observations.")

# Convert features into matrix
X = np.array(X).T

# Add intercept column
X_new = np.c_[np.ones(n), X]

# Apply Normal Equation
beta = np.linalg.pinv(X_new.T @ X_new) @ X_new.T @ y

# Display coefficients
print("\nIntercept:", beta[0])

for i in range(features):
    print(f"Coefficient X{i+1}:", beta[i+1])

# Prediction on training data
y_pred = X_new @ beta

print("\nPredictions:", y_pred)

# Predict new values
while True:

    choice = input("\nEnter 'predict' to continue or 'exit' to stop: ")

    if choice.lower() == "exit":
        break

    elif choice.lower() == "predict":

        new_data = []

        for i in range(features):
            value = float(input(f"Enter new X{i+1} value: "))
            new_data.append(value)

        # Add intercept
        new_data = np.r_[1, new_data]

        # Calculate prediction
        prediction = new_data @ beta

        print("Predicted Y value:", prediction)

    else:
        print("Invalid input.")
