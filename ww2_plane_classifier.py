# Import tkinter so I can build a simple windowed program the user can click and use.
import tkinter as tk

# Import messagebox so I can show friendly popup messages if the user enters bad data.
from tkinter import messagebox

# Import the Decision Tree classifier from Scikit Learn so the program can learn patterns from sample aircraft data.
from sklearn.tree import DecisionTreeClassifier
# Import math so I can calculate distance based confidence values for smoother percentage results.
import math


# Store the aircraft measurements used to train the machine learning model.
# Store the aircraft data as integrated records so each plane keeps its dimensions and type together.
aircraft_data = [
    {"name": "Boeing B 17 Flying Fortress", "dim": [103.75, 74.33], "pln": "Bomber"},
    {"name": "Consolidated B 24 Liberator", "dim": [110.00, 63.75], "pln": "Bomber"},
    {"name": "Avro Lancaster", "dim": [102.00, 69.25], "pln": "Bomber"},
    {"name": "Heinkel He 111", "dim": [74.17, 53.83], "pln": "Bomber"},
    {"name": "Junkers Ju 88", "dim": [65.58, 47.25], "pln": "Bomber"},

    {"name": "North American P 51 Mustang", "dim": [37.00, 32.25], "pln": "Fighter"},
    {"name": "Supermarine Spitfire", "dim": [36.83, 29.92], "pln": "Fighter"},
    {"name": "Messerschmitt Bf 109", "dim": [32.58, 29.33], "pln": "Fighter"},
    {"name": "Republic P 47 Thunderbolt", "dim": [40.78, 36.15], "pln": "Fighter"},
    {"name": "Grumman F6F Hellcat", "dim": [42.83, 33.58], "pln": "Fighter"},
    {"name": "Mitsubishi A6M Zero", "dim": [39.33, 29.75], "pln": "Fighter"},
    {"name": "Yakovlev Yak 3", "dim": [30.17, 27.92], "pln": "Fighter"}
]

# Build the feature list by pulling only the dimensions from each record.
features = [plane["dim"] for plane in aircraft_data]

# Build the label list by pulling only the aircraft type from each record.
labels = [plane["pln"] for plane in aircraft_data]

# Create the Decision Tree model and keep the leaves a little broader so the displayed percentages have more variation.
model = DecisionTreeClassifier(random_state=1, max_depth=3, min_samples_leaf=2)

# Train the model using the aircraft measurements and the matching aircraft types.
model.fit(features, labels)

# Create a helper function that finds the average dimensions for one aircraft class.
def average_dimensions(label_name):
    # Collect only the dimension pairs that belong to the requested class.
    matching_dims = [plane["dim"] for plane in aircraft_data if plane["pln"] == label_name]

    # Average the wing span values for that class.
    avg_wing = sum(dim[0] for dim in matching_dims) / len(matching_dims)

    # Average the fuselage length values for that class.
    avg_length = sum(dim[1] for dim in matching_dims) / len(matching_dims)

    # Return both average values as one list.
    return [avg_wing, avg_length]


# Store the average fighter dimensions so the program can compare user input against them.
fighter_center = average_dimensions("Fighter")

# Store the average bomber dimensions so the program can compare user input against them.
bomber_center = average_dimensions("Bomber")


# Create a helper function that measures how far one point is from another point.
def distance_between(point_a, point_b):
    # Return the straight line distance using the wing span and fuselage length values.
    return math.sqrt((point_a[0] - point_b[0]) ** 2 + (point_a[1] - point_b[1]) ** 2)


# Create a helper function that turns distance into smoother percentages for display.
def get_display_percentages(wing_value, length_value):
    # Store the user input as one coordinate pair.
    entered_point = [wing_value, length_value]

    # Measure the distance from the user input to the average fighter dimensions.
    fighter_distance = distance_between(entered_point, fighter_center)

    # Measure the distance from the user input to the average bomber dimensions.
    bomber_distance = distance_between(entered_point, bomber_center)

    # Add a very small value so division by zero never happens.
    fighter_score = 1 / (fighter_distance + 0.001)

    # Add a very small value so division by zero never happens.
    bomber_score = 1 / (bomber_distance + 0.001)

    # Add both scores together so they can be converted into percentages.
    total_score = fighter_score + bomber_score

    # Convert the fighter score into a percentage.
    fighter_percent = (fighter_score / total_score) * 100

    # Convert the bomber score into a percentage.
    bomber_percent = (bomber_score / total_score) * 100

    # Return both smoother percentage values.
    return fighter_percent, bomber_percent


# Create the main application window the user will see when opening the file.
root = tk.Tk()

# Set the title shown at the top of the program window.
root.title("WWII Radar Aircraft Classifier")

# Set the window size so the program looks large enough for a first time user.
root.geometry("760x700")

# Set a light background color so the text is easy to read.
root.configure(bg="#e8ecef")


# Create a title label so the user immediately knows what the program is about.
title_label = tk.Label(
    root,
    text="WWII Radar Aircraft Classifier",
    font=("Arial", 20, "bold"),
    bg="#e8ecef",
    fg="#1f2937"
)

