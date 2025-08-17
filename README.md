End-to-End Self-Driving Car Model 🚗

This project implements an end-to-end deep learning model that predicts steering commands using computer vision from multiple camera feeds (front, left, right). Inspired by NVIDIA's paper: “End to End Learning for Self-Driving Cars”.

📌 Features

- Multi-camera Input: Front, left, and right cameras for a wider perspective.  
- Computer Vision Processing: Preprocess images (cropping, resizing, normalization).  
- End-to-End CNN: Maps images directly to steering commands.  
- Data Augmentation: Flips, rotations, brightness changes for robustness.  
- Real-Time Control:Predicts steering angles in real-time for smooth driving.  

 🛠 Workflow

1. Data Collection: Capture synchronized images from all three cameras.  
2. Preprocessing: Apply CV techniques for clarity and normalization.  
3. Augmentation: Expand dataset with flips, rotations, and brightness adjustments.  
4. Training: Train a Convolutional Neural Network on manually labeled data (supervised learning).  
5. Deployment: Run the model in simulation or on hardware to control steering in real-time.  

 📁 Project Structure

self-driving-car/
│
├── model/
│ └── NeuroCar.h5 -Trained model file
├── data -  Folder for collected images
├── driving.py  Main script to run the car model
├── utils.py - Helper functions for preprocessing & augmentation
├── requirements.txt -Python dependencies
└── README.md


📚 References
Bojarski, M. et al. End to End Learning for Self-Driving Cars, NVIDIA, 2016.

🚀 Future Work
Integrate reinforcement learning for adaptive driving.

Implement sensor fusion (camera + lidar/radar).

Expand dataset for complex road scenarios.
