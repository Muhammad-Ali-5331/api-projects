from tkinter import *  # Import all tkinter functions and classes
import requests  # Import requests module to handle API calls


# ---------------------------- Fetch Quote from API ------------------------------- #

def get_quote():
    """Fetch a random Kanye West quote from an online API (kanye.rest).

    - Makes a GET request to the API.
    - Extracts the JSON response, retrieves the quote, and updates the Canvas text element.
    """
    # Send a GET request to the API and fetch the response
    response = requests.get("https://api.kanye.rest")

    # Convert the response to JSON format to extract data
    fetched_data = response.json()

    # Get the 'quote' field from the fetched JSON data
    quote = fetched_data["quote"]

    # Update the Canvas item (quote text) with the fetched quote
    background.itemconfig(quote_txt, text=quote)


# ---------------------------- UI SETUP ------------------------------- #

# Create the main window
window = Tk()
window.title("Kanye Says...")  # Set window title
window.config(pady=50, padx=50)  # Add padding around the window

# Create a Canvas to display the background image and the Kanye quote text
background = Canvas()
background.config(width=300, height=414, bd=0, highlightthickness=0)  # Set size and remove borders
BACKGROUND_IMG = PhotoImage(file="background.png")  # Load the background image file
background.create_image(150, 206, image=BACKGROUND_IMG)  # Add the image to the canvas at the center

# Create a text item on the Canvas to display the Kanye quote
quote_txt = background.create_text(150, 206, text="", font=("Arial", 20, 'bold'), fill="white", width=250)
background.pack()  # Place the Canvas in the window

# Create a button with Kanye's face to fetch a new quote when clicked
kanye_face_button = Button(command=get_quote)  # Set the button's command to call get_quote function
KANYE_IMG = PhotoImage(file="kanye.png")  # Load Kanye's face image for the button
kanye_face_button.config(image=KANYE_IMG, highlightthickness=0)  # Set the button's image and remove border
kanye_face_button.pack()  # Place the button in the window

# Automatically fetch a quote when the application starts
get_quote()

# Start the Tkinter event loop to display the window
window.mainloop()