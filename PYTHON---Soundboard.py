import tkinter as tk
from playsound import playsound
import threading
import os

# --- Configuration ---
# NOTE: Replace these paths with the actual paths to your sound files
# The code assumes your sound files are in the same directory as this script.

SOUND_FILES = {
    "Button 1: Chill": "sound1.mp3",
    "Button 2: Punch": "sound2.mp3",
    "Button 3: Alert": "sound3.mp3",
}

# --- Sound Playing Function ---

def play_sound(file_path):
    """
    Plays the specified sound file in a separate thread to prevent 
    the GUI from freezing while the sound is playing.
    """
    if not os.path.exists(file_path):
        print(f"Error: Sound file not found at {file_path}")
        return

    # Use a thread to play the sound asynchronously
    t = threading.Thread(target=playsound, args=(file_path,))
    t.start()
    print(f"Playing sound: {file_path}")

# --- GUI Setup ---

class SoundboardApp:
    def __init__(self, master):
        self.master = master
        master.title("Visual Soundboard")
        master.configure(bg="#2c3e50")  # Dark background for a modern look

        # Calculate directory of the script to find sound files
        self.script_dir = os.path.dirname(os.path.abspath(__file__))

        self.create_widgets()

    def create_widgets(self):
        # Create a frame to hold the buttons
        button_frame = tk.Frame(self.master, bg="#2c3e50", padx=10, pady=10)
        button_frame.pack(padx=20, pady=20)

        # Button styling dictionary
        style = {
            'font': ('Helvetica', 14, 'bold'),
            'fg': 'white',
            'width': 15,
            'height': 3,
            'relief': 'raised',
            'bd': 4
        }
        
        # Define button colors for visual appeal
        colors = ["#e74c3c", "#3498db", "#2ecc71"] # Red, Blue, Green
        
        for i, (button_label, file_name) in enumerate(SOUND_FILES.items()):
            # Get the full path to the sound file
            file_path = os.path.join(self.script_dir, file_name)
            
            # Create the button
            button = tk.Button(
                button_frame, 
                text=button_label, 
                bg=colors[i % len(colors)], # Cycle through colors
                command=lambda path=file_path: play_sound(path),
                **style
            )
            
            # Place the button in the grid
            # Configure padding for better spacing
            row = i // 2 
            col = i % 2 
            button.grid(row=row, column=col, padx=10, pady=10)


# --- Main Execution ---

if __name__ == "__main__":
    root = tk.Tk()
    app = SoundboardApp(root)
    root.mainloop()

