
import numpy as np

# Input features
x1 = list(map(float, input("Enter X1 (Brightness): ").split(",")))
x2 = list(map(float, input("Enter X2 (Screen-on time): ").split(",")))
x3 = list(map(float, input("Enter X3 (CPU usage): ").split(",")))
x4 = list(map(float, input("Enter X4 (Mobile data usage): ").split(",")))
x5 = list(map(float, input("Enter X5 (Background apps): ").split(",")))
x6 = list(map(float, input("Enter X6 (Battery temperature): ").split(",")))

# Target variable
y = list(map(float, input("Enter Y (Battery consumption): ").split(",")))

# Finding number of observations
n = len(y)

# Checking input lengths
if not all(len(x) == n for x in [x1, x2, x3, x4, x5, x6]):
    raise ValueError("All input feature lists must have the same length.")

# Combining features into a matrix
X = np.column_stack((x1, x2, x3, x4, x5, x6))

# Adding intercept column
X_new = np.c_[np.ones(n), X]

# Applying Normal Equation
beta = np.linalg.pinv(X_new.T @ X_new) @ X_new.T @ y

# Displaying coefficients
print("\nIntercept:", beta[0])
print("Feature coefficients:", beta[1:])

# Prediction on training data
y_pred = X_new @ beta
print("\nPredictions:", y_pred)


# Predict new input
def predict():

    print("\nEnter new smartphone usage details:")

    new_data = list(map(float, input(
        "Brightness, Screen-on time, CPU usage, "
        "Mobile data, Background apps, Temperature: "
    ).split(",")))

    if len(new_data) != 6:
        print("Please enter exactly 6 feature values.")
        return

    new_data = np.array(new_data)

    # Adding intercept
    new_data = np.r_[1, new_data]

    # Prediction
    prediction = new_data @ beta

    print("Predicted battery consumption:", prediction)


while True:

    user_input = input("\nEnter 'predict' to continue or 'exit' to stop: ")

    if user_input.lower() == "exit":
        break

    if user_input.lower() == "predict":
        predict()
    else:
        print("Invalid input.")
