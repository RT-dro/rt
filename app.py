import streamlit as st 
import pandas as pd 
import numpy as np 
import joblib 




# ================================== 
# Page Configuration 
# ================================== 
st.set_page_config( 
    page_title='Student Performance Predictor', 
    page_icon='🎓', 
    layout='wide' 
) 


# ================================== 
# Load Models 
# ================================== 



score_model = joblib.load(r"C:\Users\RYAN T\Documents\DATASETS & NOTEBOOKS\MODELLING PROJECTS\Student performance project\score_prediction_model.pkl") 
performance_model = joblib.load(r"C:\Users\RYAN T\Documents\DATASETS & NOTEBOOKS\MODELLING PROJECTS\Student performance project\performance_classifier.pkl") 
risk_model = joblib.load(r"C:\Users\RYAN T\Documents\DATASETS & NOTEBOOKS\MODELLING PROJECTS\Student performance project\at_risk_model.pkl") 



# ================================== 
# Sidebar 
# ================================== 


st.sidebar.title('🎓 Student Analytics')

page = st.sidebar.radio( 
    'Navigation', 
    [ 
        'Home', 
        'Predict Exam Score', 
        'Predict Performance Category', 
        'At-Risk Prediction'
    ]
)



# ================================== 
# HOME PAGE 
# ================================== 




if page == 'Home': 

    st.title('🎓 Student Academic Performance System') 
    
    st.markdown("""
    ### Features 
    - Predict Final Exam Score
    - Predict Performance Category 
    - Identify At-Risk Students 
    - Educational Analytics Dashboard 
    """) 
    
    
    
    
    
    st.image( 
        
        "https://images.unsplash.com/photo-1523050854058-8df90110c9f1", 
        use_container_width=True 
    ) 
    




# ================================== 
# COMMON INPUTS 
# ================================== 



def user_inputs(): 
    
    
    col1, col2 = st.columns(2) 
    with col1: 
        age = st.slider('age',15,30,20) 
        
        
        
        study_hours = st.slider( 
            'Study Hours Per Day', 
            0.0,15.0,5.0 
            
        )   
        attendance = st.slider( 
            'Attendance %', 
            0,100,80 

        )
        
        
        
        sleep_hours = st.slider( 
            
            'Sleep Hours', 
            
            0.0,12.0,7.0 
        )
        
        
        
        
        social_media = st.slider( 
            
            
            'Social Media Hours', 
            
            
            0.0,12.0,3.0 
        )
        
        
        
        focus_score = st.slider( 
            
            
            'Focus Score', 
            
            0,100,70 




        
        )
        
        
    with col2: 
        
        stress_level = st.slider( 
            
            
            'Stress Level',
            
            1,10,5 
        )
        
        
        motivation = st.slider( 
            
            
            'Motivation Level', 
            
            
            1,10,7 




        )
        
        
        
        exercise = st.slider( 
            
            
            'Exercise Hours', 
            
            
            0.0,5.0,1.0 




        )
        
        
        
        
        internet = st.slider(
            
            'Internet Quality', 
            
            
            
            1,10,7 



        )
        
        
        
        
        previous_grade = st.slider(
            
            
            'Previous Grade', 
            
            
            0,100,70 



        )
        
        
        
        
        extracurricular = st.slider( 
            
            
            
            'Extracurricular Hours', 
            
            
            
            0.0,10.0,2.0 



        )
        
        
        
        
    data = pd.DataFrame({ 
        
        
        'age':[age], 
        'study_hours_per_day':[study_hours], 
        'attendance_percentage':[attendance], 
        'sleep_hours':[sleep_hours], 
        'social_media_hours':[social_media], 
        'focus_score':[focus_score], 
        'stress_level':[stress_level], 
        'motivation_level':[motivation], 
        'exercise_frequency':[exercise],
        'internet_quality':[internet], 
        'previous_grade':[previous_grade], 
        'extracurricular_hours':[extracurricular] 
        
        
    }) 
    
    return data 




# ================================== 
# SCORE PREDICTION 
# ================================== 

if page == 'Predict Exam Score':
    
    st.title('🎯 Predict Final Exam Score') 
    
    input_df = user_inputs() 
    
    
    st.write('Input Data')
    
    st.dataframe(input_df) 
    
    
    if st.button('Predict Score'): 
        
        
        prediction = score_model.predict(input_df) 
        
        
        st.success( 
            
            
            f'Predicted Final Score: {prediction[0]:.2f}' 
) 



# ================================== 
# PERFORMANCE CATEGORY 
# ================================== 

if page == 'Predict Performance Category': 
    
    
    st.title('📊 Performance Category Prediction') 
    
    
    input_df = user_inputs() 
    
    
    if st.button('Predict Category'): 
        
        
        pred = performance_model.predict(input_df) 
        
        
        st.success( 
            
            
            
            f'Performance Category: {pred[0]}' 
) 


# ================================== 
# RISK PREDICTION 
# ================================== 
if page == 'At-Risk Prediction': 
    
    
    st.title('Student Risk Detection')
    
    input_df = user_inputs() 
    
    if st.button('Check Risk'): 
        
        risk = risk_model.predict(input_df) 
        
        if risk[0] == 1: 
            
            
            st.error(


                'Student is AT RISK'
                
                
            )
            
            
        else: 
            
            st.success( 
                'Student is NOT at risk'

            )