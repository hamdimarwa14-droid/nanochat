import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
import io

# Data extraction from the provided text
# Enterprises per region
regions = ['Kébili', 'Gabes', 'Sidi Bouzid', 'Sfax', 'Grand Tunis']
enterprises = [4, 3, 6, 1, 3]

# Budget breakdown
budget_labels = ['Financement', 'Co-financement']
budget_values = [1950000, 33000]

# Youth and enterprise support
support_labels = ['Jeunes Kébili', 'Jeunes Sidi Bouzid', 'Entreprises Kébili', 'Entreprises Sidi Bouzid']
support_values = [50, 50, 15, 15]

# Job placements
job_placements = 83

# Function to create 3D bar chart for enterprises per region
def plot_enterprises_3d():
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    x_pos = np.arange(len(regions))
    y_pos = np.zeros(len(regions))
    z_pos = np.zeros(len(regions))
    dx = np.ones(len(regions)) * 0.5
    dy = np.ones(len(regions)) * 0.5
    dz = enterprises
    ax.bar3d(x_pos, y_pos, z_pos, dx, dy, dz, color='skyblue', zsort='average')
    ax.set_xticks(x_pos)
    ax.set_xticklabels(regions, rotation=45, ha='right')
    ax.set_xlabel('Régions')
    ax.set_ylabel('Y')
    ax.set_zlabel('Nombre d\'Entreprises')
    ax.set_title('Répartition des Entreprises Partenaires par Région (3D)')
    buf = io.BytesIO()
    fig.savefig(buf, format='png', bbox_inches='tight')
    buf.seek(0)
    plt.close(fig)
    return buf

# Function to create 3D bar chart for budget
def plot_budget_3d():
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    x_pos = np.arange(len(budget_labels))
    y_pos = np.zeros(len(budget_labels))
    z_pos = np.zeros(len(budget_labels))
    dx = np.ones(len(budget_labels)) * 0.5
    dy = np.ones(len(budget_labels)) * 0.5
    dz = budget_values
    ax.bar3d(x_pos, y_pos, z_pos, dx, dy, dz, color='lightgreen', zsort='average')
    ax.set_xticks(x_pos)
    ax.set_xticklabels(budget_labels)
    ax.set_xlabel('Type de Financement')
    ax.set_ylabel('Y')
    ax.set_zlabel('Montant (€)')
    ax.set_title('Répartition du Budget du Projet DYNAMO (3D)')
    buf = io.BytesIO()
    fig.savefig(buf, format='png', bbox_inches='tight')
    buf.seek(0)
    plt.close(fig)
    return buf

# Function to create 3D bar chart for support
def plot_support_3d():
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    x_pos = np.arange(len(support_labels))
    y_pos = np.zeros(len(support_labels))
    z_pos = np.zeros(len(support_labels))
    dx = np.ones(len(support_labels)) * 0.5
    dy = np.ones(len(support_labels)) * 0.5
    dz = support_values
    ax.bar3d(x_pos, y_pos, z_pos, dx, dy, dz, color='salmon', zsort='average')
    ax.set_xticks(x_pos)
    ax.set_xticklabels(support_labels, rotation=45, ha='right')
    ax.set_xlabel('Catégorie de Soutien')
    ax.set_ylabel('Y')
    ax.set_zlabel('Nombre')
    ax.set_title('Soutien à l\'Auto-emploi : Jeunes et Entreprises (3D)')
    buf = io.BytesIO()
    fig.savefig(buf, format='png', bbox_inches='tight')
    buf.seek(0)
    plt.close(fig)
    return buf

# Function to create 3D scatter for progress indicators
def plot_progress_3d():
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    # Simulate progress for R1, R2, R3
    results = ['R1', 'R2', 'R3']
    x = [1, 2, 3]  # Result number
    y = [0.8, 0.9, 0.7]  # Progress percentage (estimated)
    z = [job_placements, sum(support_values), len(regions)]  # Metrics
    ax.scatter(x, y, z, c='purple', s=100)
    ax.set_xlabel('Résultat')
    ax.set_ylabel('Progression (%)')
    ax.set_zlabel('Métriques Clés')
    ax.set_xticks(x)
    ax.set_xticklabels(results)
    ax.set_title('Indicateurs de Progression du Projet DYNAMO (3D)')
    buf = io.BytesIO()
    fig.savefig(buf, format='png', bbox_inches='tight')
    buf.seek(0)
    plt.close(fig)
    return buf

# Generate PDF
c = canvas.Canvas('/vercel/sandbox/dynamo_3d_report.pdf', pagesize=letter)

# Page 1: Enterprises
img1 = plot_enterprises_3d()
c.drawImage(ImageReader(img1), 50, 400, width=500, height=300)
c.drawString(50, 380, 'Répartition des Entreprises Partenaires par Région')
c.showPage()

# Page 2: Budget
img2 = plot_budget_3d()
c.drawImage(ImageReader(img2), 50, 400, width=500, height=300)
c.drawString(50, 380, 'Répartition du Budget du Projet DYNAMO')
c.showPage()

# Page 3: Support
img3 = plot_support_3d()
c.drawImage(ImageReader(img3), 50, 400, width=500, height=300)
c.drawString(50, 380, 'Soutien à l\'Auto-emploi : Jeunes et Entreprises')
c.showPage()

# Page 4: Progress
img4 = plot_progress_3d()
c.drawImage(ImageReader(img4), 50, 400, width=500, height=300)
c.drawString(50, 380, 'Indicateurs de Progression du Projet DYNAMO')
c.showPage()

c.save()
print("PDF report generated: dynamo_3d_report.pdf")