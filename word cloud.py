# streamlit_app.py

import streamlit as st
import pandas as pd
import feedparser
from sklearn.feature_extraction.text import TfidfVectorizer
from wordcloud import WordCloud
import matplotlib.pyplot as plt

# --- Helper Functions ---
def fetch_reddit_posts(topic, limit=500):
    url = f"https://www.reddit.com/r/all/search.rss?q={topic}&limit={limit}"
    feed = feedparser.parse(url)
    titles = [entry.title for entry in feed.entries]
    return titles if titles else ["No posts found."]

def fetch_twitter_posts(topic, limit=500):
    # Placeholder: Add your Twitter API fetching code here
    st.warning("Twitter API not configured. Add API keys and fetching logic.")
    return [f"Sample tweet about {topic}"] * limit

def fetch_facebook_posts(topic, limit=500):
    # Placeholder: Add your Facebook API fetching code here
    st.warning("Facebook API not configured. Add API keys and fetching logic.")
    return [f"Sample Facebook po]()
