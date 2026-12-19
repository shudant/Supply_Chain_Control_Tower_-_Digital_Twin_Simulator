# Supply Chain Control Tower & Digital Twin Simulator

Flask application for the Kaggle **DataCo Smart Supply Chain for Big Data Analysis** dataset. This build is intentionally **CSV-only**: it does not require SQLite, SQL Server, PostgreSQL, or any database server.

## Main features
- Upload and ETL the original Kaggle DataCo CSV.
- Cleaned data stored at `data/processed/supply_chain_clean.csv`.
- EDA: distributions, descriptive statistics, missing values, duplicates, correlation matrix.
- PCA: unsupervised dimensionality reduction and projection.
- LDA: supervised class-separation analysis using `late_delivery_risk` (requires at least two classes with sufficient rows).
- Model comparison: Logistic Regression, Random Forest, Extra Trees, Gradient Boosting, Hist Gradient Boosting.
- Automatic best-model selection: highest validation F1, tie-break by recall, then ROC-AUC.
- Leakage-aware training: actual delivery duration, delivery status, and post-delivery fields are excluded from predictors.
- OOP-based inventory simulation and disruption scenarios.
- Rotating logs, custom exceptions, and defensive error handling.

## 1. Download the dataset
Download and extract the dataset from:
https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis

Upload the original DataCo CSV (commonly named `DataCoSupplyChainDataset.csv`) through the application's **Upload CSV / ETL** page. The Kaggle download itself may require signing in to Kaggle; do not commit the source dataset to a public Git repository unless its license permits it.

## 2. Run locally (Windows PowerShell)
```powershell
cd Supply_Chain_Control_Tower
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000.

## 3. Application workflow
1. Upload the Kaggle CSV at `/upload`.
2. ETL creates `data/processed/supply_chain_clean.csv`.
3. Open `/analytics` to generate EDA, PCA and LDA reports in `reports/`.
4. Open `/train` and click **Train & compare models**. Metrics are saved to `reports/model_comparison.csv` and JSON; selected model is saved to `models/best_delay_model.joblib`.
5. Use `/simulation` to run baseline, demand surge, port delay, or supplier shutdown scenarios.

## 4. OOP design used
- **Encapsulation:** `KPIEngine`, `Inventory`, `DelayPredictor`, `ModelTrainer` keep data and behavior together.
- **Abstraction:** abstract `Scenario` class defines the `parameters()` contract.
- **Inheritance:** `BaselineScenario`, `DemandSurge`, `PortDelay`, `SupplierShutdown` inherit from `Scenario`.
- **Polymorphism:** the simulation route calls `parameters()` on any scenario object without needing to know its concrete class.
- **Composition:** `ETLPipeline` composes `DataIngestion` and `DataTransformer`.

## 5. Deployment (Render)
1. Push this folder to a GitHub repository (exclude the dataset and generated artifacts using `.gitignore`).
2. Create a new **Web Service** in Render and connect the repository.
3. Build command: `pip install -r requirements.txt`
4. Start command: `gunicorn app:app --workers 2 --timeout 120`
5. Add environment variable `SECRET_KEY` with a long random value.
6. Deploy. Open the deployed URL and upload the dataset.

`render.yaml` and `Procfile` are included. **Important:** free/ephemeral hosting filesystems can reset on redeploy or instance restart. For a persistent CSV-only deployment, attach a persistent disk and set the upload/processed/report/model/log folders to that disk, or re-upload/retrain after a restart. The app does not silently switch to a database.

## 6. Data and model notes
- DataCo's `Late_delivery_risk` field is treated as the supervised target when present. If absent, the ETL derives a late flag from actual vs scheduled shipping days.
- This is a historical classification exercise, not a guarantee of future shipment risk. Validate the dataset's target definition and class balance before operational use.
- Random train/test splitting is used for the initial benchmark. For a production forecasting claim, use a chronological split based on a reliable order timestamp and validate across time periods.
- OTIF in this dataset is a proxy: complete quantity is not independently verified from a planned-vs-delivered quantity pair in every extract. Confirm business definitions before presenting it as audited OTIF.
- Inventory values in the digital twin are scenario inputs, not historical inventory snapshots from DataCo.
- LDA may be skipped when the target has fewer than two sufficiently represented classes.

## 7. Logs and exception handling
- Log file: `logs/application.log` (rotating file handler).
- Custom exceptions: `DatasetError`, `DataQualityError`, `ModelTrainingError`.
- Upload, ETL, EDA, model training, prediction, and simulation paths log failures with stack traces.

## 8. Project structure
```text
Supply_Chain_Control_Tower/
├── app.py
├── config.py
├── requirements.txt
├── Procfile
├── render.yaml
├── data/{raw,processed}/
├── logs/
├── models/
├── reports/
├── src/
│   ├── core/{exceptions.py,logging_config.py}
│   ├── data_engineering/etl.py
│   ├── analytics/{kpis.py,eda.py}
│   ├── ml/model_selection.py
│   ├── simulation/inventory.py
│   └── scenarios/scenarios.py
├── templates/
└── static/{css,js}/
```
