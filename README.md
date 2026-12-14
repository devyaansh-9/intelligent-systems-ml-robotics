# Intelligent Systems: NLP, Deep Learning & ROS 2 Robotics

A three-part Intelligent Systems collection spanning **Natural Language Processing**, **PyTorch Computer Vision**, and **ROS 2 Autonomous Robotics Control**.

## Modules

### 1. Hate Speech Classification (`nlp-hate-speech-classification/`)
- **Notebook:** [`hate_speech_nlp.ipynb`](nlp-hate-speech-classification/hate_speech_nlp.ipynb)
- **Pipeline:** Exploratory class distribution analysis, NLTK tokenization, English stopword filtering, Porter stemming, Bag-of-Words (`CountVectorizer`) & TF-IDF (unigram/bigram) vectorization, and Multinomial Naive Bayes classification.
- **Output:** Test-set predictions saved in [`solution.csv`](nlp-hate-speech-classification/solution.csv).

### 2. MNIST Handwritten Digit Classifier (`cv-mnist-pytorch/`)
- **Notebook:** [`mnist_pytorch_classifier.ipynb`](cv-mnist-pytorch/mnist_pytorch_classifier.ipynb)
- **Pipeline:** PyTorch neural network trained on `torchvision.datasets.MNIST` with `DataLoader` batching, training/validation loops, and evaluation via accuracy, precision, recall, F1-score, and confusion matrix visualization.

### 3. ROS 2 Turtlesim Navigation & Odometry (`ros2-turtle-controller/`)
- **Package:** `turtle_controller` (`ament_python` ROS 2 package)
- **`turtle_navigator.py`:** Closed-loop proportional controller subscribing to `/turtle1/pose` and publishing velocity commands to `/turtle1/cmd_vel` to drive the turtle to arbitrary `(x, y)` coordinates within Turtlesim bounds (`[0, 11]`).
- **`turtle_odometer.py`:** Real-time odometry node tracking cumulative Euclidean distance traveled and 1-second interval displacement.

## Quick Start

### Notebooks (NLP & PyTorch)
```bash
pip install pandas numpy matplotlib seaborn nltk scikit-learn torch torchvision jupyter
jupyter notebook
```

### ROS 2 Package (`turtle_controller`)
```bash
# Inside a ROS 2 workspace (src/turtle_controller)
colcon build --packages-select turtle_controller
source install/setup.bash

# Run in separate terminals alongside turtlesim_node
ros2 run turtlesim turtlesim_node
ros2 run turtle_controller turtle_odometer
ros2 run turtle_controller turtle_navigator
```
