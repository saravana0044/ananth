'''
import os
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from sklearn.metrics import classification_report, confusion_matrix

# 1. DATASET PATH

DATASET_PATH = r"D:\ANANTH\frames"   

TRAIN_DIR = os.path.join(DATASET_PATH, "train")
TEST_DIR = os.path.join(DATASET_PATH, "test")

# 2. PARAMETERS

IMG_SIZE = 224
BATCH_SIZE = 32
EPOCHS = 5

# 3. DATA AUGMENTATION + TRAIN/VALIDATION SPLIT

train_datagen = ImageDataGenerator(
    rescale=1.0 / 255,
    validation_split=0.2,
    rotation_range=20,
    width_shift_range=0.2,
    height_shift_range=0.2,
    shear_range=0.2,
    zoom_range=0.2,
    horizontal_flip=True,
    fill_mode="nearest"
)

train_generator = train_datagen.flow_from_directory(
    TRAIN_DIR,
    target_size=(IMG_SIZE, IMG_SIZE),
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    subset="training",
    shuffle=True
)

validation_generator = train_datagen.flow_from_directory(
    TRAIN_DIR,
    target_size=(IMG_SIZE, IMG_SIZE),
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    subset="validation",
    shuffle=False
)

# 4. TEST DATA

test_datagen = ImageDataGenerator(
    rescale=1.0 / 255
)

test_generator = test_datagen.flow_from_directory(
    TEST_DIR,
    target_size=(IMG_SIZE, IMG_SIZE),
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    shuffle=False
)

# 5. CHECK CLASSES

class_names = list(train_generator.class_indices.keys())

print("Classes:")
for i, name in enumerate(class_names):
    print(i, ":", name)

NUM_CLASSES = len(class_names)

print("\nNumber of classes:", NUM_CLASSES)
print("Training images:", train_generator.samples)
print("Validation images:", validation_generator.samples)
print("Test images:", test_generator.samples)

# ============================================================
# 6. BUILD CNN MODEL
# ============================================================

model = models.Sequential([

    # Input
    layers.Input(shape=(IMG_SIZE, IMG_SIZE, 3)),

    # CNN Block 1
    layers.Conv2D(32, (3, 3), activation="relu"),
    layers.MaxPooling2D((2, 2)),

    # CNN Block 2
    layers.Conv2D(64, (3, 3), activation="relu"),
    layers.MaxPooling2D((2, 2)),

    # CNN Block 3
    layers.Conv2D(128, (3, 3), activation="relu"),
    layers.MaxPooling2D((2, 2)),

    # CNN Block 4
    layers.Conv2D(256, (3, 3), activation="relu"),
    layers.MaxPooling2D((2, 2)),

    # Regularization
    layers.Dropout(0.5),

    # Flatten
    layers.Flatten(),

    # Fully Connected Layer
    layers.Dense(256, activation="relu"),
    layers.Dropout(0.5),

    # Output
    layers.Dense(NUM_CLASSES, activation="softmax")
])

# 7. MODEL SUMMARY

model.summary()

# 8. COMPILE MODEL

model.compile(
    optimizer=tf.keras.optimizers.Adam(learning_rate=0.0001),
    loss="categorical_crossentropy",
    metrics=["accuracy"]
)

# 9. CALLBACKS

callbacks = [

    tf.keras.callbacks.EarlyStopping(
        monitor="val_loss",
        patience=7,
        restore_best_weights=True
    ),

    tf.keras.callbacks.ReduceLROnPlateau(
        monitor="val_loss",
        factor=0.5,
        patience=3,
        min_lr=1e-7
    ),

    tf.keras.callbacks.ModelCheckpoint(
        "best_car_cnn.keras",
        monitor="val_accuracy",
        save_best_only=True
    )
]

# 10. TRAIN CNN

history = model.fit(
    train_generator,
    validation_data=validation_generator,
    epochs=EPOCHS,
    callbacks=callbacks
)

# 11. TEST ACCURACY

test_loss, test_accuracy = model.evaluate(test_generator)

print("\nTest Loss:", test_loss)
print("Test Accuracy:", test_accuracy)

# 12. TRAINING / VALIDATION ACCURACY GRAPH

plt.figure(figsize=(10, 5))

plt.plot(
    history.history["accuracy"],
    label="Training Accuracy"
)

plt.plot(
    history.history["val_accuracy"],
    label="Validation Accuracy"
)

plt.title("CNN Training and Validation Accuracy")
plt.xlabel("Epoch")
plt.ylabel("Accuracy")
plt.legend()
plt.grid()

plt.show()

# 13. TRAINING / VALIDATION LOSS GRAPH

plt.figure(figsize=(10, 5))

plt.plot(
    history.history["loss"],
    label="Training Loss"
)

plt.plot(
    history.history["val_loss"],
    label="Validation Loss"
)

plt.title("CNN Training and Validation Loss")
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.legend()
plt.grid()

plt.show()

# 14. PREDICTIONS

test_generator.reset()

predictions = model.predict(test_generator) 

predicted_classes = np.argmax(
    predictions,
    axis=1
)

true_classes = test_generator.classes

# 15. CLASSIFICATION REPORT

print("\nClassification Report:\n")

print(
    classification_report(
        true_classes,
        predicted_classes,
        target_names=class_names
    )
)

# 16. CONFUSION MATRIX

cm = confusion_matrix(
    true_classes,
    predicted_classes
)

plt.figure(figsize=(10, 8))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    xticklabels=class_names,
    yticklabels=class_names
     
)

plt.title("CNN Confusion Matrix")
plt.xlabel("Predicted Class")
plt.ylabel("True Class")

plt.show()

# 17. SAVE FINAL MODEL

model.save("car_classification_cnn.keras")

print("\nModel saved as car_classification_cnn.keras")
'''


