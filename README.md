# Movies-recommendation-system
🎬 An interactive Movie Recommendation System built with Python, Streamlit, and Machine Learning. It recommends movies based on user selection and integrates the TMDB API to dynamically fetch movie posters, ratings, release dates, and overviews, displayed in a clean, responsive 4-column interface.


# Movie Recommender UI

A simple Streamlit app that recommends movies based on precomputed similarity between titles. The UI loads a saved movie dataset and similarity matrix, lets you choose a movie from the list, and displays recommended titles with poster images fetched from TMDB.

## What is included

- `index.py` - main Streamlit application
- `movies.pickle` - saved movie dataset used for recommendations
- `simlarity.joblib` - precomputed similarity matrix used to find related movies
- `org.py` - alternate script with the same recommendation logic

## Requirements

The app depends on:

- Python 3.8+ (recommended)
- `streamlit`
- `requests`
- `joblib`
- `pandas`
- `nltk`
- `scikit-learn`

If you are using the existing virtual environment, install packages with:

```bash
cd "d:\resources\Traning folder\NLP"
.\.venv\Scripts\pip install streamlit requests joblib pandas nltk scikit-learn
```

## How to run

From the `Movie Recommender UI` folder, start the app with:

```bash
cd "d:\resources\Traning folder\NLP\Movie Recommender UI"
.\.venv\Scripts\python -m streamlit run index.py
```

Then open the local URL shown in the terminal (usually `http://localhost:8501`).

## How it works

1. The app loads the stored movie list from `movies.pickle`.
2. It loads the similarity data from `simlarity.joblib`.
3. You choose a movie from the dropdown.
4. When you click `Recommend`, the app finds the most similar titles.
5. It fetches poster images from TMDB and displays them in the UI.

## Notes and troubleshooting

- The app uses the TMDB search API to load poster images.
- If the network is blocked or the TMDB connection fails, the app may show errors or skip posters.
- If you get repeated connection errors, try:
  - verifying your internet connection
  - checking if TMDB is reachable from your network
  - ensuring the authorization token is still valid

## Optional improvements

- add a local fallback poster image when TMDB fails
- cache API results to reduce repeated external requests
- move API key/token handling into environment variables
- add better error messages for missing poster data

## Disclaimer

This project is a demonstration of a simple movie recommendation interface. It is not intended for production use without additional error handling, security, and API key management.