# Place the title near the top of the window with spacing.
title_label.pack(pady=(20, 10))


# Create a short explanation so the user understands the purpose of the app.
explanation_label = tk.Label(
    root,
    text=(
        "This program uses a machine learning Decision Tree model to predict whether an "
        "incoming World War II aircraft is more likely to be a fighter or a bomber."
    ),
    font=("Arial", 11),
    bg="#e8ecef",
    fg="#111827",
    wraplength=680,
    justify="left"
)

# Show the explanation under the title.
explanation_label.pack(pady=(0, 12))


# Create directions so a first time user knows exactly what to do.
directions_label = tk.Label(
    root,
    text=(
        "Directions:\n"
        "1. Enter the wing span in feet.\n"
        "2. Enter the fuselage length in feet.\n"
        "3. Click Classify Aircraft to see the prediction.\n"
        "4. You can also use the sample buttons to try example aircraft values."
    ),
    font=("Arial", 11),
    bg="#e8ecef",
    fg="#111827",
    justify="left"
)

# Show the directions on the screen.
directions_label.pack(pady=(0, 18))


# Create a frame to hold the user input area so the layout stays organized.
input_frame = tk.Frame(root, bg="#dce3e8", bd=2, relief="groove")

# Display the input frame with padding.
input_frame.pack(padx=20, pady=10, fill="x")


# Create a label for the wing span input so the user knows what number to type there.
wing_label = tk.Label(
    input_frame,
    text="Wing Span in Feet:",
    font=("Arial", 12, "bold"),
    bg="#dce3e8",
    fg="#111827"
)

# Place the wing span label in the grid.
wing_label.grid(row=0, column=0, padx=12, pady=12, sticky="w")


# Create an entry box where the user types the wing span value.
wing_entry = tk.Entry(
    input_frame,
    font=("Arial", 12),
    width=20
)

# Place the wing span entry box next to its label.
wing_entry.grid(row=0, column=1, padx=12, pady=12)


# Create a label for the fuselage length input so the user knows what the second box is for.
length_label = tk.Label(
    input_frame,
    text="Fuselage Length in Feet:",
    font=("Arial", 12, "bold"),
    bg="#dce3e8",
    fg="#111827"
)

# Place the fuselage label in the second row.
length_label.grid(row=1, column=0, padx=12, pady=12, sticky="w")


# Create an entry box where the user types the fuselage length value.
length_entry = tk.Entry(
    input_frame,
    font=("Arial", 12),
    width=20
)

# Place the fuselage length entry box next to its label.
length_entry.grid(row=1, column=1, padx=12, pady=12)


# Create a label above the examples section so the user knows those buttons will fill values automatically.
examples_label = tk.Label(
    root,
    text="Quick Examples",
    font=("Arial", 14, "bold"),
    bg="#e8ecef",
    fg="#1f2937"
)

# Show the examples heading.
examples_label.pack(pady=(18, 8))


# Create a frame to hold the sample buttons.
example_frame = tk.Frame(root, bg="#e8ecef")

# Display the frame that will contain the example buttons.
example_frame.pack(pady=(0, 12))


# Create a label that will display the final aircraft prediction for the user.
result_label = tk.Label(
    root,
    text="Prediction: waiting for input",
    font=("Arial", 15, "bold"),
    bg="#e8ecef",
    fg="#0f172a"
)

# Show the prediction label below the buttons.
result_label.pack(pady=(14, 8))


# Create another label that can show extra detail such as the model confidence level.
detail_label = tk.Label(
    root,
    text="Model details will appear here after classification.",
    font=("Arial", 11),
    bg="#e8ecef",
    fg="#374151",
    wraplength=680,
    justify="left"
)

# Show the details label under the main result.
detail_label.pack(pady=(0, 18))


# Create a box to explain the training data in simple language for the user.
info_box = tk.Label(
    root,
    text=(
        "Training note:\n"
        "This classifier was trained on sample World War II aircraft size data. "
        "Larger aircraft measurements usually lean toward bomber predictions, while "
        "smaller aircraft measurements usually lean toward fighter predictions."
    ),
    font=("Arial", 10),
    bg="#dce3e8",
    fg="#111827",
    wraplength=680,
    justify="left",
    bd=2,
    relief="groove",
    padx=12,
    pady=12
)

# Show the training note near the bottom so the user learns what the model is doing.
info_box.pack(padx=20, pady=10, fill="x")


# Create a helper function that fills the entry boxes with example values.
def load_example(wing_value, length_value):
    # Clear the current wing span box before inserting the sample value.
    wing_entry.delete(0, tk.END)

    # Put the example wing span into the first input box.
    wing_entry.insert(0, str(wing_value))

    # Clear the current fuselage length box before inserting the sample value.
    length_entry.delete(0, tk.END)

    # Put the example fuselage length into the second input box.
    length_entry.insert(0, str(length_value))

    # Update the result area so the user knows the sample values were loaded and are ready to classify.
    result_label.config(text="Prediction: sample values loaded")
    
    # Update the detail area with a helpful reminder.
    detail_label.config(text="Now click Classify Aircraft to let the model predict the aircraft type.")


