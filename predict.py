import joblib
import pandas as pd

model = joblib.load("machine_failure_model.pkl")

print("Enter Machine Details")

type_value = int(input("Type (0,1,2): "))
air_temp = float(input("Air Temperature [K]: "))
process_temp = float(input("Process Temperature [K]: "))
rpm = int(input("Rotational Speed [rpm]: "))
torque = float(input("Torque [Nm]: "))
tool_wear = int(input("Tool Wear [min]: "))

new_machine = pd.DataFrame({
    'Type': [type_value],
    'Air temperature [K]': [air_temp],
    'Process temperature [K]': [process_temp],
    'Rotational speed [rpm]': [rpm],
    'Torque [Nm]': [torque],
    'Tool wear [min]': [tool_wear]
})

prediction = model.predict(new_machine)

if prediction[0] == 1:
    print("\n Machine Failure Predicted")
else:
    print("\n No Machine Failure Predicted")