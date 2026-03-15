import streamlit as st
import pickle
import pandas as pd

# Load the processed movie data and similarity matrix
movies_dict= pickle.load(open('movie_dict.pkl','rb'))
similarity = pickle.load(open('similarity.pkl','rb'))

# Recreate the DataFrame from the loaded data for consistency
movies_df = pd.DataFrame(movies_dict)

def recommend(movie):
    movie_index = movies_df[movies_df['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
    
    recommended_movies = []
    for i in movies_list:
        recommended_movies.append(movies_df.iloc[i[0]].title)
    return recommended_movies

st.title('Movie Recommender System')

selected_movie_name = st.selectbox(
    'Select a movie from the dropdown below:',
    movies_df['title'].values)

if st.button('Recommend'):
    recommendations = recommend(selected_movie_name)
    for i in recommendations:
        st.write(i)