# Create a function that clears the user input and resets the result area.
def clear_fields():
    # Remove any text from the wing span entry box.
    wing_entry.delete(0, tk.END)

    # Remove any text from the fuselage length entry box.
    length_entry.delete(0, tk.END)

    # Reset the result label back to its default message.
    result_label.config(text="Prediction: waiting for input")

    # Reset the detail label so the user sees the starting message again.
    detail_label.config(text="Model details will appear here after classification.")


# Create the main function that runs when the user clicks the classify button.
def classify_aircraft():
    # Get the raw text currently typed in the wing span entry box.
    wing_text = wing_entry.get().strip()

    # Get the raw text currently typed in the fuselage length entry box.
    length_text = length_entry.get().strip()

    # Check if either input box is empty so the program can stop and help the user.
    if wing_text == "" or length_text == "":
        # Show a friendly warning message if the user forgot to fill in both boxes.
        messagebox.showwarning("Missing Input", "Please enter both the wing span and fuselage length.")
        
        # Stop the function here because the model needs both numbers.
        return

    try:
        # Convert the wing span text into a decimal number so the model can use it.
        wing_value = float(wing_text)

        # Convert the fuselage length text into a decimal number so the model can use it.
        length_value = float(length_text)
    except ValueError:
        # Show an error message if the user typed letters or symbols instead of numbers.
        messagebox.showerror("Invalid Input", "Please enter numbers only, such as 54 or 49.5.")
        
        # Stop the function because invalid text cannot be sent to the model.
        return

    # Check if the user entered zero or negative values, because aircraft dimensions must be positive.
    if wing_value <= 0 or length_value <= 0:
        # Show an error to guide the user toward realistic dimensions.
        messagebox.showerror("Invalid Size", "Please enter values greater than zero.")
        
        # Stop the function because zero or negative aircraft sizes do not make sense here.
        return

    # Ask the trained model to predict the aircraft type using the two user measurements.
    prediction = model.predict([[wing_value, length_value]])[0]

    # Calculate smoother display percentages based on how close the input is to each class average.
    fighter_percent, bomber_percent = get_display_percentages(wing_value, length_value)

    # Update the main result label so the user can clearly see the predicted aircraft type.
    result_label.config(text=f"Prediction: This aircraft is likely a {prediction}")

    # Update the detail label with more explanation and the model confidence percentages.
    detail_label.config(
        text=(
            f"Entered values: wing span = {wing_value:.1f} feet, fuselage length = {length_value:.1f} feet.\n"
            f"Fighter confidence: {fighter_percent:.1f}%\n"
            f"Bomber confidence: {bomber_percent:.1f}%"
        )
    )


# Create a button that loads a famous fighter example into the input boxes.
fighter_example_button = tk.Button(
    example_frame,
    text="Load Fighter Example",
    font=("Arial", 11, "bold"),
    bg="#cfd8df",
    fg="#111827",
    width=20,
    command=lambda: load_example(54, 29)
)

# Place the fighter example button in the example frame.
fighter_example_button.grid(row=0, column=0, padx=10, pady=6)


# Create a button that loads a famous bomber example into the input boxes.
bomber_example_button = tk.Button(
    example_frame,
    text="Load Bomber Example",
    font=("Arial", 11, "bold"),
    bg="#cfd8df",
    fg="#111827",
    width=20,
    command=lambda: load_example(141, 99)
)

# Place the bomber example button beside the fighter example button.
bomber_example_button.grid(row=0, column=1, padx=10, pady=6)


# Create a frame to hold the main action buttons.
button_frame = tk.Frame(root, bg="#e8ecef")

# Display the frame that contains the main action buttons.
button_frame.pack(pady=10)


# Create the main classify button the user clicks to get a prediction from the machine learning model.
classify_button = tk.Button(
    button_frame,
    text="Classify Aircraft",
    font=("Arial", 12, "bold"),
    bg="#b8c5cf",
    fg="#111827",
    width=18,
    command=classify_aircraft
)

# Place the classify button on the screen.
classify_button.grid(row=0, column=0, padx=10, pady=8)


# Create a clear button so the user can quickly reset the form and try again.
clear_button = tk.Button(
    button_frame,
    text="Clear Inputs",
    font=("Arial", 12, "bold"),
    bg="#b8c5cf",
    fg="#111827",
    width=18,
    command=clear_fields
)

# Place the clear button beside the classify button.
clear_button.grid(row=0, column=1, padx=10, pady=8)


# Create a label at the bottom that gives the user one more helpful reminder.
footer_label = tk.Label(
    root,
    text="Tip: Try small dimensions for fighters and large dimensions for bombers.",
    font=("Arial", 10, "italic"),
    bg="#e8ecef",
    fg="#4b5563"
)

# Show the tip at the bottom of the window.
footer_label.pack(pady=(8, 20))


# Start the Tkinter event loop so the window stays open and responds to user clicks.
root.mainloop()