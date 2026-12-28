EMERGENCY DEPARTMENT OPERATIONS ANALYTICS
Patient-Flow Clustering and Predictive Modeling

PURPOSE
Analyze 10,000 synthetic ED encounters from January–March 2026.
All records are simulated; no real patient data are used. Results are
for educational purposes and are not clinically validated.

PROJECT STRUCTURE
01_Data: ed_encounters.csv (synthetic encounter dataset)
02_Python: generate_data.py, analysis.py, requirements.txt
03_SQL: analysis.sql (four SQLite summary queries)
04_Dashboard: Power BI PBIX report and PDF export
05_Results: SQL summaries, cluster summaries and assignments,
  silhouette scores, model metrics, test predictions, and PNG plots
06_Documentation: this README

REPRODUCE THE ANALYSIS
Install Python 3 and open a terminal in the ED_Final_Project folder.
On macOS or Linux, run:
  python3 -m venv .venv
  source .venv/bin/activate
  python -m pip install -r 02_Python/requirements.txt
  python 02_Python/generate_data.py
  python 02_Python/analysis.py
On Windows PowerShell, use py -3 -m venv .venv and
.\.venv\Scripts\Activate.ps1 instead of the first two commands.
The generation step is optional if the supplied CSV is retained.
Running the scripts overwrites generated data/results with new outputs.
SQLite is included with Python; no external database server is needed.
The analysis creates ed.sqlite in 05_Results and runs analysis.sql.

METHODS
K-means uses standardized waiting time and length of stay. Candidate
cluster counts 2–6 are evaluated by silhouette score (sample of 3,000).
Clustering is retrospective, not an arrival-time prediction method.
Logistic regression and random forest predict length of stay >240 min
using arrival hour, triage acuity, arrival mode and day of week only.
An 80/20 stratified split with random state 42 is used; the classification
threshold is 0.5. Evaluation includes accuracy, precision, recall, F1,
ROC-AUC and confusion-matrix counts. Dependencies are not version-pinned,
so numerical results may vary slightly across software versions.

DASHBOARD
The four report pages are Executive Overview, Arrival Patterns,
Patient Flow Clustering, and Predictive Modeling. Open the PBIX in
Power BI Desktop on Windows, or use the PDF for static viewing.
A live-connected PBIX may require access to the original semantic model.
If refreshing an imported report, update data source paths as needed to
01_Data/ed_encounters.csv and 05_Results/clustered_encounters.csv and
05_Results/model_metrics.csv. The Python scripts do not refresh Power BI.

LIMITATIONS
Synthetic data reflect the assumptions of the generator and do not
establish performance or generalizability in a real emergency department.
