
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.patches import Ellipse
import matplotlib.transforms as transforms
import warnings
import os


from sklearn.datasets import make_blobs, make_moons
from sklearn.cluster import KMeans
from sklearn.mixture import GaussianMixture
from sklearn.metrics import silhouette_score


np.random.seed(42)


warnings.filterwarnings('ignore')


sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 10

def create_output_directories():
   
    directories = ['results', 'results/kmeans', 'results/gmm']
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"Created directory: {directory}")


def generate_datasets():
    
    datasets = {}
    
    
    X_blobs, y_blobs = make_blobs(
        n_samples=150, 
        centers=3, 
        cluster_std=0.8, 
        random_state=42
    )
    datasets['blobs'] = (X_blobs, y_blobs, "make_blobs (Spherical Clusters)")
    
    X_moons, y_moons = make_moons(
        n_samples=150, 
        noise=0.1, 
        random_state=42
    )
    datasets['moons'] = (X_moons, y_moons, "make_moons (Non-spherical Clusters)")
    
    print("\n" + "="*70)
    print("DATASETS GENERATED")
    print("="*70)
    print(f"1. make_blobs: {X_blobs.shape[0]} samples, 2 features")
    print(f"   - Well-separated spherical clusters")
    print(f"   - Good baseline for K-Means evaluation")
    print(f"\n2. make_moons: {X_moons.shape[0]} samples, 2 features")
    print(f"   - Non-linearly separable crescent shapes")
    print(f"   - Challenges K-Means assumptions")
    print("="*70 + "\n")
    
    return datasets


