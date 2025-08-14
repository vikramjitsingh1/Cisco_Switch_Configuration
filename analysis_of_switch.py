import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("switch_data.csv")
df["Timestamp"] = pd.to_datetime(df["Timestamp"])

# Uptime percentage
status_counts = df.groupby(["Port", "Status"]).size().unstack(fill_value=0)
uptime_percentage = (status_counts["UP"] / (status_counts["UP"] + status_counts["DOWN"])) * 100
print("\n--- Uptime % per Port ---")
print(uptime_percentage)

# Total bandwidth
total_bandwidth = df.groupby("Port")["Bandwidth_Usage_MB"].sum()
print("\n--- Total Bandwidth (MB) per Port ---")
print(total_bandwidth)

# Error count
error_counts = df.groupby("Port")["Errors"].sum()
print("\n--- Total Errors per Port ---")
print(error_counts)

# Line Plot: Bandwidth Over Time
plt.figure(figsize=(10,6))
sns.lineplot(data=df[df["Status"]=="UP"], x="Timestamp", y="Bandwidth_Usage_MB", hue="Port")
plt.title("Bandwidth Usage Over Time")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Bar Plot: Port Status
plt.figure(figsize=(6,4))
sns.countplot(data=df, x="Port", hue="Status")
plt.title("Port Status Counts")
plt.tight_layout()
plt.show()

# Bar Chart: Error Count
plt.figure(figsize=(6,4))
error_counts.plot(kind="bar", color="red")
plt.title("Error Count per Port")
plt.ylabel("Errors")
plt.tight_layout()
plt.show()
