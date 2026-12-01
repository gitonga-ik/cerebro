# Cerebro

**An MRI-Based Brain Tumor Segmentation and Analysis System**

## 1. Overview

Cerebro is a web-based system designed to assist radiologists in the analysis of brain MRI scans through automated brain tumor segmentation.

The system allows users to upload brain MRI scans, which are preprocessed and passed through a deep learning model to identify and segment tumor regions. The resulting segmentation masks are used to calculate relevant tumor measurements, including size, volume and shape.

Cerebro aims to simplify the MRI analysis workflow by reducing the amount of manual work involved in tumor delineation and providing structured visual and quantitative results to support radiological assessment.

## 2. Objectives

The primary objectives of Cerebro are to:

- Automate the segmentation of brain tumors from MRI scans.
- Identify and distinguish enhancing tumor, tumor core and whole tumor regions.
- Calculate quantitative tumor measurements, including volume and spatial dimensions.
- Provide an accessible interface for uploading MRI scans and viewing segmentation results.
- Support the visualization and interpretation of segmentation outputs.
- Evaluate model performance using established medical image segmentation metrics.

## 3. System Architecture

Cerebro is organized into three primary components:

| Component        | Responsibility                                                                                        |
| ---------------- | ----------------------------------------------------------------------------------------------------- |
| Frontend         | Provides the user interface for MRI uploads and visualization of results.                             |
| Backend          | Handles authentication, file management, preprocessing workflows, API requests and report generation. |
| Machine Learning | Performs MRI preprocessing, brain tumor segmentation and inference.                                   |

The system is designed with modularity in mind to allow individual components to be developed, maintained and improved independently.

## 4. Technology Stack

The project currently uses or plans to use the following technologies:

### Backend

- Python
- Django
- Django REST Framework
- PostgreSQL

### Machine Learning

- Python
- PyTorch
- Medical image processing libraries
- BraTS and BraTS-Africa datasets

### Frontend

- To be determined.

### Development and Infrastructure

- Git and GitHub
- uv for Python dependency and environment management
- Google Colab for model training and experimentation

_The technology stack may evolve as development progresses._

## 5. Repository Structure

The repository is organized as follows:

```text
cerebro/
│
├── designs/                 # System design diagrams and visual assets
│
├── backend/                 # Django backend application
│   ├── config/              # Django project configuration
│   ├── apps/                # Django applications
│   ├── manage.py
│   ├── pyproject.toml
│   └── uv.lock
│
├── ml/                      # Machine learning components
│   ├── models/              # Trained model files and configurations
│   ├── preprocessing/       # MRI preprocessing utilities
│   └── inference/           # Model inference functionality
│
├── frontend/                # Frontend application
│
├── docs/                    # Technical and project documentation
│
├── .gitignore
└── README.md
```

## 6. Getting Started

### Prerequisites

Ensure that you have the following installed:

- Python 3.10 or later
- uv
- Git
- PostgreSQL (when using the PostgreSQL development configuration)

### Clone the repository

```bash
git clone <repository-url>
cd cerebro
```

### Set up the backend

Navigate to the backend directory:

```bash
cd backend
```

Install project dependencies:

```bash
uv sync
```

Apply database migrations:

```bash
uv run python manage.py migrate
```

Start the development server:

```bash
uv run python manage.py runserver
```

The Django development server will be available at:

```text
http://127.0.0.1:8000/
```

## 7. Machine Learning Workflow

The intended MRI segmentation workflow consists of the following stages:

1. **MRI Upload:** The user uploads the required brain MRI sequences.
2. **Preprocessing:** Uploaded scans undergo the necessary preprocessing operations, including normalization, resampling and spatial preparation.
3. **Segmentation:** The processed MRI data is passed to the trained deep learning model.
4. **Postprocessing:** Predicted segmentation masks are processed to obtain the relevant tumor regions.
5. **Quantitative Analysis:** Tumor measurements, including volume and spatial dimensions, are calculated.
6. **Visualization and Reporting:** Segmentation results and measurements are presented through the application interface.

## 8. Model Evaluation

Model performance will be evaluated using established segmentation metrics, including:

- Dice Similarity Coefficient (DSC)
- 95th Percentile Hausdorff Distance (HD95)

Evaluation will consider the enhancing tumor (ET), tumor core (TC) and whole tumor (WT) regions.

Computational efficiency will also be considered, including inference time and memory requirements.

## 9. Development Status

<badge color="warning">Under development</badge>

Cerebro is currently under development. Individual system components are being designed and implemented incrementally.

Features, implementation details and documentation will be updated as the project progresses.

## 10. Contributing

This project is being developed as an academic final-year project.

Development contributions should follow the established repository structure and maintain separation between the frontend, backend and machine learning components.

## 11. License

License and distribution information will be added as the project progresses.
