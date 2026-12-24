import numpy as np
import pandas as pd
from statsmodels.tsa.holtwinters import ExponentialSmoothing
from sklearn.metrics import mean_absolute_error, root_mean_squared_error
np.random.seed(42)
hours = np.arange(72)
carbon_intensity = (
    350
    - 120 * np.sin(2 * np.pi * (hours - 6) / 24)
    + 40 * np.cos(4 * np.pi * hours / 24)
    + np.random.normal(0, 15, size=72)
)
carbon_intensity = np.clip(carbon_intensity, 100, 600)
train_data = carbon_intensity[:48]
actual_24h = carbon_intensity[48:]
model = ExponentialSmoothing(
    train_data, seasonal="add", seasonal_periods=24
).fit()
forecast_24h = model.forecast(24)
mae = mean_absolute_error(actual_24h, forecast_24h)
rmse = root_mean_squared_error(actual_24h, forecast_24h)
pd.DataFrame({
    "hour": np.arange(24),
    "actual_gco2_kwh": np.round(actual_24h, 2),
    "forecast_gco2_kwh": np.round(forecast_24h, 2),
}).to_csv("forecast_24h.csv", index=False)
jobs = []
for job_id in range(1, 16):
    arrival = np.random.randint(0, 18)         
    sla_slack = np.random.randint(3, 7)        
    deadline = min(23, arrival + sla_slack)
    energy_kwh = round(np.random.uniform(2.0, 8.0), 2)
    fifo_hour = arrival
    fifo_co2 = energy_kwh * actual_24h[fifo_hour]
    window_preds = forecast_24h[arrival : deadline + 1]
    arbiter_hour = arrival + int(np.argmin(window_preds))
    arbiter_co2 = energy_kwh * actual_24h[arbiter_hour]
    sla_met = arbiter_hour <= deadline
    jobs.append({
        "job_id": f"JOB-{job_id:02d}",
        "arrival_hour": arrival,
        "deadline_hour": deadline,
        "energy_kwh": energy_kwh,
        "fifo_hour": fifo_hour,
        "arbiter_hour": arbiter_hour,
        "fifo_co2_g": round(fifo_co2, 2),
        "arbiter_co2_g": round(arbiter_co2, 2),
        "co2_saved_g": round(fifo_co2 - arbiter_co2, 2),
        "sla_met": sla_met,
    })

results_df = pd.DataFrame(jobs)
results_df.to_csv("simulation_results.csv", index=False)
total_fifo = results_df["fifo_co2_g"].sum()
total_arbiter = results_df["arbiter_co2_g"].sum()
savings_pct = ((total_fifo - total_arbiter) / total_fifo) * 100
sla_rate = results_df["sla_met"].mean() * 100
print("=== Forecast Accuracy (24h Ahead) ===")
print(f"MAE:  {mae:.2f} gCO2eq/kWh")
print(f"RMSE: {rmse:.2f} gCO2eq/kWh\n")
print("=== Scheduling Simulation Results ===")
print(f"Total Baseline (FIFO) Emissions: {total_fifo:.2f} gCO2eq")
print(f"Total Eco-Arbiter Emissions:     {total_arbiter:.2f} gCO2eq")
print(f"Carbon Savings:                  {savings_pct:.2f}%")
print(f"SLA Compliance Rate:             {sla_rate:.1f}%")
print("\nSaved: forecast_24h.csv and simulation_results.csv")