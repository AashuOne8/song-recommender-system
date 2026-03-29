import streamlit as st
import pickle

# Load files
df = pickle.load(open("songs_df.pkl", "rb"))
similarity = pickle.load(open("similarity.pkl", "rb"))
st.markdown("""
<style>
.stApp {
    background-color: pink;
    padding: 15px;
    border-radius: 10px;
    margin-bottom: 10px;
}
</style>
""", unsafe_allow_html=True)
st.sidebar.title("🎧 Controls")

top_n = st.sidebar.slider(
    "Number of recommendations",
    1,
    10,
    5
)
st.title("Song Recommender System")
st.caption("Get similar songs instantly based on your favorite track")

#Taking input and user selects instead of typing
user_input = st.selectbox(
    "🎵 Search and select song",
    df['song_name'].values,
    index=None,
    placeholder="Start typing a song..."
)

if user_input is None:
    st.stop()



def recommend(song,top_n):
    song = song.lower()

    try:
        index = df[df['song_name'].str.lower() == song].index[0]
    except:
        return []

    distances = similarity[index]

    song_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:top_n+1]

    rec = []

    for i, score in song_list:
        rec.append({
            "song": df.iloc[i]['song_name'],
            "artist": df.iloc[i]['artist'],
            "thumbnail": df.iloc[i]['thumbnail']
            if 'thumbnail' in df.columns else None,
        })

    return rec


if st.button("Recommend"):

    if user_input == "":
        st.warning("Please enter a song name.")
        st.stop()

    try:
        idx = df[df['song_name'].str.lower() == user_input.lower()].index[0]

        st.subheader("You searched for:")

        col1, col2 = st.columns([1, 3])

        with col1:
            if "thumbnail" in df.columns:
                st.image(df.iloc[idx]['thumbnail'], width=150)

        with col2:
            st.write("**Song:**", df.iloc[idx]['song_name'])
            st.write("**Artist:**", df.iloc[idx]['artist'])
            
            query = f"{df.iloc[idx]['song_name']} {df.iloc[idx]['artist']}"
            youtube_url = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}"

            st.link_button("▶ Play on YouTube", youtube_url)
            st.markdown("""
<style>
div.stLinkButton > a {
    background-color: #ff0000;
    color: white !important;
    border-radius: 8px;
    padding: 8px 16px;
    text-decoration: none;
    font-weight: bold;
}

div.stLinkButton > a:hover {
    background-color: #cc0000;
    color: white !important;
}
</style>
""", unsafe_allow_html=True)
        st.subheader("You may also like:")

        result = recommend(user_input,top_n)

        for item in result:
            st.markdown('<div class="song-card">', unsafe_allow_html=True)
            col1, col2 = st.columns([1, 3])

            with col1:
                if item['thumbnail']:
                    st.image(item['thumbnail'], width=150)

            with col2:
                st.write("**Song:**", item['song'])
                st.write("**Artist:**", item['artist'])

                query = f"{item['song']} {item['artist']}"
                youtube_url = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}"

                st.link_button("▶ Play on YouTube", youtube_url)
                st.markdown("""
<style>
div.stLinkButton > a {
    background-color: #ff0000;
    color: white !important;
    border-radius: 8px;
    padding: 8px 16px;
    text-decoration: none;
    font-weight: bold;
}

div.stLinkButton > a:hover {
    background-color: #cc0000;
    color: white !important;
}
</style>
""", unsafe_allow_html=True)

    except:
        st.error("Song not found. Please check the spelling and try again.")