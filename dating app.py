import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

df=pd.read_csv("C:/PYTHON/DATING APP.csv")
print(df)

plt.figure(figsize=(10,6))
plt.plot(df["GENDER"],df["MATCHES"],marker="o",color="yellow")
plt.title("MATCHES OF GENDER")
plt.xlabel("GENDER")
plt.ylabel("matches")
plt.grid(True)
plt.show()

plt.figure(figsize=(10,5))
plt.bar(df["MATCHES"],df["NAME"],color="hotpink")
plt.title("matches by name")
plt.xlabel("MATCHES")
plt.ylabel("NAME")
plt.grid(True)
plt.show()

