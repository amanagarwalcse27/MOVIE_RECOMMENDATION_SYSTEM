import streamlit as st
import pickle
import pandas as pd
import requests

# ---------------------------
# Load movies and similarity data
# ---------------------------
movies = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

# OMDb API key
API_KEY = "86bebb3a"

# ---------------------------
# Fetch Poster Function (using OMDb API)
# ---------------------------
def fetch_poster(movie_title):
    url = f"http://www.omdbapi.com/?t={movie_title}&apikey={API_KEY}"
    data = requests.get(url).json()
    if data.get("Response") == "True" and data.get("Poster") != "N/A":
        return data["Poster"]
    else:
        # Fallback image agar poster na mile
        return "https://via.placeholder.com/300x450.png?text=No+Poster"

# ---------------------------
# Recommendation Function
# ---------------------------
def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movie_list = sorted(list(enumerate(distances)),
                        reverse=True, key=lambda x: x[1])[1:6]  # top 5
    
    recommended_movies = []
    recommended_posters = []
    for i in movie_list:
        movie_title = movies.iloc[i[0]].title
        recommended_movies.append(movie_title)
        recommended_posters.append(fetch_poster(movie_title))
    return recommended_movies, recommended_posters

# ---------------------------
# Streamlit UI
# ---------------------------
st.title("🎬 Movie Recommendation System")

# Dropdown for movie selection
selected_movie_name = st.selectbox(
    "Select a movie to get recommendations:",
    movies['title'].values
)

if st.button('Recommend'):
    names, posters = recommend(selected_movie_name)

    # Display recommended movies with posters
    cols = st.columns(5)
    for idx, col in enumerate(cols):
        with col:
            st.text(names[idx])
            st.image(posters[idx])


