# app.py
import streamlit as st
from mood_classifier import classify_mood

# Web app setup
st.set_page_config(page_title="Music Mood Classifier", page_icon="🎵")

# Title and description
st.title("🎵 Music Mood Classifier")
st.write("Paste song lyrics to analyze their emotional mood!")

# Input area
lyrics = st.text_area("Enter song lyrics:", height=200, 
                     placeholder="Type or paste song lyrics here...")

# Analyze button
if st.button("🎭 Analyze Mood", type="primary"):
    if lyrics.strip():
        # Analyze mood
        mood, scores = classify_mood(lyrics)
        
        # Display results
        st.success(f"**Predicted Mood: {mood}**")
        
        # Show scores
        st.write("**Confidence Scores:**")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Happy", scores['Happy'])
        with col2:
            st.metric("Sad", scores['Sad'])
        with col3:
            st.metric("Energetic", scores['Energetic'])
        with col4:
            st.metric("Romantic", scores['Romantic'])
            
    else:
        st.error("Please enter some lyrics to analyze!")