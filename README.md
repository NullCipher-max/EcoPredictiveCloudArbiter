# Eco-Predictive Cloud Arbiter
**Carbon-Aware Workload Orchestration for Delayable Batch Jobs**

Eco-Predictive Cloud Arbiter is a lightweight Python scheduling framework that reduces the carbon footprint of cloud batch workloads. Instead of executing delay-tolerant jobs immediately upon arrival (Carbon-Agnostic FIFO), it forecasts 24-hour grid carbon intensity ($\text{gCO}_2\text{eq/kWh}$) using Holt-Winters Exponential Smoothing and shifts job execution to the lowest-carbon window within each job's SLA deadline.

---

## Project Structure
```text
EcoPredictiveCloudArbiter/
├── arbiter_sim.py         
├── generate.py             
├── forecast_24h.csv        
├── simulation_results.csv  
├── plots/                  
│   ├── 1_forecast_vs_actual.png
│   ├── 2_workload_shifting.png
│   └── 3_emissions_comparison.png
├── requirements.txt        
└── LICENSE                 