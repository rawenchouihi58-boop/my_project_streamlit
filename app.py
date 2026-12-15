import streamlit as st 
import pandas as pd
import numpy as np 
#changing the noun of the browser 
st.set_page_config(
    page_title="Ladiesss",
    page_icon="✨",
    layout="wide" #or we can do centered
)
st.title("hello stramlit")
st.header("welcome to your first stramlit app")
st.subheader("this is a subheader")

st.text("this is a simple test element")
st.text_area("description")

st.success("This is a success message!")
st.info("This is an info message.")
st.warning("This is a warning message.")
#st.error("This is an error message.")


#display code 
st.code(""" x = 10 y= 20 print(x + y) """, language='python')
#display 
st.markdown("##this is a markdown text")
st.markdown("**GRAS** this is gras")
st.markdown("this is italic *is a markdown*")
st.markdown(""" 
# Products
- Product 1
- Product 2
- Product 3 """)

#pour ajouter un lien 
st.markdown("[click here](https://www.google.com/?zx=1796155629931) to visit google")
#display text in different colors  
st.markdown("---------")
# diplay text in diff colors 
st.markdown("<p style='color:pink;'>This is a pink text.</p>", unsafe_allow_html=True)
st.markdown("<p style='color:red;'>This is a red text.</p>", unsafe_allow_html=True)

st.write("this is a simple write")
#afficher des images 
st.image("tulip.jpg",caption="**this is a tulip bouquet**",width=300)
# Background of all web site
# st.markdown(
#     """
#     <style>
#     .stApp {
#         background-color: #5B1B2A;
#     }
#     </style>
#     """,
#     unsafe_allow_html=True
# )
col1,col2=st.columns(2)
with col1: 
    st.metric(
    label="Total Sales",
    value="25,000 DT",
    delta="15%"
    )
with col2 : 
    st.metric(
    label="Total Customers",
    value="5000",
    delta="25%"
    )
#afficher dataframe 
st.markdown("## Display DataFrame")
df=pd.DataFrame(np.random.randn(50,3),columns=['A','B','C'])
st.dataframe(df)
st.line_chart(df)
st.metric(label="Average Value of A", value=df['A'].mean(), delta=df['A'].mean() - df['A'].mean())
st.metric(label="Average Value of A",value=round(df['A'].mean(),2))
if st.checkbox("Check this box to see a message"):
    st.write("You checked the box!")
var = st.radio("Choose a batata:", ("male", "Female"))
if var == "male":
    st.info("You selected male.")
else:   
    st.error("You selected female.")
v = st.selectbox("choose a new botato", ["male", "Female"])
if v== "male":
    st.info("You selected male.")
else:
    st.error("You selected female.")

hobby = st.selectbox("Hobbies: ", ['Dancing', 'Reading', 'Sports'])
st.write("Your hobby is: ", hobby)
st.write("------------------------------------------------")
hobbies=st.multiselect("Select your hobbies:", ["Reading", "Traveling", "Cooking", "Sports"])
st.write("Your hobbies are:", hobbies)

# Display the number of selected hobbies
st.write("You selected", len(hobbies), 'hobbies')

#buttons with msgs 
if st.button("click me") : 
    st.write("welcome")

#bch nzidou text 
name=st.text_input("enter your name :")
if st.button("enzel 3al bouton"):
    if name : 
        st.success(f'hello,{name}!')
    else : 
        st.warning("please enter you name ")

st.write("--------------------------------")
# Date input
st.date_input("Your birthday")
# Time input
st.time_input("Meeting time")
# Number input
st.number_input("Pick a number", 0, 10)

st.write("-------------------------")
st.write("# BMI Calculator ")
name = st.text_input("Please enter your name:")
age = st.number_input("Please select your age:", 0, 1111)
#color=st.color_picker("please pick a color")
color=st.selectbox("select your color : ",["white","black","red","pink","green","yellow","blue","marron"])
if st.button("Enter"):
    st.success(f"Hello, {name} you age is {age} years old , and your favorite color is {color}")
else : 
    st.warning(f'please enter your name and your age correctly')
