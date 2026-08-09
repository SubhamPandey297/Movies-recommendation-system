from time import sleep, time

import streamlit as st
import pickle
import joblib
import nltk
import pandas as pd
import pickle
import sklearn
import requests

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiJlODhlMzcyZmMyYzMxMjg2ZjgwZjRlOGViZDk0NDI1OCIsIm5iZiI6MTc4NjIwMDk1MC41MjksInN1YiI6IjZhNzc0Mzc2OTM4MTdlMjNkZGNmY2M1MyIsInNjb3BlcyI6WyJhcGlfcmVhZCJdLCJ2ZXJzaW9uIjoxfQ.S4uI73E7vOwQ27sBfN5m_mgV40RVXfV8PzH8ZPeyHwA",
    "accept": "application/json"
}

url = "https://api.themoviedb.org/3/search/movie"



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


name_movies=st.selectbox('enter the movies name',movie_name)

st.write("The Recommended movies are:")

if st.button("Recommend"):
    r=recommend(name_movies)
    cols = st.columns(4)

    for index, movie in enumerate(r):
        params = {
        "query": f'{movie}',
        "include_adult": "false",
        "language": "en-US",
        "page": 1
        }
        response = requests.get(
        url,
        params=params,
        headers=headers,
        timeout=30
        )
        if response.status_code != 200:
            continue
        data = response.json()
        with cols[index % 4]:
            st.image(
                'https://image.tmdb.org/t/p/w500'+ data["results"][0]["poster_path"],
                caption=movie,
                use_container_width=True
            )
        sleep(1)
    

