import os
import pandas as pd
import matplotlib.pyplot as plt
os.makedirs("plots", exist_ok=True)
forecast_df = pd.read_csv("forecast_24h.csv")
sim_df = pd.read_csv("simulation_results.csv")
plt.rcParams.update({"figure.dpi": 300, "font.size": 10})
plt.figure(figsize=(8, 4.5))
plt.plot(
    forecast_df["hour"],
    forecast_df["actual_gco2_kwh"],
    label="Actual Carbon Intensity",
    marker="o",
    linewidth=2,
    color="#1f77b4",
)
plt.plot(
    forecast_df["hour"],
    forecast_df["forecast_gco2_kwh"],
    label="Predicted (Holt-Winters)",
    linestyle="--",
    marker="x",
    linewidth=2,
    color="#ff7f0e",
)
plt.title("24-Hour Grid Carbon Intensity: Actual vs. Forecast")
plt.xlabel("Hour of Day")
plt.ylabel("Carbon Intensity (gCO2eq / kWh)")
plt.xticks(range(0, 24, 2))
plt.grid(True, linestyle=":", alpha=0.6)
plt.legend()
plt.tight_layout()
plt.savefig("plots/1_forecast_vs_actual.png")
plt.close()
plt.figure(figsize=(9, 5))
y_pos = range(len(sim_df))
for i, row in sim_df.iterrows():
    plt.plot(
        [row["fifo_hour"], row["arbiter_hour"]],
        [i, i],
        color="gray",
        linestyle="-",
        alpha=0.6,
        zorder=1,
    )

plt.scatter(
    sim_df["fifo_hour"],
    y_pos,
    color="#d62728",
    label="Baseline (FIFO Arrival)",
    s=60,
    zorder=2,
)
plt.scatter(
    sim_df["arbiter_hour"],
    y_pos,
    color="#2ca02c",
    label="Eco-Arbiter Scheduled",
    s=60,
    zorder=3,
)
plt.yticks(y_pos, sim_df["job_id"])
plt.xticks(range(0, 24, 2))
plt.title("Temporal Workload Shifting Within SLA Deadlines")
plt.xlabel("Execution Hour")
plt.ylabel("Batch Job ID")
plt.grid(True, axis="x", linestyle=":", alpha=0.6)
plt.legend()
plt.tight_layout()
plt.savefig("plots/2_workload_shifting.png")
plt.close()
total_fifo = sim_df["fifo_co2_g"].sum()
total_arbiter = sim_df["arbiter_co2_g"].sum()
savings_pct = ((total_fifo - total_arbiter) / total_fifo) * 100
plt.figure(figsize=(6, 4.5))
bars = plt.bar(
    ["Baseline (FIFO)", "Eco-Predictive Arbiter"],
    [total_fifo, total_arbiter],
    color=["#d62728", "#2ca02c"],
    width=0.5,
)

for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + (total_fifo * 0.02),
        f"{height:.1f} g",
        ha="center",
        fontweight="bold",
    )

plt.title(f"Total Carbon Emissions Comparison ({savings_pct:.1f}% Saved)")
plt.ylabel("Total Emissions (gCO2eq)")
plt.ylim(0, total_fifo * 1.18)
plt.grid(True, axis="y", linestyle=":", alpha=0.6)
plt.tight_layout()
plt.savefig("plots/3_emissions_comparison.png")
plt.close()

print("Successfully generated 3 charts in the 'plots/' folder.")