import pandas as pd
from sklearn.linear_model import LinearRegression

# ---------------------------
# Step 1: Prepare Dataset
# ---------------------------
data = pd.DataFrame({
    'Hours': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'Marks': [35, 45, 50, 60, 70, 78, 85, 88, 92, 95]
})

# Separate features (X) and target (y)
X = data[['Hours']]  # Independent variable
y = data['Marks']    # Dependent variable

# ---------------------------
# Step 2: Train Model
# ---------------------------
model = LinearRegression()
model.fit(X, y)

# ---------------------------
# Step 3: Take User Input
# ---------------------------
try:
    study_hours = float(input("Enter number of study hours: "))
    
    # ---------------------------
    # Step 4: Make Prediction
    # ---------------------------
    predicted_marks = model.predict([[study_hours]])
    print(f"Predicted Marks: {predicted_marks[0]:.2f}")

except ValueError:
    print("Invalid input. Please enter a numeric value.")
