x=list(map(int,input("Enter the list1 (X) : ").split(",")))
y=list(map(int,input("Enter the list2 (Y) : ").split(",")))

n=len(x)
x_bar=sum(x)/n
y_bar=sum(y)/n

num=0
den=0

for i in range(n):
    num+=(x[i]-x_bar)*(y[i]-y_bar)
    den+=(x[i]-x_bar)**2

b1=num/den
b0=y_bar-b1*x_bar
print("Slope : ",b1)
print("Intercept : ",b0)

def predict(x_new):
    return(b0+b1*x_new)

while True:
    user_input = input("Enter x value (or 'exit' to stop): ")

    if user_input.lower() == "exit":
        break

    x_new = float(user_input)
    y_pred = predict(x_new)
    print("Predicted y:", y_pred)