import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("MT25035_Part_C_results.csv")

SYSTEM_INFO = "System: Linux | CPU: x86_64 | Compiler: gcc"

# Throughput vs Message Size
plt.figure()
for v in df["Version"].unique():
    avg = df[df["Version"] == v].groupby("MsgSize")["Throughput_Gbps"].mean()
    plt.plot(avg.index, avg.values, label=v)

plt.xlabel("Message Size (bytes)")
plt.ylabel("Throughput (Gbps)")
plt.title("Throughput vs Message Size")
plt.legend()
plt.suptitle(SYSTEM_INFO, fontsize=8)
plt.tight_layout()
plt.savefig("MT25035_Part_D_Throughput_vs_Message_Size.png")
plt.close()

# Latency vs Thread Count
plt.figure()
for v in df["Version"].unique():
    avg = df[df["Version"] == v].groupby("Threads")["Latency_us"].mean()
    plt.plot(avg.index, avg.values, label=v)

plt.xlabel("Thread Count")
plt.ylabel("Latency (microseconds)")
plt.title("Latency vs Thread Count")
plt.legend()
plt.suptitle(SYSTEM_INFO, fontsize=8)
plt.tight_layout()
plt.savefig("MT25035_Part_D_Latency_vs_Thread_Count.png")
plt.close()

# Cache Misses vs Message Size
plt.figure()
for v in df["Version"].unique():
    avg = df[df["Version"] == v].groupby("MsgSize")["L1_Misses"].mean()
    plt.plot(avg.index, avg.values, label=v)

plt.xlabel("Message Size (bytes)")
plt.ylabel("L1 Cache Misses")
plt.title("Cache Misses vs Message Size")
plt.legend()
plt.suptitle(SYSTEM_INFO, fontsize=8)
plt.tight_layout()
plt.savefig("MT25035_Part_D_Cache_Misses_vs_Message_Size.png")
plt.close()

# CPU Cycles per Byte
df["Cycles_per_Byte"] = df["Cycles"] / df["MsgSize"]

plt.figure()
for v in df["Version"].unique():
    avg = df[df["Version"] == v].groupby("MsgSize")["Cycles_per_Byte"].mean()
    plt.plot(avg.index, avg.values, label=v)

plt.xlabel("Message Size (bytes)")
plt.ylabel("CPU Cycles per Byte")
plt.title("CPU Cycles per Byte Transferred")
plt.legend()
plt.suptitle(SYSTEM_INFO, fontsize=8)
plt.tight_layout()
plt.savefig("MT25035_Part_D_CPU_Cycles_per_Byte.png")
plt.close()