import os
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import tensorflow as tf

from tensorflow.keras import layers, models
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from sklearn.metrics import classification_report, confusion_matrix

# ============================================================
# 1. DATASET PATH
# ============================================================

DATASET_PATH = r"D:\ANANTH\frames"

TRAIN_DIR = os.path.join(DATASET_PATH, "train")
TEST_DIR = os.path.join(DATASET_PATH, "test")

# ============================================================
# 2. PARAMETERS
# ============================================================

IMG_SIZE = 224
BATCH_SIZE = 32
EPOCHS = 30
SEED = 42

# ============================================================
# 3. CHECK DATASET PATHS
# ============================================================

if not os.path.isdir(TRAIN_DIR):
    raise FileNotFoundError(
        f"Training folder not found: {TRAIN_DIR}"
    )

if not os.path.isdir(TEST_DIR):
    raise FileNotFoundError(
        f"Test folder not found: {TEST_DIR}"
    )

print("Training folder:", TRAIN_DIR)
print("Test folder:", TEST_DIR)

# ============================================================
# 4. DATA AUGMENTATION
# ============================================================

# Augmentation only for training data
train_datagen = ImageDataGenerator(
    rescale=1.0 / 255,
    validation_split=0.2,
    rotation_range=20,
    width_shift_range=0.2,
    height_shift_range=0.2,
    shear_range=0.2,
    zoom_range=0.2,
    horizontal_flip=True,
    fill_mode="nearest"
)

# Validation data: rescaling only
validation_datagen = ImageDataGenerator(
    rescale=1.0 / 255,
    validation_split=0.2
)

# ============================================================
# 5. LOAD TRAINING DATA
# ============================================================

train_generator = train_datagen.flow_from_directory(
    TRAIN_DIR,
    target_size=(IMG_SIZE, IMG_SIZE),
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    subset="training",
    shuffle=True,
    seed=SEED
)

# ============================================================
# 6. LOAD VALIDATION DATA
# ============================================================

validation_generator = validation_datagen.flow_from_directory(
    TRAIN_DIR,
    target_size=(IMG_SIZE, IMG_SIZE),
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    subset="validation",
    shuffle=False,
    seed=SEED
)

# ============================================================
# 7. CHECK NUMBER OF CLASSES
# ============================================================

class_names = list(train_generator.class_indices.keys())
NUM_CLASSES = len(class_names)

print("\nClass mapping:", train_generator.class_indices)
print("Classes:", class_names)
print("Number of classes:", NUM_CLASSES)
print("Training images:", train_generator.samples)
print("Validation images:", validation_generator.samples)

if NUM_CLASSES < 2:
    raise ValueError(
        f"Found only {NUM_CLASSES} class(es). "
        "Check TRAIN_DIR. It must contain at least "
        "two class subfolders with valid images."
    )

if train_generator.samples == 0:
    raise ValueError("No training images found.")

if validation_generator.samples == 0:
    raise ValueError(
        "No validation images found. "
        "Add more images to each class folder."
    )

# Verify that train and validation class mappings match
if train_generator.class_indices != validation_generator.class_indices:
    raise ValueError("Training and validation classes do not match.")

# ============================================================
# 8. LOAD TEST DATA
# ============================================================

test_datagen = ImageDataGenerator(
    rescale=1.0 / 255
)

# Use the exact class order from training
test_generator = test_datagen.flow_from_directory(
    TEST_DIR,
    target_size=(IMG_SIZE, IMG_SIZE),
    batch_size=BATCH_SIZE,
    classes=class_names,
    class_mode="categorical",
    shuffle=False
)

print("Test images:", test_generator.samples)
print("Test class mapping:", test_generator.class_indices)

if test_generator.samples == 0:
    raise ValueError("No test images found.")

if test_generator.class_indices != train_generator.class_indices:
    raise ValueError(
        "Test and training class mappings do not match."
    )

