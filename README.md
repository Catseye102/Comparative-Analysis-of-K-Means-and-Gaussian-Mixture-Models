# Comparative Analysis of K-Means and Gaussian Mixture Models

This project compares two unsupervised learning algorithms - K-Means clustering and Gaussian Mixture Models (GMMs) fitted with the Expectation-Maximization (EM) algorithm - on synthetic datasets with different geometric structures.

Repository name: `Comparative-Analysis-of-K-Means-and-Gaussian-Mixture-Models`

## What the project does

The experiment is fully reproducible from `main.py`. It generates two 2D datasets with `random_state=42`:

- `make_blobs`: 150 points in three well-separated, approximately spherical clusters (`cluster_std=0.8`). This is a favorable case for K-Means.
- `make_moons`: 150 noisy points in two interleaving crescent-shaped clusters (`noise=0.1`). This tests the limitations of spherical-cluster assumptions.

### K-Means experiments

For each dataset, K-Means is run with:

- `k` in `{2, 3, 4, 5}`;
- `init="k-means++"` and `init="random"`;
- `n_init=10`, `max_iter=300`, and `random_state=42`.

The code saves color-coded cluster plots with centroid markers, computes silhouette scores and inertia, and creates an elbow plot for each dataset. Silhouette scores measure separation and cohesion, while inertia is the within-cluster sum of squared distances minimized by K-Means.

### GMM / EM experiments

For each dataset, Gaussian Mixture Models are fitted for the same component counts, using both:

- `covariance_type="full"`: each Gaussian can have an independently oriented covariance ellipse;
- `covariance_type="diag"`: covariance is axis-aligned, using a simpler model.

The implementation uses `GaussianMixture` with `n_init=10`, `max_iter=300`, and `random_state=42`. Each result includes a cluster plot with component means and approximately 2-standard-deviation confidence ellipses. The code also computes:

- silhouette score for the hard labels obtained from the most probable component;
- average log-likelihood from `GaussianMixture.score(X)`; higher values indicate a better in-sample density fit;
- BIC from `GaussianMixture.bic(X)`; lower values indicate a better fit/complexity trade-off.

## Results

The saved CSV files contain all 32 model configurations: 16 K-Means runs and 16 GMM runs.

### K-Means findings

- On `make_blobs`, `k=3` is clearly best, with a silhouette score of approximately `0.8760` for both initialization methods. This matches the known three-cluster construction.
- On `make_moons`, the best silhouette score is approximately `0.4934` at `k=2`, much lower than on `make_blobs`. K-Means partitions the crescents with approximately linear boundaries instead of following their curved shapes.
- Inertia decreases as `k` increases, as expected. The elbow is visually clear near `k=3` for `make_blobs` but is not clearly informative for `make_moons`.
- With the fixed seed used here, `k-means++` and `random` produce identical results for several settings and only small differences for others. This run does not establish that one initialization is uniformly better; repeated runs with multiple seeds would be needed to measure stability.

### GMM findings

- On `make_blobs`, the best silhouette score is also approximately `0.8760` at `k=3`. The lowest BIC is `1094.90` for `k=3` with diagonal covariance, indicating that the simpler covariance model is sufficient for this dataset.
- On `make_moons`, the lowest BIC among the tested models is `492.49` for `k=5` with full covariance. The model uses several Gaussian components to approximate each crescent, and full covariance improves the density fit over diagonal covariance (`492.49` versus `545.42` at `k=5`).
- The GMM log-likelihood on `make_moons` improves as more flexible models are used, reaching approximately `-1.1573` for `k=5`, full covariance. BIC is still necessary because log-likelihood alone rewards additional model flexibility and does not penalize complexity.
- GMM is more expressive for elliptical or overlapping distributions and provides probabilistic assignments. However, its silhouette score on `make_moons` is not higher than the best K-Means silhouette in this experiment. This is not a contradiction: silhouette evaluates the hard partition, whereas BIC and log-likelihood evaluate the probabilistic density model.

The existing `Report.pdf` presents the plots, summary tables, methodology, and discussion in an eight-page report. The report can be regenerated after rerunning the experiment.

## Project structure

```text
.
├── main.py
├── requirements.txt
├── Report.pdf
├── Project-4.pdf
├── results/
│   ├── kmeans/
│   │   ├── *.png
│   │   └── summary_metrics.csv
│   └── gmm/
│       ├── *.png
│       └── summary_metrics.csv
└── Project-4 Extra Stuff/
    ├── generate_report.py
    ├── cs6375_project4_ai_transcript.txt
    └── verification and supporting documentation
```

`Project-4.pdf` is the original course assignment. The AI transcript is included because the assignment asks for one when AI assistance is used.

## Reproduce the project

The commands below assume that the repository root is the current directory. Do not depend on the included local `venv`; create a fresh environment on the new computer.

### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -X utf8 main.py
python -X utf8 "Project-4 Extra Stuff\generate_report.py"
```

If PowerShell blocks activation, either allow scripts for the current user or use the Command Prompt activation command:

```cmd
.venv\Scripts\activate.bat
```

The `-X utf8` option ensures that the checkmark and other Unicode status messages print correctly on a default Windows console.

### Linux or macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python3 -X utf8 main.py
python3 -X utf8 "Project-4 Extra Stuff/generate_report.py"
```

Run the report-generation command from the repository root because the script reads the relative paths under `results/`. It writes `Report.pdf` in the root directory.

## Generated outputs

Running `main.py` recreates the following artifacts:

- `results/kmeans/`: two original dataset plots, sixteen model plots, two elbow plots, and one CSV.
- `results/gmm/`: sixteen model plots, two BIC plots, and one CSV.
- `results/kmeans/summary_metrics.csv`: dataset, `k`, initialization, silhouette, and inertia for every K-Means run.
- `results/gmm/summary_metrics.csv`: dataset, `k`, covariance type, silhouette, BIC, and log-likelihood for every GMM run.
- `Report.pdf`: regenerated by `Project-4 Extra Stuff/generate_report.py`.

The plots and CSV files are generated artifacts, so they can either be committed as evidence of the reported run or omitted and regenerated by users.

## Dependencies

The project uses Python, NumPy, pandas, scikit-learn, Matplotlib, seaborn, and SciPy. Install the versions specified in `requirements.txt` with `pip`.

## Scope and limitations

This is an educational experiment on small, synthetic, two-dimensional datasets. It does not load external data, perform supervised prediction, expose a web service, or implement production deployment. The experiment also uses one fixed random seed; a broader stability study would repeat the models across multiple seeds.
