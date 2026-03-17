## 📊 Credit Card Strategic Modeling: Portfolio Management

As a Lead Data Scientist and Strategist, this project focuses on the entire lifecycle of a Credit Card product—from initial approval to limit management and risk monitoring.

### 1. The Strategy: Risk-Based Limit Allocation
Instead of a "one-size-fits-all" approach, the model segments customers into risk tiers. The goal is to maximize the **Risk-Adjusted Return on Capital (RAROC)**.
- **High-Tier (Low Risk):** Aggressive limit increases to capture "Share of Wallet."
- **Low-Tier (High Risk):** Conservative initial limits with strict "Early Warning" monitoring.

### 2. Vintage Analysis (Cohort Performance)
The core of our risk monitoring is the **Vintage Analysis**. By tracking cohorts based on their "Months on Book" (MOB), we can:
- Identify "Credit Hunger" early in the lifecycle.
- Detect changes in the macroeconomic environment that affect specific booking months.
- Calibrate the cut-off score in real-time if a specific "Safra" shows unexpected decay.

### 3. Key Performance Indicators (KPIs)
- **FPD (First Payment Default):** A critical indicator of fraud or severe credit miscalculation.
- **Roll Rates:** The probability of a customer moving from "30 Days Past Due" to "60 Days Past Due."
- **Expected Loss (EL):** Calculated as $EL = PD \times EAD \times LGD$.
- 
3. Professional Tip: Why use MOB?
In credit cards, a "Bad Rate" usually peaks between MOB 6 and MOB 12. If your model shows a high default rate at MOB 1, you likely have a Fraud problem. If it peaks at MOB 18, it’s likely a Credit/Life Event problem. Distinguishing this is what separates a developer from a leader.