# ============================================================
# 9. BUILD CNN MODEL
# ============================================================

model = models.Sequential([
    layers.Input(shape=(IMG_SIZE, IMG_SIZE, 3)),

    # CNN Block 1
    layers.Conv2D(32, (3, 3), activation="relu"),
    layers.MaxPooling2D((2, 2)),

    # CNN Block 2
    layers.Conv2D(64, (3, 3), activation="relu"),
    layers.MaxPooling2D((2, 2)),

    # CNN Block 3
    layers.Conv2D(128, (3, 3), activation="relu"),
    layers.MaxPooling2D((2, 2)),

    # CNN Block 4
    layers.Conv2D(256, (3, 3), activation="relu"),
    layers.MaxPooling2D((2, 2)),

    # Regularization
    layers.Dropout(0.5),

    # Flatten
    layers.Flatten(),

    # Fully connected layers
    layers.Dense(256, activation="relu"),
    layers.Dropout(0.5),

    # Output layer
    layers.Dense(NUM_CLASSES, activation="softmax")
])

# ============================================================
# 10. MODEL SUMMARY
# ============================================================

model.summary()

# ============================================================
# 11. COMPILE MODEL
# ============================================================

model.compile(
    optimizer=tf.keras.optimizers.Adam(
        learning_rate=0.0001
    ),
    loss="categorical_crossentropy",
    metrics=["accuracy"]
)

# ============================================================
# 12. CALLBACKS
# ============================================================

callbacks = [
    tf.keras.callbacks.EarlyStopping(
        monitor="val_loss",
        patience=3,
        restore_best_weights=True
    ),

    tf.keras.callbacks.ReduceLROnPlateau(
        monitor="val_loss",
        factor=0.5,
        patience=2,
        min_lr=1e-7
    ),

    tf.keras.callbacks.ModelCheckpoint(
        "best_car_cnn.keras",
        monitor="val_loss",
        save_best_only=True
    )
]

# ============================================================
# 13. TRAIN CNN
# ============================================================

history = model.fit(
    train_generator,
    validation_data=validation_generator,
    epochs=EPOCHS,
    callbacks=callbacks
)

# ============================================================
# 14. TEST MODEL
# ============================================================

test_loss, test_accuracy = model.evaluate(test_generator)

print("\nTest Loss:", test_loss)
print("Test Accuracy: {:.2f}%".format(test_accuracy * 100))

# ============================================================
# 15. TRAINING / VALIDATION ACCURACY GRAPH
# ============================================================

plt.figure(figsize=(10, 5))

plt.plot(
    history.history["accuracy"],
    label="Training Accuracy"
)

plt.plot(
    history.history["val_accuracy"],
    label="Validation Accuracy"
)

plt.title("CNN Training and Validation Accuracy")
plt.xlabel("Epoch")
plt.ylabel("Accuracy")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("accuracy_graph.png")
plt.show()

# ============================================================
# 16. TRAINING / VALIDATION LOSS GRAPH
# ============================================================

plt.figure(figsize=(10, 5))

plt.plot(
    history.history["loss"],
    label="Training Loss"
)

plt.plot(
    history.history["val_loss"],
    label="Validation Loss"
)

plt.title("CNN Training and Validation Loss")
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("loss_graph.png")
plt.show()

# ============================================================
# 17. PREDICTIONS
# ============================================================

test_generator.reset()

predictions = model.predict(test_generator)

predicted_classes = np.argmax(predictions, axis=1)
true_classes = test_generator.classes

# ============================================================
# 18. CLASSIFICATION REPORT
# ============================================================

class_indices = test_generator.class_indices

target_names = [
    name for name, index in sorted(
        class_indices.items(),
        key=lambda item: item[1]
    )
]

print("\nClassification Report:\n")

print(
    classification_report(
        true_classes,
        predicted_classes,
        labels=list(range(NUM_CLASSES)),
        target_names=target_names,
        zero_division=0
    )
)

# ============================================================
# 19. CONFUSION MATRIX
# ============================================================

cm = confusion_matrix(
    true_classes,
    predicted_classes,
    labels=list(range(NUM_CLASSES))
)

plt.figure(figsize=(10, 8))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=target_names,
    yticklabels=target_names
)

plt.title("CNN Confusion Matrix")
plt.xlabel("Predicted Class")
plt.ylabel("True Class")
plt.tight_layout()
plt.savefig("confusion_matrix.png")
plt.show()

# ============================================================
# 20. SAVE FINAL MODEL
# ============================================================

model.save("car_classification_cnn.keras")

print("\nModel saved as car_classification_cnn.keras")
print("Accuracy graph saved as accuracy_graph.png")
print("Loss graph saved as loss_graph.png")
print("Confusion matrix saved as confusion_matrix.png")