def plot_dataset(X, y, title, filename):
    
    plt.figure(figsize=(10, 8))
    scatter = plt.scatter(X[:, 0], X[:, 1], c=y, cmap='viridis', 
                         s=50, alpha=0.6, edgecolors='k', linewidth=0.5)
    plt.colorbar(scatter, label='True Label')
    plt.title(f'{title}\n(Ground Truth)', fontsize=14, fontweight='bold')
    plt.xlabel('Feature 1', fontsize=12)
    plt.ylabel('Feature 2', fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Saved: {filename}")


def kmeans_clustering(X, k, init_method='k-means++'):
    
    model = KMeans(
        n_clusters=k, 
        init=init_method, 
        n_init=10,
        max_iter=300, 
        random_state=42
    )
    
    labels = model.fit_predict(X)
    
    centers = model.cluster_centers_
    
    
    inertia = model.inertia_
    
    if k > 1 and k < len(X):
        silhouette = silhouette_score(X, labels)
    else:
        silhouette = -1 
    
    return model, labels, centers, inertia, silhouette


def plot_kmeans_results(X, labels, centers, k, init_method, dataset_name, 
                        silhouette, filename):
    
    plt.figure(figsize=(10, 8))
    
    
    scatter = plt.scatter(X[:, 0], X[:, 1], c=labels, cmap='viridis',
                         s=50, alpha=0.6, edgecolors='k', linewidth=0.5)
    
    
    plt.scatter(centers[:, 0], centers[:, 1], 
               marker='X', s=300, c='red', 
               edgecolors='black', linewidth=2,
               label='Cluster Centers', zorder=10)
    
    plt.colorbar(scatter, label='Cluster')
    plt.title(f'K-Means: {dataset_name}\n'
             f'k={k}, init={init_method}, Silhouette={silhouette:.3f}',
             fontsize=14, fontweight='bold')
    plt.xlabel('Feature 1', fontsize=12)
    plt.ylabel('Feature 2', fontsize=12)
    plt.legend(loc='best')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Saved: {filename}")


def run_kmeans_analysis(datasets):
    
    print("\n" + "="*70)
    print("PART 1: K-MEANS CLUSTERING ANALYSIS")
    print("="*70)
    
    k_values = [2, 3, 4, 5]
    init_methods = ['k-means++', 'random']
    
    all_results = {}
    
    for dataset_name, (X, y_true, dataset_title) in datasets.items():
        print(f"\n{'='*70}")
        print(f"Processing: {dataset_title}")
        print(f"{'='*70}")
        
       
        plot_dataset(X, y_true, dataset_title, 
                    f'results/kmeans/{dataset_name}_original.png')
        
        
        results = []
        inertia_dict = {method: [] for method in init_methods}
      
        for init_method in init_methods:
            print(f"\nInitialization: {init_method}")
            print("-" * 50)
            
            for k in k_values:
               
                model, labels, centers, inertia, silhouette = kmeans_clustering(
                    X, k, init_method
                )
                
              
                results.append({
                    'Dataset': dataset_name,
                    'k': k,
                    'Init': init_method,
                    'Silhouette': silhouette,
                    'Inertia': inertia
                })
                
                inertia_dict[init_method].append(inertia)
                
                print(f"k={k}: Silhouette={silhouette:.4f}, Inertia={inertia:.2f}")
                
                
                filename = f'results/kmeans/{dataset_name}_k{k}_{init_method}.png'
                plot_kmeans_results(X, labels, centers, k, init_method,
                                   dataset_title, silhouette, filename)
        
        
        create_elbow_plot(k_values, inertia_dict, dataset_title, dataset_name)
        
        all_results[dataset_name] = results
    
    
    create_kmeans_summary_table(all_results)
    
    return all_results


def create_elbow_plot(k_values, inertia_dict, dataset_title, dataset_name):
    
    plt.figure(figsize=(10, 6))
    
    for init_method, inertia_values in inertia_dict.items():
        plt.plot(k_values, inertia_values, marker='o', linewidth=2,
                markersize=8, label=f'init={init_method}')
    
    plt.title(f'Elbow Method: {dataset_title}\n'
             f'(Finding Optimal k)', fontsize=14, fontweight='bold')
    plt.xlabel('Number of Clusters (k)', fontsize=12)
    plt.ylabel('Inertia (Within-Cluster Sum of Squares)', fontsize=12)
    plt.xticks(k_values)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    filename = f'results/kmeans/{dataset_name}_elbow.png'
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Saved: {filename}")


def create_kmeans_summary_table(all_results):
    
    print("\n" + "="*70)
    print("K-MEANS CLUSTERING RESULTS SUMMARY")
    print("="*70)
    
   
    all_data = []
    for dataset_name, results in all_results.items():
        all_data.extend(results)
    
    df = pd.DataFrame(all_data)
    
    print("\nSilhouette Scores by Dataset and k:")
    print("-" * 70)
    pivot_silhouette = df.pivot_table(
        values='Silhouette', 
        index=['Dataset', 'Init'], 
        columns='k', 
        aggfunc='first'
    )
    print(pivot_silhouette.to_string())
    
    print("\n" + "="*70)
    
    
    df.to_csv('results/kmeans/summary_metrics.csv', index=False)
    print("\nDetailed metrics saved to: results/kmeans/summary_metrics.csv")


def gmm_clustering(X, k, covariance_type='full'):
    
    model = GaussianMixture(
        n_components=k,
        covariance_type=covariance_type,
        n_init=10,
        max_iter=300,
        random_state=42
    )
    
    
    model.fit(X)
    labels = model.predict(X)
    
   
    means = model.means_  
    covariances = model.covariances_  
    
   
    log_likelihood = model.score(X)  
    bic = model.bic(X)  
    
    if k > 1 and k < len(X):
        silhouette = silhouette_score(X, labels)
    else:
        silhouette = -1
    
    return model, labels, means, covariances, log_likelihood, bic, silhouette


def confidence_ellipse(mean, cov, ax, n_std=2.0, facecolor='none', **kwargs):
    
    eigenvalues, eigenvectors = np.linalg.eigh(cov)
    
    
    angle = np.degrees(np.arctan2(eigenvectors[1, 0], eigenvectors[0, 0]))
    
    
    width, height = 2 * n_std * np.sqrt(eigenvalues)
    
    ellipse = Ellipse(mean, width, height, angle=angle,
                     facecolor=facecolor, edgecolor='black',
                     linewidth=2, **kwargs)
    ax.add_patch(ellipse)
    
    return ellipse


def plot_gmm_results(X, labels, means, covariances, k, cov_type, 
                    dataset_name, silhouette, bic, log_likelihood, filename):
    
    fig, ax = plt.subplots(figsize=(10, 8))
    
    scatter = ax.scatter(X[:, 0], X[:, 1], c=labels, cmap='viridis',
                        s=50, alpha=0.6, edgecolors='k', linewidth=0.5)
    
    
    ax.scatter(means[:, 0], means[:, 1], 
              marker='*', s=500, c='red', 
              edgecolors='black', linewidth=2,
              label='Component Means', zorder=10)
    
   
    colors = plt.cm.viridis(np.linspace(0, 1, k))
    for i in range(k):
        if cov_type == 'full':
            cov = covariances[i]
        else:  
            cov = np.diag(covariances[i])
        
        confidence_ellipse(means[i], cov, ax, n_std=2.0,
                         alpha=0.3, facecolor=colors[i], zorder=0)
    
    plt.colorbar(scatter, label='Cluster')
    ax.set_title(f'GMM (EM): {dataset_name}\n'
                f'k={k}, cov={cov_type}, Silhouette={silhouette:.3f}\n'
                f'BIC={bic:.2f}, Log-Likelihood={log_likelihood:.2f}',
                fontsize=12, fontweight='bold')
    ax.set_xlabel('Feature 1', fontsize=12)
    ax.set_ylabel('Feature 2', fontsize=12)
    ax.legend(loc='best')
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Saved: {filename}")


def run_gmm_analysis(datasets):
    
    print("\n" + "="*70)
    print("PART 2: GAUSSIAN MIXTURE MODELS (EM ALGORITHM)")
    print("="*70)
    
    k_values = [2, 3, 4, 5]
    cov_types = ['full', 'diag']
    
    all_results = {}
    
    for dataset_name, (X, y_true, dataset_title) in datasets.items():
        print(f"\n{'='*70}")
        print(f"Processing: {dataset_title}")
        print(f"{'='*70}")
        
        results = []
        bic_dict = {cov_type: [] for cov_type in cov_types}
        
        for cov_type in cov_types:
            print(f"\nCovariance Type: {cov_type}")
            print("-" * 50)
            
            for k in k_values:
                
                model, labels, means, covariances, log_likelihood, bic, silhouette = \
                    gmm_clustering(X, k, cov_type)
                
                
                results.append({
                    'Dataset': dataset_name,
                    'k': k,
                    'Cov_Type': cov_type,
                    'Silhouette': silhouette,
                    'BIC': bic,
                    'Log_Likelihood': log_likelihood
                })
                
                bic_dict[cov_type].append(bic)
                
                print(f"k={k}: Silhouette={silhouette:.4f}, "
                     f"BIC={bic:.2f}, Log-Likelihood={log_likelihood:.2f}")
                
               
                filename = f'results/gmm/{dataset_name}_k{k}_{cov_type}.png'
                plot_gmm_results(X, labels, means, covariances, k, cov_type,
                               dataset_title, silhouette, bic, log_likelihood, filename)
        
       
        create_bic_plot(k_values, bic_dict, dataset_title, dataset_name)
        
        all_results[dataset_name] = results
    
    
    create_gmm_summary_table(all_results)
    
    return all_results


def create_bic_plot(k_values, bic_dict, dataset_title, dataset_name):
    
    plt.figure(figsize=(10, 6))
    
    for cov_type, bic_values in bic_dict.items():
        plt.plot(k_values, bic_values, marker='o', linewidth=2,
                markersize=8, label=f'cov_type={cov_type}')
    
    plt.title(f'BIC Scores: {dataset_title}\n'
             f'(Lower is Better)', fontsize=14, fontweight='bold')
    plt.xlabel('Number of Components (k)', fontsize=12)
    plt.ylabel('Bayesian Information Criterion (BIC)', fontsize=12)
    plt.xticks(k_values)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    filename = f'results/gmm/{dataset_name}_bic.png'
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Saved: {filename}")


def create_gmm_summary_table(all_results):
    
    print("\n" + "="*70)
    print("GMM (EM) CLUSTERING RESULTS SUMMARY")
    print("="*70)
    
    all_data = []
    for dataset_name, results in all_results.items():
        all_data.extend(results)
    
    df = pd.DataFrame(all_data)
    
    
    print("\nSilhouette Scores by Dataset and k:")
    print("-" * 70)
    pivot_silhouette = df.pivot_table(
        values='Silhouette',
        index=['Dataset', 'Cov_Type'],
        columns='k',
        aggfunc='first'
    )
    print(pivot_silhouette.to_string())
    
    
    print("\n\nBIC Scores by Dataset and k (Lower is Better):")
    print("-" * 70)
    pivot_bic = df.pivot_table(
        values='BIC',
        index=['Dataset', 'Cov_Type'],
        columns='k',
        aggfunc='first'
    )
    print(pivot_bic.to_string())
    
    
    print("\n\nLog-Likelihood by Dataset and k (Higher is Better):")
    print("-" * 70)
    pivot_ll = df.pivot_table(
        values='Log_Likelihood',
        index=['Dataset', 'Cov_Type'],
        columns='k',
        aggfunc='first'
    )
    print(pivot_ll.to_string())
    
    print("\n" + "="*70)
    
    
    df.to_csv('results/gmm/summary_metrics.csv', index=False)
    print("\nDetailed metrics saved to: results/gmm/summary_metrics.csv")


def create_comparison_analysis(kmeans_results, gmm_results):
    
    print("\n" + "="*70)
    print("COMPARATIVE ANALYSIS: K-MEANS vs GMM")
    print("="*70)
    
    print("\nKey Findings:")
    print("-" * 70)
    
    print("\n1. make_blobs (Spherical Clusters):")
    print("   - Expected: Both algorithms should perform well")
    print("   - K-Means: Well-suited due to spherical, well-separated clusters")
    print("   - GMM: Should also perform well, possibly with slightly lower BIC")
    print("         due to additional parameters")
    
    print("\n2. make_moons (Non-spherical Clusters):")
    print("   - Expected: GMM should outperform K-Means")
    print("   - K-Means: Struggles with non-convex shapes")
    print("   - GMM with 'full' covariance: Can better model crescent shapes")
    
    print("\n3. Initialization Strategy (K-Means):")
    print("   - k-means++: Generally more stable, better convergence")
    print("   - random: May converge to local optima")
    
    print("\n4. Covariance Type (GMM):")
    print("   - full: More flexible, can model any ellipse orientation")
    print("   - diag: Simpler, axis-aligned ellipses only")
    
    print("\n5. Model Selection:")
    print("   - K-Means: Use elbow method and silhouette score")
    print("   - GMM: BIC is most principled approach")
    
    print("\n" + "="*70)


def create_summary_report():
    
    print("\n" + "="*70)
    print("PROJECT COMPLETION SUMMARY")
    print("="*70)
    
    print("\nCompleted Tasks:")
    print("✓ Generated synthetic datasets (make_blobs, make_moons)")
    print("✓ Implemented K-Means clustering with multiple k values")
    print("✓ Tested initialization strategies (k-means++, random)")
    print("✓ Implemented Gaussian Mixture Models (EM)")
    print("✓ Tested covariance types (full, diag)")
    print("✓ Generated all required visualizations")
    print("✓ Computed evaluation metrics (silhouette, BIC, log-likelihood)")
    print("✓ Created elbow and BIC plots for model selection")
    print("✓ Saved detailed results and summary tables")
    
    print("\nGenerated Files:")
    print("📁 results/kmeans/ - K-Means clustering visualizations and metrics")
    print("📁 results/gmm/ - GMM visualizations and metrics")
    print("📄 results/kmeans/summary_metrics.csv - K-Means detailed results")
    print("📄 results/gmm/summary_metrics.csv - GMM detailed results")
    
    print("\nKey Learning Points:")
    print("1. K-Means is fast and works well for spherical clusters")
    print("2. GMM is more flexible and handles elliptical clusters better")
    print("3. Initialization matters for K-Means convergence")
    print("4. BIC is better than silhouette for GMM model selection")
    print("5. Dataset characteristics determine which algorithm to use")
    
    print("\n" + "="*70)
    print("All analyses complete! Ready for report generation.")
    print("="*70 + "\n")


def main():
    
    print("\n" + "="*70)
    print("CS 6375 MACHINE LEARNING - PROJECT 4")
    print("K-Means Clustering and Gaussian Mixture Models")
    print("Author: Hasnat Jamil Bhuiyan (dal891998)")
    print("="*70)
    
   
    print("\nStep 1: Creating output directories...")
    create_output_directories()
    
    
    print("\nStep 2: Generating synthetic datasets...")
    datasets = generate_datasets()
    
   
    print("\nStep 3: Running K-Means clustering analysis...")
    kmeans_results = run_kmeans_analysis(datasets)
    
    
    print("\nStep 4: Running GMM (EM) clustering analysis...")
    gmm_results = run_gmm_analysis(datasets)
    
    
    print("\nStep 5: Creating comparative analysis...")
    create_comparison_analysis(kmeans_results, gmm_results)
    
    
    create_summary_report()
    
    print("\n✅ Analysis complete! Check the 'results' folder for all outputs.")


if __name__ == "__main__":
    main()
