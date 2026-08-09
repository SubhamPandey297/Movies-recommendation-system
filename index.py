from time import sleep, time

import streamlit as st
import pickle
import joblib
import nltk
import pandas as pd
import sklearn
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiJlODhlMzcyZmMyYzMxMjg2ZjgwZjRlOGViZDk0NDI1OCIsIm5iZiI6MTc4NjIwMDk1MC41MjksInN1YiI6IjZhNzc0Mzc2OTM4MTdlMjNkZGNmY2M1MyIsInNjb3BlcyI6WyJhcGlfcmVhZCJdLCJ2ZXJzaW9uIjoxfQ.S4uI73E7vOwQ27sBfN5m_mgV40RVXfV8PzH8ZPeyHwA",
    "accept": "application/json"
}

url = "https://api.themoviedb.org/3/search/movie"


def create_retry_session(total_retries=3, backoff_factor=0.5, status_forcelist=(429, 500, 502, 503, 504)):
    retry = Retry(
        total=total_retries,
        read=total_retries,
        connect=total_retries,
        backoff_factor=backoff_factor,
        status_forcelist=status_forcelist,
        allowed_methods=frozenset(["GET"]),
    )
    adapter = HTTPAdapter(max_retries=retry)
    session = requests.Session()
    session.mount("https://", adapter)
    session.mount("http://", adapter)
    return session

session = create_retry_session()

st.title("Movie recommendations system")
with open("movies.pickle",'rb') as m:
    movies=pickle.load(m) 

similarity = joblib.load("simlarity.joblib")


movie_name = movies['title'].values

def recommend(name_movies):
    movie_index=movies[movies['title']==name_movies].index[0]
    recommedatons=similarity[movie_index]
    movie_list = sorted(enumerate(recommedatons),reverse=True,key=lambda X:X[1])[1:10]
    recommended_movies = []
    for i in movie_list:
        recommended_movies.append(movies.iloc[i[0]].title)

    return recommended_movies

def limit_words(text, limit=20):
    if not text:
        return "Overview not available."

    words = text.split()

    if len(words) <= limit:
        return text

    return " ".join(words[:limit]) + "..."  


name_movies=st.selectbox('enter the movies name',movie_name)

st.write("The Recommended movies are:")

if st.button("Recommend"):
    r = recommend(name_movies)
    cols = st.columns(4)

    for index, movie in enumerate(r):
        params = {
            "query": movie,
            "include_adult": "false",
            "language": "en-US",
            "page": 1
        }

        try:
            response = session.get(
                url,
                params=params,
                headers=headers,
                timeout=30
            )
            response.raise_for_status()
            data = response.json()

            if not data.get("results"):
                raise ValueError("No TMDB results returned")

            poster_path = data["results"][0].get("poster_path")
            poster_overview = data["results"][0].get("overview")
            movie_name = data["results"][0].get("original_title")
            if not poster_path:
                raise ValueError("Poster not available")

            with cols[index % 4]:
                st.image(
                    f'https://image.tmdb.org/t/p/w500{poster_path}',
                    use_container_width=True
                )
                with st.container(height=200):
                    st.badge(f'Movie : {movie_name}',color="blue")
                    st.write(f'Year : {data["results"][0].get("release_date")}')
                    st.write(f'IMDB : {data["results"][0].get("vote_average")}')
                    st.markdown(f'Details : {poster_overview}')
        except requests.exceptions.RequestException as err:
            with cols[index % 4]:
                st.error(f"Network error for {movie}: {err}")
        except ValueError as err:
            with cols[index % 4]:
                st.warning(f"{movie}: {err}")
        st.toast("Hooray!", icon="🎉")
        # st.snow()
        # st.balloons()
        sleep(1)





