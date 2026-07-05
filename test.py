import tensorflow as tf
import numpy as np
import pandas as pd
import gymnasium as gym

print("TensorFlow:", tf.__version__)
print("NumPy:", np.__version__)
print("Pandas:", pd.__version__)

env = gym.make("CartPole-v1")
print("Gymnasium is working!")

env.close()