# chart.py
# Email: 24f2007860@ds.study.iitm.ac.in

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

np.random.seed(42)

channels = ["Email", "Chat", "Phone", "Social Media"]

data = {
    "Channel": np.repeat(channels, 200),
    "Response_Time": np.concatenate([
        np.random.normal(loc=30, scale=12, size=200),
        np.random.normal(loc=8, scale=5, size=200),
        np.random.normal(loc=15, scale=7, size=200),
        np.random.normal(loc=45, scale=20, size=200),
    ])
}

df = pd.DataFrame(data)
df["Response_Time"] = df["Response_Time"].clip(lower=1)

sns.set_style("whitegrid")
sns.set_context("talk")

plt.figure(figsize=(8, 8))
sns.violinplot(data=df, x="Channel", y="Response_Time", palette="viridis", cut=0, inner="box")

plt.title("Distribution of Customer Support Response Times by Channel", fontsize=16)
plt.xlabel("Support Channel")
plt.ylabel("Response Time (minutes)")
plt.xticks(rotation=20)

plt.savefig("chart.png", dpi=64, bbox_inches="tight")
plt.close()
