from utils import db_connect
engine = db_connect()​

# your code here
import pandas as pd

import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r"data/raw/AB_NYC_2019.csv")