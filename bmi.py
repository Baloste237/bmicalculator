import streamlit as st

st.title("Welcome tO BMI Calculator")

weight=st.number_input("entrer votre poids en Kilogramme")
#height=st.number_input("entrer votre taille")
status= st.radio('selectionne le format pour la taille:',('Cms','m', 'feet'))
try:
    if status =='Cms':
        height=st.number_input('Centimetre')
        bmi=weight/((height/100) **2)
    elif status=='m':
        height=st.number_input('Metre')
        bmi=weight/((height) **2)
    elif status=='feet':
        height=st.number_input('Centimetre')
        bmi=weight/((height/3.28) **2)
except: 
    print('ZEro division error')
if (st.button('Calculate BMI')):
    st.write('your bmi index is {}'.format(round(bmi)))

    if bmi<16:
        st.error("tu es extrememnt mince")
    elif(bmi>=16 and bmi<=18.5):
        st.warning("tu es mince")
    elif(bmi>18.5 and bmi<=25):
        st.success("tu es en santé")
    elif(bmi>25 and bmi<30):
        st.warning("tu es gros")
    elif(bmi>30):
        st.error("tu es extremement gros")