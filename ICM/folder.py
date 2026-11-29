import os

# Directory to create
directory = 'uploads'

# Create the directory if it doesn't exist
if not os.path.exists(directory):
    os.makedirs(directory)
