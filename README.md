# Classification of UPM Final Degree Projects using Text Mining and Machine Learning

Bachelor's Thesis developed at Universidad Politécnica de Madrid (UPM) focused on the automatic classification of Final Degree Projects (TFGs) from the UPM Digital Archive (AD-UPM) using Natural Language Processing and Machine Learning techniques.

The project implements a complete data pipeline including:

- Web scraping of academic repositories
- Metadata extraction
- Text preprocessing and normalization
- Feature engineering with TF-IDF
- Supervised classification
- Unsupervised clustering
- Performance evaluation and visualization

## Project Objective

The main objective of this project is to automatically infer the academic department associated with a Final Degree Project using only textual information extracted from its metadata and abstract.

The project explores how text mining and machine learning techniques can improve the organization and accessibility of academic repositories.

## Main Features

- Automated extraction of TFG metadata from AD-UPM
- Text preprocessing pipeline for Spanish documents
- Tokenization and stemming using NLTK
- TF-IDF vectorization
- Department classification using:
  - k-Nearest Neighbors (k-NN)
  - Random Forest
- Clustering using:
  - K-Means
  - Agglomerative Clustering
- Generation of confusion matrices and performance graphs
- Comparative evaluation of supervised and unsupervised models

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- NLTK
- Matplotlib
- BeautifulSoup
- Requests

## Repository Structure

```txt
.
├── scraping/         # Web scraping scripts
├── preprocessing/    # Data cleaning and preprocessing
├── models/           # Classification and clustering models
├── visualization/    # Graph generation
├── data/             # Processed datasets
├── docs/             # Thesis document
└── README.md