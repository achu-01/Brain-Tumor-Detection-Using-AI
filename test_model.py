import tensorflow as tf
from tensorflow.keras.preprocessing import image
import numpy as np

# Load trained model
model = tf.keras.models.load_model("model/brain_tumor_model.keras")

# Class names (same order as training)
class_names = [
    "glioma",
    "meningioma",
    "notumor",
    "pituitary"
]

# Test image path
img_path = "dataset/Testing/glioma/Te-gl_0010.jpg"

# Load and resize image
img = image.load_img(img_path, target_size=(224,224))

# Convert image to array
img_array = image.img_to_array(img)

# Add batch dimension
img_array = np.expand_dims(img_array, axis=0)

# Normalize
img_array = img_array / 255.0

# Prediction
prediction = model.predict(img_array)

# Get class index
index = np.argmax(prediction)

print("Prediction:", class_names[index])
print("Confidence:", np.max(prediction)*100)