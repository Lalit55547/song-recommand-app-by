import pandas as pd
import streamlit as st

# पेज की सेटिंग
st.set_page_config(page_title='Rolling Stones Song Recommender', page_icon='🎵')

st.title('🎵 Rolling Stones Song Cohort & Recommender')
st.write(
    'Machine Learning (K-Means Clustering) द्वारा बनाए गए म्यूज़िकल मूड के आधार पर गाने खोजें।'
)


# डेटा लोड करें
@st.cache_data
def load_data():
  return pd.read_csv('my_song_cohorts.csv')



df = load_data()

# साइडबार में मोड चुनें
option = st.sidebar.radio(
    'आप कैसे गाने खोजना चाहते हैं?',
    ('मूड (Cohort) के हिसाब से', 'पसंदीदा गाने से मिलते-जुलते गाने'),
)

if option == 'मूड (Cohort) के हिसाब से':
  st.subheader('🎧 अपना मूड चुनें')
  selected_mood = st.selectbox('मूड सेलेक्ट करें:', df['cohort_name'].unique())

  # उस मूड के टॉप 10 पॉपुलर गाने दिखाएं
  mood_songs = df[df['cohort_name'] == selected_mood].sort_values(
      by='popularity', ascending=False
  )
  st.write(
      f'**{selected_mood}** कैटेगरी में कुल **{len(mood_songs)}** गाने हैं। यहाँ टॉप 10 गाने हैं:'
  )
  st.dataframe(
      mood_songs[['name', 'album', 'popularity', 'tempo', 'energy']].head(10),
      use_container_width=True,
  )

else:
  st.subheader('🎸 गाने के आधार पर सुझाव (Recommendations)')
  selected_song = st.selectbox('कोई एक गाना चुनें:', df['name'].unique())

  # चुने गए गाने का क्लस्टर पता करें
  song_info = df[df['name'] == selected_song].iloc[0]
  song_cohort = song_info['cohort_name']

  st.info(
      f"यह गाना **'{song_cohort}'** मूड में आता है। इसी वाइब के 5 अन्य बेहतरीन गाने:"
  )

  # उसी क्लस्टर के दूसरे पॉपुलर गाने सुझाएं
  recommendations = (
      df[(df['cohort_name'] == song_cohort) & (df['name'] != selected_song)]
      .sort_values(by='popularity', ascending=False)
      .head(5)
  )
  st.dataframe(
      recommendations[['name', 'album', 'popularity', 'vibe_score']],
      use_container_width=True,
  )
