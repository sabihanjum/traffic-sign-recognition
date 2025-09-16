# Traffic Sign Recognition

## Overview 
This project implements a Traffic Sign Recognition system using Convolutional Neural Networks (CNN) to classify images of traffic signs. The aim is to build an automated system that accurately recognizes and classifies various traffic signs from images, contributing to the development of advanced driver-assistance systems (ADAS) and autonomous vehicles.

### Problem Statement
Traffic signs are critical for ensuring road safety as they convey essential information to drivers. An automated recognition system can help improve safety and efficiency on the roads. For example, a system should recognize a "Stop" sign and alert the driver to stop the vehicle, thereby preventing accidents.

### Example Images
- **Stop Sign**:  
  ![Stop Sign](data/Test/00111.png)

- **Yield Sign**:  
  ![Yield Sign](data/Test/00120.png)

- **Speed Limit Sign**:  
  ![Speed Limit Sign](data/Test/00122.png)

## Dataset
The model was trained on the **German Traffic Sign Recognition Benchmark (GTSRB)** dataset from Kaggle:  
[https://www.kaggle.com/datasets/meowmeowmeowmeowmeow/gtsrb-german-traffic-sign](https://www.kaggle.com/datasets/meowmeowmeowmeowmeow/gtsrb-german-traffic-sign)

### Dataset Structure
```
    ├── Train/ # Contains train images organized by class
    ├── Test/ # Contains test images organized by class
    
```
### CSV Files
- **`Train.csv`**: Contains paths and labels for the training set.
- **`Test.csv`**: Contains paths and labels for the test set.


## Setup and Installation
1. **Clone the Repository**:
   ```bash
       git clone <repository-url>
       cd traffic-sign-recognition
        python3 -m venv env
        source env/bin/activate  # On Windows use `env\Scripts\activate`
        pip install -r requirements.txt


This `README.md` provides a comprehensive overview of your project, making it easy for users to understand its purpose and how to use it effectively. Let me know if you need further adjustments or additions!

