import streamlit as st

st.set_page_config(page_title='Simple Streamlit App', page_icon=':rocket:', layout='centered')

st.title('Simple Streamlit App')
st.write('This is a basic Streamlit demo that shows interactive widgets and output.')

name = st.text_input('Enter your name', '')
color = st.selectbox('Choose your favorite color', ['Red', 'Green', 'Blue', 'Yellow'])
age = st.slider('Your age', 0, 100, 25)

if st.button('Say hello'):
    greeting = f'Hello {name or "there"}!'
    st.success(f'{greeting} You are {age} years old and like {color.lower()}.')

st.markdown('---')
st.write('Use the controls above to update the message.')
