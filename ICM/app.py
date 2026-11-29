from flask import Flask, Response, render_template, request, jsonify, redirect, url_for
from werkzeug.utils import secure_filename
import mysql.connector
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np
import os
import math

app = Flask(__name__)

def get_db_connection():
    # Replace these connection parameters with your MySQL setup
    db_params = {
        "host": "Aathisivaganesh.mysql.pythonanywhere-services.com",
        "user": "Aathisivaganesh",
        "password": "Aathi@2003",
        "database": "Aathisivaganesh$file"  # Modify this to your database name
    }
    return mysql.connector.connect(**db_params)

UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png'}

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Define paths to your trained models
model_paths = {
    'model1': 'path_to_model1.h5',
    'model2': 'path_to_model2.h5',
    # Add more model paths as needed
}

# Load all the trained models
models = {}
for name, path in model_paths.items():
    models[name] = load_model(path)

# Preprocess image function
def preprocess_image(image_path, target_size=(150, 150)):
    img = image.load_img(image_path, target_size=target_size)
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    return img_array

# Dictionary to map model names to class names
class_names = {
    'model1': ['Bacterial_spot', 'Early_blight', 'Late_blight', 'Leaf_Mold', 'Mosaic_virus', 'Septoria_leaf_spot', 'Spider_mites Two-spotted_spider_mite', 'Target_Spot', 'Tomato_healthy', 'Yellow_Leaf_Curl_Virus'],
    'model2': ['Bacterial_spot', 'Early_blight', 'Late_blight', 'Leaf_Mold', 'Mosaic_virus', 'Septoria_leaf_spot', 'Spider_mites Two-spotted_spider_mite', 'Target_Spot', 'Tomato_healthy', 'Yellow_Leaf_Curl_Virus']
    # Add more model names and class names as needed
}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Define the number of images per page
images_per_page = 20  # Adjust as needed

@app.route('/')
def index():
    return render_template('home.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'files' not in request.files:
        return jsonify({'error': 'No files part'})

    files = request.files.getlist('files')

    if len(files) == 0:
        return jsonify({'error': 'No files selected'})

    predictions = {}
    for file in files:
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(file_path)
            for name, model in models.items():
                img = preprocess_image(file_path)
                prediction = model.predict(img)
                if name in class_names:
                    class_name = class_names[name]
                    predicted_class_index = np.argmax(prediction)
                    predicted_class_name = class_name[predicted_class_index]
                    if filename not in predictions:
                        predictions[filename] = {}
                    predictions[filename][name] = predicted_class_name
                else:
                    if filename not in predictions:
                        predictions[filename] = {}
                    predictions[filename][name] = prediction.tolist()

    return jsonify(predictions)

# Define the number of images per page
images_per_page = 20  # Adjust as needed

@app.route('/image/<int:image_id>')
def get_image(image_id):
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT image, name, des FROM Place WHERE id = %s", (image_id,))
    image_data, name, description = cursor.fetchone()

    cursor.close()
    connection.close()

    response = Response(image_data, content_type='image/jpeg')
    return response

@app.route("/")
def work():
    page = int(request.args.get('page', 1))

    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM Place")
    total_images = cursor.fetchone()[0]

    total_pages = math.ceil(total_images / images_per_page)

    start_index = (page - 1) * images_per_page
    end_index = start_index + images_per_page
    cursor.execute("SELECT id FROM Place LIMIT %s OFFSET %s", (images_per_page, start_index))
    image_ids = [row[0] for row in cursor.fetchall()]

    places = []
    for image_id in image_ids:
        cursor.execute("SELECT name, des FROM Place WHERE id = %s", (image_id,))
        name, description = cursor.fetchone()
        places.append({'id': image_id, 'name': name, 'des': description})

    cursor.close()
    connection.close()

    prev_page = page - 1 if page > 1 else None
    next_page = page + 1 if page < total_pages else None

    page_nums = range(1, total_pages + 1)

    return render_template("home.html", places=places, prev_page=prev_page, next_page=next_page, page_nums=page_nums)

@app.route('/submit_message', methods=['POST'])
def submit_message():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']

        if name and email and message:
            connection = get_db_connection()
            cursor = connection.cursor()

            cursor.execute("INSERT INTO messages (name, email, message) VALUES (%s, %s, %s)", (name, email, message))

            connection.commit()
            cursor.close()
            connection.close()

        return redirect(url_for('work'))
    return render_template('home.html')

@app.route("/show_place/<int:place_id>", methods=['GET', 'POST'])
def show_place(place_id):
    if request.method == 'POST':
        comment_text = request.form.get('comment_text')
        if comment_text:
            connection = get_db_connection()
            cursor = connection.cursor()
            cursor.execute("INSERT INTO Comment (text, place_id) VALUES (%s, %s)", (comment_text, place_id))
            connection.commit()
            cursor.close()
            connection.close()

    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT name, des FROM Place WHERE id = %s", (place_id,))
    name, description = cursor.fetchone()

    cursor.execute("SELECT text FROM Comment WHERE place_id = %s", (place_id,))
    comments = [row[0] for row in cursor.fetchall()]

    cursor.close()
    connection.close()

    place = {'id': place_id, 'name': name, 'des': description}

    return render_template("show_place.html", place=place, comments=comments)

if __name__ == '__main__':
    app.run(debug=True)
