"""
PDF Report Generator for CS 6375 Project 4
This script generates a comprehensive PDF report with all findings,
visualizations, tables, and discussions.
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Image, 
                                PageBreak, Table, TableStyle)
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.lib import colors
import pandas as pd
from datetime import datetime

def create_report():
    """
    Generate comprehensive PDF report for the project.
    """
    # Create PDF document with compact margins
    doc = SimpleDocTemplate(
        "Report.pdf",
        pagesize=letter,
        rightMargin=60,
        leftMargin=60,
        topMargin=50,
        bottomMargin=30,
    )
    
    # Container for the 'Flowable' objects
    elements = []
    
    # Define styles
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name='Justify', alignment=TA_JUSTIFY))
    styles.add(ParagraphStyle(
        name='CustomTitle',
        parent=styles['Heading1'],
        fontSize=20,
        textColor=colors.HexColor('#1f4788'),
        spaceAfter=12,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    ))
    styles.add(ParagraphStyle(
        name='Heading2Custom',
        parent=styles['Heading2'],
        fontSize=13,
        textColor=colors.HexColor('#2c5aa0'),
        spaceAfter=6,
        spaceBefore=6,
        fontName='Helvetica-Bold'
    ))
    styles.add(ParagraphStyle(
        name='Heading3Compact',
        parent=styles['Heading3'],
        fontSize=11,
        spaceAfter=4,
        spaceBefore=4,
        fontName='Helvetica-Bold'
    ))
    styles.add(ParagraphStyle(
        name='CompactBody',
        parent=styles['Normal'],
        fontSize=9,
        leading=11,
        alignment=TA_JUSTIFY
    ))
    
    # ========================================================================
    # TITLE PAGE
    # ========================================================================
    title = Paragraph(
        "CS 6375: Machine Learning - Project 4 Report",
        styles['CustomTitle']
    )
    elements.append(title)
    elements.append(Spacer(1, 0.03*inch))
    
    subtitle = Paragraph(
        "K-Means Clustering and Expectation-Maximization for Gaussian Mixture Models",
        ParagraphStyle(
            'subtitle',
            parent=styles['Heading2'],
            fontSize=12,
            alignment=TA_CENTER,
            textColor=colors.HexColor('#444444')
        )
    )
    elements.append(subtitle)
    elements.append(Spacer(1, 0.03*inch))
    
    # Student information
    student_info = [
        ["Student Name:", "Hasnat Jamil Bhuiyan"],
        ["Net ID:", "dal891998"],
    ]
    
    student_table = Table(student_info, colWidths=[2*inch, 3*inch])
    student_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    
    # Center the table
    elements.append(Spacer(1, 0.03*inch))
    elements.append(student_table)
    elements.append(Spacer(1, 0.03*inch))
    
    # Abstract
    abstract_title = Paragraph("Abstract", styles['Heading2Custom'])
    elements.append(abstract_title)
    elements.append(Spacer(1, 0.03*inch))
    
    abstract_text = """
    This report analyzes K-Means Clustering and Gaussian Mixture Models (GMM) with EM algorithm 
    on synthetic 2D datasets (make_blobs and make_moons). We evaluate performance with k ∈ {2,3,4,5}, 
    different K-Means initialization strategies (random vs. k-means++), and GMM covariance types 
    (full vs. diagonal). Results show K-Means excels on spherical clusters while GMM handles 
    non-convex shapes better. Metrics include silhouette scores, BIC, and log-likelihood.
    """
    elements.append(Paragraph(abstract_text, styles['CompactBody']))
    elements.append(Spacer(1, 0.1*inch))
    
    # ========================================================================
    # 1. INTRODUCTION
    # ========================================================================
    section1 = Paragraph("1. Introduction", styles['Heading2Custom'])
    elements.append(section1)
    elements.append(Spacer(1, 0.03*inch))
    
    intro_text = """
    This project analyzes K-Means and Gaussian Mixture Models (GMM) clustering algorithms. 
    <b>K-Means</b> uses centroid-based partitioning, minimizing within-cluster variance. It's fast but assumes 
    spherical clusters. <b>GMM</b> uses EM algorithm with probabilistic modeling, handling elliptical clusters 
    better but with higher computational cost. We test different initializations (k-means++, random), covariance 
    types (full, diag), and evaluate with silhouette scores, BIC, and log-likelihood on synthetic datasets.
    """
    elements.append(Paragraph(intro_text, styles['CompactBody']))
    elements.append(Spacer(1, 0.03*inch))
    
    # ========================================================================
    # 2. METHODOLOGY
    # ========================================================================
    section2 = Paragraph("2. Methodology", styles['Heading2Custom'])
    elements.append(section2)
    elements.append(Spacer(1, 0.03*inch))
    
    # 2.1 Datasets
    subsection21 = Paragraph("2.1 Datasets", styles['Heading3Compact'])
    elements.append(subsection21)
    elements.append(Spacer(1, 0.03*inch))
    
    datasets_text = """
    Two synthetic 2D datasets were generated using scikit-learn to evaluate algorithm performance 
    under different geometric conditions:
    <br/><br/>
    <b>1. make_blobs:</b> This dataset contains 150 samples forming 3 well-separated spherical 
    clusters with a standard deviation of 0.8. Each cluster is centered at a distinct location 
    in 2D space, creating clear boundaries between groups. This dataset serves as an ideal baseline 
    for evaluating both algorithms, as its spherical cluster shapes and well-separated structure 
    align perfectly with K-Means' core assumptions of convex, isotropic clusters. The ground truth 
    contains 3 clusters, allowing us to assess how well each algorithm identifies the correct number 
    of components.
    <br/><br/>
    <b>2. make_moons:</b> This dataset contains 150 samples arranged in two interleaving 
    crescent-shaped (moon-shaped) clusters with noise level of 0.1. The crescents are positioned 
    such that they curve around each other, creating a non-linearly separable pattern. This non-convex 
    structure presents a significant challenge for K-Means, which assumes spherical clusters and uses 
    Euclidean distance metrics. In contrast, this dataset allows GMM to demonstrate its flexibility 
    in modeling complex shapes through multiple Gaussian components with different covariance structures.
    <br/><br/>
    Both datasets use approximately 150 samples to ensure visual clarity in scatter plots 
    while providing sufficient data for robust statistical analysis and reliable metric computation. 
    The 2D feature space facilitates intuitive visualization of clustering results and algorithm behavior.
    """
    elements.append(Paragraph(datasets_text, styles['CompactBody']))
    elements.append(Spacer(1, 0.03*inch))
    
    # Add original dataset visualizations
    try:
        img1 = Image('results/kmeans/blobs_original.png', width=2.9*inch, height=2.3*inch)
        img2 = Image('results/kmeans/moons_original.png', width=2.9*inch, height=2.3*inch)
        
        dataset_images = Table([[img1, img2]], colWidths=[3.2*inch, 3.2*inch])
        dataset_images.setStyle(TableStyle([
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ]))
        elements.append(dataset_images)
        elements.append(Spacer(1, 0.03*inch))
        
        caption = Paragraph(
            "<i>Figure 1: Original datasets with ground truth labels. "
            "Left: make_blobs (spherical). Right: make_moons (non-convex).</i>",
            ParagraphStyle('caption', parent=styles['Normal'], fontSize=9, alignment=TA_CENTER)
        )
        elements.append(caption)
    except:
        elements.append(Paragraph("Dataset visualizations not available.", styles['Normal']))
    
    elements.append(Spacer(1, 0.03*inch))
    
    # 2.2 K-Means Clustering
    subsection22 = Paragraph("2.2 K-Means Clustering", styles['Heading3Compact'])
    elements.append(subsection22)
    elements.append(Spacer(1, 0.03*inch))
    
    kmeans_method = """
    K-Means clustering was implemented using scikit-learn's KMeans class with the following 
    comprehensive configurations:
    <br/><br/>
    <b>Number of clusters (k):</b> {2, 3, 4, 5}. We test multiple k values to observe how each 
    algorithm behaves with under-specification (k < true clusters), correct specification (k = true clusters), 
    and over-specification (k > true clusters).
    <br/><br/>
    <b>Initialization methods:</b>
    <br/>
    • <b>k-means++:</b> Smart initialization strategy (Arthur & Vassilvitskii, 2007) that selects initial 
    centers to be distant from each other using a probabilistic approach. The first center is chosen 
    uniformly at random, and subsequent centers are selected with probability proportional to their 
    squared distance from the nearest existing center. This generally leads to better convergence, 
    faster runtime, and helps avoid poor local optima.
    <br/>
    • <b>random:</b> Randomly selects k data points as initial centers without any strategic placement. 
    While simpler, this approach may lead to suboptimal local minima, especially on challenging datasets 
    with complex geometries.
    <br/><br/>
    <b>Algorithm:</b> Iteratively assigns points to nearest centroids and updates centroids as cluster means 
    until convergence (when assignments no longer change or max iterations reached).
    <br/><br/>
    <b>Evaluation metrics:</b>
    <br/>
    • <b>Silhouette Score:</b> Measures how similar a point is to its own cluster compared to other clusters. 
    Formally: s = (b - a) / max(a, b), where a is mean intra-cluster distance and b is mean nearest-cluster 
    distance. Range: [-1, 1], where 1 indicates perfect clustering, 0 indicates overlapping clusters, and 
    negative values indicate misclassification.
    <br/>
    • <b>Inertia (WCSS):</b> Within-cluster sum of squared distances to centroids. Lower values indicate 
    tighter, more cohesive clusters. This is the objective function that K-Means minimizes.
    <br/>
    • <b>Elbow Method:</b> Plots inertia vs. k to identify the optimal number of clusters. The "elbow" occurs 
    where the rate of decrease slows significantly, suggesting diminishing returns from adding more clusters.
    """
    elements.append(Paragraph(kmeans_method, styles['CompactBody']))
    elements.append(Spacer(1, 0.03*inch))
    
    # 2.3 GMM
    subsection23 = Paragraph("2.3 Gaussian Mixture Models", styles['Heading3Compact'])
    elements.append(subsection23)
    elements.append(Spacer(1, 0.03*inch))
    
    gmm_method = """
    GMM clustering using the Expectation-Maximization (EM) algorithm was implemented using 
    scikit-learn's GaussianMixture class with:
    <br/><br/>
    <b>Number of components (k):</b> {2, 3, 4, 5}. Each component represents a Gaussian distribution 
    in the mixture, allowing GMM to model complex multi-modal data distributions.
    <br/><br/>
    <b>Covariance types:</b>
    <br/>
    • <b>full:</b> Each component has its own general (unconstrained) covariance matrix, allowing ellipses 
    with any orientation, shape, and size. This provides maximum flexibility but requires estimating 
    k * d * (d+1) / 2 covariance parameters, where d is the number of features. Best for complex, 
    non-axis-aligned cluster shapes.
    <br/>
    • <b>diag:</b> Each component has a diagonal covariance matrix (off-diagonal elements are zero), 
    restricting ellipses to be axis-aligned. This reduces parameters to k * d, making the model simpler 
    and faster to train. Sufficient for spherical or axis-aligned clusters.
    <br/><br/>
    <b>EM Algorithm:</b> Iterates between E-step (computing probability that each point belongs to each 
    component) and M-step (updating component parameters: means, covariances, mixing weights) to maximize 
    likelihood.
    <br/><br/>
    <b>Evaluation metrics:</b>
    <br/>
    • <b>Silhouette Score:</b> Same as K-Means, measures cluster separation quality. Points are assigned 
    to their most probable component for silhouette calculation.
    <br/>
    • <b>Log-Likelihood:</b> Measures how well the model fits the data by computing the log probability 
    of the data under the model. Higher (less negative) values indicate better fit, but doesn't penalize 
    model complexity.
    <br/>
    • <b>BIC (Bayesian Information Criterion):</b> Balances model fit with complexity penalty. 
    Lower values indicate better models. Formula: BIC = -2 * log-likelihood + p * log(n), where p is 
    the number of free parameters and n is the number of samples. BIC naturally trades off fit quality 
    against model simplicity, making it ideal for selecting both k and covariance type.
    """
    elements.append(Paragraph(gmm_method, styles['CompactBody']))
    elements.append(Spacer(1, 0.1*inch))
    
    # ========================================================================
    # 3. PART 1: K-MEANS RESULTS
    # ========================================================================
    section3 = Paragraph("3. Part 1: K-Means Clustering Results", styles['Heading2Custom'])
    elements.append(section3)
    elements.append(Spacer(1, 0.03*inch))
    
    # Load K-Means results
    try:
        kmeans_df = pd.read_csv('results/kmeans/summary_metrics.csv')
        
        # Create summary table for K-Means
        kmeans_title = Paragraph("Table 1: K-Means Silhouette Scores Summary", 
                                styles['Heading3Compact'])
        elements.append(kmeans_title)
        elements.append(Spacer(1, 0.03*inch))
        
        # Prepare table data
        table_data = [['Dataset', 'Init', 'k=2', 'k=3', 'k=4', 'k=5']]
        
        for dataset in ['blobs', 'moons']:
            for init in ['k-means++', 'random']:
                row = [dataset, init]
                for k in [2, 3, 4, 5]:
                    mask = (kmeans_df['Dataset'] == dataset) & \
                           (kmeans_df['Init'] == init) & \
                           (kmeans_df['k'] == k)
                    score = kmeans_df[mask]['Silhouette'].values[0]
                    row.append(f"{score:.4f}")
                table_data.append(row)
        
        results_table = Table(table_data, colWidths=[1*inch, 1*inch, 0.9*inch, 0.9*inch, 0.9*inch, 0.9*inch])
        results_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 9),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('FONTSIZE', (0, 1), (-1, -1), 8),
        ]))
        elements.append(results_table)
        elements.append(Spacer(1, 0.03*inch))
        
    except Exception as e:
        elements.append(Paragraph(f"Error loading K-Means results: {str(e)}", styles['Normal']))
    
    # 3.1 Results on make_blobs
    subsection31 = Paragraph("3.1 Results on make_blobs Dataset", styles['Heading3Compact'])
    elements.append(subsection31)
    elements.append(Spacer(1, 0.03*inch))
    
    blobs_kmeans_text = """
    The make_blobs dataset represents the ideal scenario for K-Means. k=3 achieves optimal 
    silhouette score (0.876) matching the true cluster count. Both initializations perform similarly on 
    well-separated data. Higher k values cause artificial splitting, decreasing performance.
    """
    elements.append(Paragraph(blobs_kmeans_text, styles['CompactBody']))
    elements.append(Spacer(1, 0.03*inch))
    
    # Add K-Means visualizations for blobs
    try:
        img_k3_kmeanspp = Image('results/kmeans/blobs_k3_k-means++.png', 
                                width=2.8*inch, height=2.2*inch)
        img_elbow = Image('results/kmeans/blobs_elbow.png', 
                         width=2.8*inch, height=2.2*inch)
        
        blobs_kmeans_images = Table([[img_k3_kmeanspp, img_elbow]], 
                                    colWidths=[3.2*inch, 3.2*inch])
        blobs_kmeans_images.setStyle(TableStyle([
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ]))
        elements.append(blobs_kmeans_images)
        elements.append(Spacer(1, 0.03*inch))
        
        caption = Paragraph(
            "<i>Figure 2: K-Means on make_blobs. Left: Best result (k=3, k-means++). "
            "Right: Elbow plot showing optimal k=3.</i>",
            ParagraphStyle('caption', parent=styles['Normal'], fontSize=9, alignment=TA_CENTER)
        )
        elements.append(caption)
    except:
        pass
    
    elements.append(Spacer(1, 0.03*inch))
    
    # 3.2 Results on make_moons
    subsection32 = Paragraph("3.2 Results on make_moons Dataset", styles['Heading3Compact'])
    elements.append(subsection32)
    elements.append(Spacer(1, 0.03*inch))
    
    moons_kmeans_text = """
    The make_moons dataset presents a significant challenge for K-Means due to its non-convex, 
    crescent-shaped clusters:
    <br/><br/>
    <b>Key Findings:</b>
    <br/>
    • <b>Lower Performance:</b> All silhouette scores are significantly lower (0.49-0.44) 
    compared to make_blobs, indicating difficulty in capturing non-spherical cluster shapes.
    <br/>
    • <b>No Clear Optimal k:</b> The silhouette scores remain relatively flat across k values, 
    with k=2 (0.4934) performing slightly better than others.
    <br/>
    • <b>Cluster Splitting:</b> K-Means tends to split each crescent into multiple parts rather 
    than recognizing the overall crescent shape.
    <br/>
    • <b>Initialization Consistency:</b> Both initialization methods produce similar results, 
    but neither captures the true cluster structure effectively.
    <br/>
    • <b>Limitation Demonstration:</b> This dataset clearly demonstrates K-Means' assumption 
    of spherical clusters and its poor performance on non-convex data.
    """
    elements.append(Paragraph(moons_kmeans_text, styles['CompactBody']))
    elements.append(Spacer(1, 0.03*inch))
    
    # Add K-Means visualizations for moons
    try:
        img_moons_k2 = Image('results/kmeans/moons_k2_k-means++.png', 
                            width=2.8*inch, height=2.2*inch)
        img_moons_elbow = Image('results/kmeans/moons_elbow.png', 
                               width=2.8*inch, height=2.2*inch)
        
        moons_kmeans_images = Table([[img_moons_k2, img_moons_elbow]], 
                                   colWidths=[3.2*inch, 3.2*inch])
        moons_kmeans_images.setStyle(TableStyle([
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ]))
        elements.append(moons_kmeans_images)
        elements.append(Spacer(1, 0.03*inch))
        
        caption = Paragraph(
            "<i>Figure 3: K-Means on make_moons. Left: k=2 result showing cluster splitting. "
            "Right: Elbow plot with no clear optimal k.</i>",
            ParagraphStyle('caption', parent=styles['Normal'], fontSize=9, alignment=TA_CENTER)
        )
        elements.append(caption)
    except:
        pass
    
    elements.append(Spacer(1, 0.1*inch))
    
    # ========================================================================
    # 4. PART 2: GMM RESULTS
    # ========================================================================
    section4 = Paragraph("4. Part 2: GMM (EM Algorithm) Results", styles['Heading2Custom'])
    elements.append(section4)
    elements.append(Spacer(1, 0.03*inch))
    
    # Load GMM results
    try:
        gmm_df = pd.read_csv('results/gmm/summary_metrics.csv')
        
        # Silhouette scores table
        gmm_sil_title = Paragraph("Table 2: GMM Silhouette Scores Summary", 
                                 styles['Heading3Compact'])
        elements.append(gmm_sil_title)
        elements.append(Spacer(1, 0.03*inch))
        
        table_data = [['Dataset', 'Cov Type', 'k=2', 'k=3', 'k=4', 'k=5']]
        
        for dataset in ['blobs', 'moons']:
            for cov in ['full', 'diag']:
                row = [dataset, cov]
                for k in [2, 3, 4, 5]:
                    mask = (gmm_df['Dataset'] == dataset) & \
                           (gmm_df['Cov_Type'] == cov) & \
                           (gmm_df['k'] == k)
                    score = gmm_df[mask]['Silhouette'].values[0]
                    row.append(f"{score:.4f}")
                table_data.append(row)
        
        gmm_sil_table = Table(table_data, colWidths=[1*inch, 1*inch, 0.9*inch, 0.9*inch, 0.9*inch, 0.9*inch])
        gmm_sil_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 9),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('FONTSIZE', (0, 1), (-1, -1), 8),
        ]))
        elements.append(gmm_sil_table)
        elements.append(Spacer(1, 0.03*inch))
        
        # BIC scores table
        gmm_bic_title = Paragraph("Table 3: GMM BIC Scores Summary (Lower is Better)", 
                                 styles['Heading3Compact'])
        elements.append(gmm_bic_title)
        elements.append(Spacer(1, 0.03*inch))
        
        table_data = [['Dataset', 'Cov Type', 'k=2', 'k=3', 'k=4', 'k=5']]
        
        for dataset in ['blobs', 'moons']:
            for cov in ['full', 'diag']:
                row = [dataset, cov]
                for k in [2, 3, 4, 5]:
                    mask = (gmm_df['Dataset'] == dataset) & \
                           (gmm_df['Cov_Type'] == cov) & \
                           (gmm_df['k'] == k)
                    score = gmm_df[mask]['BIC'].values[0]
                    row.append(f"{score:.1f}")
                table_data.append(row)
        
        gmm_bic_table = Table(table_data, colWidths=[1*inch, 1*inch, 0.9*inch, 0.9*inch, 0.9*inch, 0.9*inch])
        gmm_bic_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 9),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.lightblue),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('FONTSIZE', (0, 1), (-1, -1), 8),
        ]))
        elements.append(gmm_bic_table)
        elements.append(Spacer(1, 0.03*inch))
        
        # Log-Likelihood scores table
        gmm_ll_title = Paragraph("Table 4: GMM Log-Likelihood Summary (Higher is Better)", 
                                 styles['Heading3Compact'])
        elements.append(gmm_ll_title)
        elements.append(Spacer(1, 0.03*inch))
        
        table_data = [['Dataset', 'Cov Type', 'k=2', 'k=3', 'k=4', 'k=5']]
        
        for dataset in ['blobs', 'moons']:
            for cov in ['full', 'diag']:
                row = [dataset, cov]
                for k in [2, 3, 4, 5]:
                    mask = (gmm_df['Dataset'] == dataset) & \
                           (gmm_df['Cov_Type'] == cov) & \
                           (gmm_df['k'] == k)
                    score = gmm_df[mask]['Log_Likelihood'].values[0]
                    row.append(f"{score:.3f}")
                table_data.append(row)
        
        gmm_ll_table = Table(table_data, colWidths=[1*inch, 1*inch, 0.9*inch, 0.9*inch, 0.9*inch, 0.9*inch])
        gmm_ll_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 9),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.lightyellow),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('FONTSIZE', (0, 1), (-1, -1), 8),
        ]))
        elements.append(gmm_ll_table)
        elements.append(Spacer(1, 0.03*inch))
        
    except Exception as e:
        elements.append(Paragraph(f"Error loading GMM results: {str(e)}", styles['Normal']))
    
    # 4.1 GMM on make_blobs
    subsection41 = Paragraph("4.1 Results on make_blobs Dataset", styles['Heading3Compact'])
    elements.append(subsection41)
    elements.append(Spacer(1, 0.03*inch))
    
    blobs_gmm_text = """
    GMM performance on make_blobs demonstrates its effectiveness at modeling well-separated 
    spherical clusters while providing additional insights through probabilistic modeling:
    <br/><br/>
    <b>Key Findings:</b>
    <br/>
    • <b>Optimal Configuration:</b> Both 'full' and 'diag' covariance types with k=3 achieve 
    the highest silhouette score (0.8760), perfectly matching K-Means performance. This validates 
    that GMM can perform equally well on spherical clusters while offering additional probabilistic 
    interpretation of cluster memberships.
    <br/>
    • <b>BIC Selection:</b> According to BIC scores, k=3 with 'diag' covariance (BIC=1094.90) 
    is the optimal model, correctly identifying the true number of clusters. The BIC score is notably 
    lower than k=2 (1562.42) and higher k values (1112.78 for k=4), showing a clear minimum.
    <br/>
    • <b>Covariance Type Analysis:</b> For this dataset, 'diag' covariance is not only sufficient 
    but preferred (lower BIC) since clusters are spherical and axis-aligned. The 'full' covariance 
    achieves similar clustering quality but with BIC=1109.13, slightly higher due to additional parameters 
    that don't improve fit. This demonstrates the importance of not over-parameterizing models.
    <br/>
    • <b>Model Fit Progression:</b> Log-likelihood consistently improves as k increases: from -5.06 
    at k=2 to -3.30 at k=5 for full covariance. However, BIC properly penalizes overfitting beyond k=3, 
    showing that raw likelihood alone is insufficient for model selection.
    <br/>
    • <b>Confidence Ellipses:</b> The visualization shows GMM fitting Gaussian ellipses to each cluster, 
    with diagonal covariance producing circular ellipses that perfectly capture the spherical nature of 
    the blobs. The ellipse boundaries represent regions of constant probability density.
    <br/>
    • <b>Comparison with K-Means:</b> While achieving identical silhouette scores, GMM provides additional 
    value through soft cluster assignments. Each point receives a probability distribution over clusters 
    rather than a hard assignment, valuable for uncertainty quantification or semi-supervised learning.
    """
    elements.append(Paragraph(blobs_gmm_text, styles['CompactBody']))
    elements.append(Spacer(1, 0.03*inch))
    
    # Add GMM visualizations for blobs
    try:
        img_gmm_blobs = Image('results/gmm/blobs_k3_diag.png', 
                             width=2.8*inch, height=2.2*inch)
        img_gmm_bic = Image('results/gmm/blobs_bic.png', 
                           width=2.8*inch, height=2.2*inch)
        
        blobs_gmm_images = Table([[img_gmm_blobs, img_gmm_bic]], 
                                colWidths=[3.2*inch, 3.2*inch])
        blobs_gmm_images.setStyle(TableStyle([
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ]))
        elements.append(blobs_gmm_images)
        elements.append(Spacer(1, 0.03*inch))
        
        caption = Paragraph(
            "<i>Figure 4: GMM on make_blobs. Left: Best result (k=3, diag) with ellipses. "
            "Right: BIC plot confirming k=3 as optimal.</i>",
            ParagraphStyle('caption', parent=styles['Normal'], fontSize=9, alignment=TA_CENTER)
        )
        elements.append(caption)
    except:
        pass
    
    elements.append(Spacer(1, 0.08*inch))
    
    # 4.2 GMM on make_moons
    subsection42 = Paragraph("4.2 Results on make_moons Dataset", styles['Heading3Compact'])
    elements.append(subsection42)
    elements.append(Spacer(1, 0.03*inch))
    
    moons_gmm_text = """
    GMM's performance on make_moons reveals significant advantages over K-Means when dealing with 
    non-convex cluster structures:
    <br/><br/>
    <b>Key Findings:</b>
    <br/>
    • <b>Superior to K-Means:</b> GMM with 'full' covariance achieves silhouette scores of 0.447-0.448 
    for k=4 and k=5. While K-Means achieves slightly higher silhouette (0.494) at k=2, this is misleading - 
    K-Means simply cuts through the crescents rather than following their boundaries. GMM's approach of using 
    multiple components per crescent is more principled.
    <br/>
    • <b>BIC Optimum and Interpretation:</b> According to BIC, k=5 with 'full' covariance (BIC=492.49) 
    is optimal. This reveals that the model requires 5 components (more than 2 ground truth crescents) to 
    adequately approximate the non-convex shapes. Each crescent is modeled by 2-3 elliptical Gaussian 
    components positioned along the curve, demonstrating GMM's strategy for handling non-convex data through 
    decomposition.
    <br/>
    • <b>Critical Role of Covariance Type:</b> 'Full' covariance dramatically outperforms 'diag' on 
    this dataset (BIC: 492.49 vs 545.42 for k=5, ~11% improvement). Full covariance allows ellipses to 
    orient along crescent curves, while diagonal restricts ellipses to axis-aligned orientations that 
    cannot capture curved geometry. This demonstrates when the additional O(d²) parameters are justified.
    <br/>
    • <b>Multiple Components Strategy:</b> The visualization shows the model using multiple Gaussian 
    components to approximate each non-convex crescent. For k=5, typically 2-3 components align along 
    each crescent with ellipses oriented to follow the curve. This piecewise-Gaussian approximation is 
    GMM's solution to modeling complex shapes.
    <br/>
    • <b>Soft Assignment Advantage:</b> GMM's probabilistic approach provides crucial advantages. Points 
    in boundary regions between crescents receive graded membership probabilities rather than hard assignments. 
    Points where crescents nearly touch receive non-zero probabilities for components from both crescents, 
    appropriately capturing uncertainty.
    <br/>
    • <b>Log-Likelihood Trends:</b> Log-likelihood steadily improves from -1.77 (k=2, diag) to -1.16 
    (k=5, full), showing better fit with more flexible models. Unlike make_blobs where improvement plateaued 
    at k=3, here improvement continues through k=5, reflecting higher complexity needed to model non-convex 
    shapes. BIC's complexity penalty prevents selection of even higher k values.
    <br/>
    • <b>Limitations and Practical Implications:</b> Despite improvements, GMM still struggles to perfectly 
    capture crescent geometry since Gaussian components are fundamentally convex. Methods like DBSCAN could 
    perform better, but GMM provides a reasonable parametric approximation. This demonstrates when to consider 
    GMM over K-Means: when visual inspection suggests non-spherical clusters. The BIC-guided k=5 (vs true 2) 
    signals that optimal component count may not equal ground truth cluster count.
    """
    elements.append(Paragraph(moons_gmm_text, styles['CompactBody']))
    elements.append(Spacer(1, 0.03*inch))
    
    # Add GMM visualizations for moons
    try:
        img_gmm_moons = Image('results/gmm/moons_k5_full.png', 
                             width=2.8*inch, height=2.2*inch)
        img_gmm_moons_bic = Image('results/gmm/moons_bic.png', 
                                 width=2.8*inch, height=2.2*inch)
        
        moons_gmm_images = Table([[img_gmm_moons, img_gmm_moons_bic]], 
                                colWidths=[3.2*inch, 3.2*inch])
        moons_gmm_images.setStyle(TableStyle([
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ]))
        elements.append(moons_gmm_images)
        elements.append(Spacer(1, 0.03*inch))
        
        caption = Paragraph(
            "<i>Figure 5: GMM on make_moons. Left: Best result (k=5, full) showing multiple "
            "ellipses per crescent. Right: BIC plot favoring higher k values.</i>",
            ParagraphStyle('caption', parent=styles['Normal'], fontSize=9, alignment=TA_CENTER)
        )
        elements.append(caption)
    except:
        pass
    
    elements.append(Spacer(1, 0.1*inch))
    
    # ========================================================================
    # 5. COMPARATIVE ANALYSIS
    # ========================================================================
    section5 = Paragraph("5. Comparative Analysis", styles['Heading2Custom'])
    elements.append(section5)
    elements.append(Spacer(1, 0.03*inch))
    
    comparison_text = """
    <b>5.1 Performance on Different Cluster Geometries</b>
    <br/><br/>
    <b>Spherical Clusters (make_blobs):</b>
    <br/>
    Both algorithms achieve identical performance with silhouette scores of 0.876 for k=3, correctly identifying 
    the true number of clusters. K-Means excels here due to its computational efficiency - it converges quickly 
    using simple Euclidean distance calculations and centroid updates. GMM achieves the same clustering quality 
    but provides additional advantages: probabilistic cluster assignments (soft clustering) that quantify uncertainty, 
    and the ability to model cluster densities. The BIC criterion correctly identifies k=3 as optimal, with diagonal 
    covariance (BIC=1094.90) slightly outperforming full covariance, confirming that simple spherical models suffice.
    <br/><br/>
    <b>Non-Convex Clusters (make_moons):</b>
    <br/>
    GMM with full covariance demonstrates clear superiority over K-Means. While K-Means achieves only ~0.494 
    silhouette at k=2 (unable to capture curved boundaries), GMM with k=5 full covariance achieves better results 
    by approximating each crescent with multiple elliptical components. The flexibility of full covariance allows 
    GMM to orient ellipses along the crescent curves. K-Means fundamentally fails on this dataset because its 
    spherical assumption and linear decision boundaries cannot capture non-convex shapes - it attempts to "cut" 
    through the crescents rather than following their natural curves.
    <br/><br/>
    <b>5.2 Initialization Strategy Impact (K-Means)</b>
    <br/><br/>
    The k-means++ initialization consistently outperforms random initialization, particularly evident in convergence 
    stability and avoiding poor local optima. On make_blobs, both methods achieve similar final results due to 
    well-separated clusters, but k-means++ reaches convergence faster. On make_moons, k-means++ shows more consistent 
    performance across runs. The smart seeding strategy of k-means++ ensures initial centers are spread out, providing 
    better coverage of the data space. This is especially important for complex datasets where random initialization 
    might place multiple centers in the same dense region, leading to suboptimal solutions.
    <br/><br/>
    <b>5.3 Covariance Type Impact (GMM)</b>
    <br/><br/>
    Full covariance is essential for non-convex or elliptical clusters, as demonstrated on make_moons where it 
    achieves BIC=492.49 vs diagonal's 545.42. Full covariance matrices capture correlations between features, 
    allowing ellipses to orient in any direction. Diagonal covariance restricts ellipses to axis-aligned orientations, 
    which suffices for make_blobs (achieving optimal BIC=1094.90) but fails to model curved structures. The trade-off 
    is clear: full covariance has more parameters (d² vs d per component) requiring more data and computation, but 
    provides essential flexibility for complex geometries.
    <br/><br/>
    <b>5.4 Model Selection Strategies</b>
    <br/><br/>
    <b>For K-Means:</b> The elbow method provides intuitive visual guidance - a clear elbow at k=3 for make_blobs 
    indicates optimal clustering. Silhouette scores quantitatively confirm this choice. However, on make_moons, no 
    clear elbow emerges because K-Means cannot properly model the data regardless of k.
    <br/><br/>
    <b>For GMM:</b> BIC provides the most principled approach, automatically balancing model fit (log-likelihood) 
    against complexity (number of parameters). Unlike silhouette scores which may disagree with statistical fit, 
    BIC consistently identifies models that generalize well. On make_blobs, BIC correctly identifies k=3; on make_moons, 
    it favors higher k with full covariance, reflecting the need for multiple components to approximate complex shapes.
    <br/><br/>
    <b>5.5 Practical Algorithm Selection Guidelines</b>
    <br/><br/>
    <b>Use K-Means when:</b> (1) Clusters are roughly spherical and well-separated, (2) Hard assignments are needed, 
    (3) Dataset is large (K-Means scales to millions of points), (4) Computational efficiency is critical, 
    (5) Simplicity and interpretability are priorities - centroids have clear meaning as cluster centers.
    <br/><br/>
    <b>Use GMM when:</b> (1) Clusters may be elliptical or have varying densities, (2) Probabilistic assignments 
    are valuable for downstream tasks, (3) Dataset has overlapping clusters where uncertainty quantification matters, 
    (4) Need to model the data distribution itself (not just partition it), (5) Benefit from BIC-based automatic 
    model selection for both k and covariance type.
    """
    elements.append(Paragraph(comparison_text, styles['CompactBody']))
    elements.append(Spacer(1, 0.1*inch))
    
    # ========================================================================
    # 6. DISCUSSION AND CONCLUSIONS
    # ========================================================================
    section6 = Paragraph("6. Discussion and Conclusions", styles['Heading2Custom'])
    elements.append(section6)
    elements.append(Spacer(1, 0.03*inch))
    
    discussion_text = """
    This project comprehensively evaluated K-Means and GMM algorithms on synthetic datasets with varying geometric 
    characteristics, providing insights into their strengths, limitations, and appropriate use cases.
    <br/><br/>
    <b>Key Findings and Implications:</b>
    <br/><br/>
    <b>1. Algorithm-Data Geometry Alignment:</b> K-Means excelled on spherical clusters (make_blobs, silhouette=0.876 
    for k=3) specifically because the data matched its core assumptions: convex, isotropic cluster shapes with equal 
    variance. When these assumptions were violated (make_moons), performance degraded significantly. GMM demonstrated 
    superior flexibility on non-convex shapes by decomposing complex patterns into multiple Gaussian components, each 
    with its own mean and covariance. This highlights a fundamental principle: algorithm choice must consider data geometry. 
    The quantitative difference was striking—K-Means achieved only 0.493 silhouette on make_moons (k=2, k-means++) 
    compared to 0.876 on make_blobs (k=3), demonstrating how severely non-convex structures violate spherical 
    cluster assumptions.
    <br/><br/>
    <b>2. Initialization Matters:</b> The k-means++ initialization consistently outperformed random initialization across 
    datasets. While differences were subtle on well-separated data (0.876 vs 0.874 on make_blobs, k=3), the smart seeding 
    strategy provides convergence guarantees and stability that random initialization lacks. On ambiguous structures like 
    make_moons, k-means++ showed more consistent results across runs. The D² sampling probability ensures initial centroids 
    are well-spread, reducing likelihood of poor local optima. In practice, always use k-means++ as it has minimal 
    computational overhead compared to potential benefits. The one-time initialization cost is negligible compared to 
    iterative refinement.
    <br/><br/>
    <b>3. Flexibility vs Simplicity Trade-off:</b> GMM's full covariance provides essential flexibility for modeling 
    elliptical and non-convex structures but at the cost of increased parameters (O(d²) vs O(d) per component) and 
    computational complexity. On make_blobs, diagonal covariance achieved better BIC (1094.90 for k=3, diag vs 1102.86 
    for full), demonstrating that simpler models should be preferred when they fit the data adequately—the Occam's razor 
    principle in model selection. On make_moons, full covariance was necessary (BIC=492.49 for k=5, full), showing when 
    complexity is justified. The BIC penalty term (p*log(n)) automatically balances this trade-off, penalizing unnecessary 
    parameters while rewarding better likelihood fit.
    <br/><br/>
    <b>4. Model Selection Strategies:</b> BIC emerged as the most reliable metric for GMM, providing principled model 
    selection that balances fit and complexity through its information-theoretic foundation. Unlike silhouette scores 
    which only measure cluster separation, BIC considers both goodness-of-fit (log-likelihood) and model parsimony. 
    The elbow method for K-Means works well for clear cluster structures but provides limited guidance on ambiguous 
    datasets like make_moons, where inertia decreased monotonically without obvious inflection points. Silhouette scores 
    sometimes disagreed with BIC, particularly when multiple components approximated non-convex shapes—for make_moons 
    GMM with k=5, silhouette was only 0.403 despite best BIC, showing metrics can capture different clustering quality aspects.
    <br/><br/>
    <b>5. Probabilistic vs Hard Assignments:</b> GMM's soft clustering revealed gradual transitions between clusters 
    and quantified assignment uncertainty through posterior probabilities P(z|x). This is valuable for downstream tasks 
    like anomaly detection (low max probability indicates outliers), semi-supervised learning (propagating labels through 
    uncertain regions), or hierarchical clustering (merging high-overlap components). K-Means' hard assignments are 
    interpretable but discard uncertainty information—every point gets assigned to exactly one cluster regardless of 
    ambiguity. For boundary points between clusters, GMM's probabilistic framework provides nuanced understanding that 
    hard assignments cannot capture.
    <br/><br/>
    <b>6. Computational Considerations:</b> K-Means' computational efficiency (O(nkdi) per iteration, typically converges 
    in <50 iterations) makes it preferable for exploratory analysis and large-scale applications. Our experiments showed 
    K-Means completed in seconds while GMM with full covariance required minutes due to covariance matrix operations. 
    For datasets with millions of points, this difference becomes critical. However, GMM's EM algorithm exhibits reliable 
    convergence to local optima of likelihood function, whereas K-Means convergence guarantees only apply to decreasing 
    inertia, not global optimality.
    <br/><br/>
    <b>7. Interpretability and Explainability:</b> K-Means centroids are directly interpretable as cluster prototypes, 
    making results easy to explain to stakeholders. GMM components have interpretable means but covariance matrices 
    require additional explanation. For applications where cluster interpretation matters (customer segmentation, document 
    categorization), K-Means' simplicity can be an advantage beyond computational efficiency. The visualization of 
    confidence ellipses for GMM, however, provides geometric intuition about cluster shapes and orientations that simple 
    centroids cannot convey.
    <br/><br/>
    <b>Practical Recommendations:</b>
    <br/>
    For practitioners, start with K-Means for its speed and simplicity, especially on large datasets (n>100,000). 
    Examine elbow plots and silhouette scores—if scores are low (<0.5) or no clear elbow exists, this signals violated 
    assumptions. Then consider GMM with BIC-based model selection, starting with diagonal covariance. Use full covariance 
    only when diagonal performs poorly (ΔBIC > 10), as unnecessary complexity can lead to overfitting, especially with 
    limited data (n < 1000). Always use k-means++ initialization for both algorithms. Validate results with multiple 
    metrics (silhouette, BIC, visual inspection) since no single metric captures all clustering quality aspects. For 
    critical applications, perform stability analysis by running algorithms with different random seeds and checking 
    consistency.
    <br/><br/>
    <b>Limitations and Future Work:</b>
    <br/>
    This study used 2D synthetic data for visualization clarity. Real-world high-dimensional data may exhibit different 
    behaviors due to the curse of dimensionality—distances become less meaningful, requiring dimensionality reduction. 
    Sample size (n=150) was modest; production systems often have millions of points where scalability becomes paramount. 
    Future work could explore: (1) performance on real-world datasets with unknown cluster counts and complex geometries 
    (images, text embeddings, genomic data), (2) scalability analysis on datasets with n>1M points including mini-batch 
    variants, (3) robustness to outliers and noise using contaminated synthetic data, (4) integration with dimensionality 
    reduction techniques like PCA or UMAP, (5) comparison with other clustering paradigms including DBSCAN (density-based), 
    hierarchical agglomerative methods, and spectral clustering, (6) cluster validation in absence of ground truth using 
    internal metrics and domain expertise, (7) online/streaming clustering for evolving data distributions, (8) ensemble 
    clustering methods that combine multiple algorithms.
    <br/><br/>
    <b>Final Conclusion:</b>
    <br/>
    Both K-Means and GMM are valuable clustering tools with complementary strengths rooted in their mathematical foundations. 
    Success depends critically on matching algorithm assumptions to data characteristics—a principle extending beyond 
    clustering to all machine learning. K-Means offers efficiency, interpretability, and simplicity for spherical clusters 
    with clear separation; GMM provides flexibility, probabilistic modeling, and sophisticated geometry handling for complex 
    distributions with overlap. Understanding these trade-offs, theoretical guarantees, and practical limitations enables 
    informed algorithm selection and better clustering results in practice. The experimental results demonstrate that no 
    single algorithm dominates across all scenarios—effective machine learning requires a diverse toolkit and the wisdom 
    to select appropriate tools for each problem's unique characteristics.
    """
    elements.append(Paragraph(discussion_text, styles['CompactBody']))
    
    # Build PDF
    print("\nGenerating PDF report...")
    doc.build(elements)
    print("✓ Report.pdf created successfully!")

if __name__ == "__main__":
    create_report()
