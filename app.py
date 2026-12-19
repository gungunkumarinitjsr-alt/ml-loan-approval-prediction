import pickle
import pandas as pd
import  streamlit as st

# configurations application page
st.set_page_config( 
    page_title="Loan Approval Prediction",
    page_icon="💰",
    layout="wide",
)

# load the model
with open("logistic_regression_model.pkl", "rb") as file:
    model = pickle.load(file)

st.title("Loan Approval Prediction")# its displays the title of the application
st.write("Enter the applicant's details.") # its displays a brief description of what the user needs to do


left_column, right_column = st.columns([3,2]) #its divide page horizontally into two columns with a ratio of 3:2

with left_column:
    st.subheader("Enter Applicant Details") # its displays the subheading of the left column

    col1, col2 = st.columns(2) # its divide left column into two columns

    with col1:
        gender = st.selectbox("Gender", ["Male", "Female"]) # its displays a dropdown menu for selecting gender
        married = st.selectbox("Married", ["Yes", "No"]) # its displays a dropdown menu for selecting marital status
        dependents = st.selectbox("Dependents", ["0", "1", "2", "3+"]) # its displays a dropdown menu for selecting number of dependents
        education = st.selectbox("Education", ["Graduate", "Not Graduate"]) # its displays a dropdown menu for selecting education level
        self_employed = st.selectbox("Self Employed", ["Yes", "No"]) # its displays a dropdown menu for selecting self employment status
        applicant_income = st.number_input("Applicant Income", min_value=0) # its displays a number input for entering applicant income

    with col2:
        coapplicant_income = st.number_input("Coapplicant Income", min_value=0) # its displays a number input for entering coapplicant income
        loan_amount = st.number_input("Loan Amount", min_value=0) # its displays a number input for entering loan amount
        loan_amount_term = st.number_input("Loan Amount Term (in days)", min_value=0) # its displays a number input for entering loan amount term in days
        credit_history = st.selectbox("Credit History", ["Yes", "No"]) # its displays a dropdown menu for selecting credit history
        property_area = st.selectbox("Property Area", ["Urban", "Semiurban", "Rural"]) # its displays a dropdown menu for selecting property area

predict_button = st.button("Predict", type="primary") # its displays a button for making prediction

# create input dataframe 
if predict_button:
    input_data = pd.DataFrame({
        "Gender": [gender],
        "Married": [married],
        "Dependents": [dependents],
        "Education": [education],
        "Self_Employed": [self_employed],
        "ApplicantIncome": [applicant_income],
        "CoapplicantIncome": [coapplicant_income],
        "LoanAmount": [loan_amount],
        "Loan_Amount_Term": [loan_amount_term],
        "Credit_History": [1 if credit_history == "Yes" else 0], # convert Yes/No to 1/0
        "Property_Area": [property_area]
    })

    # make prediction
    prediction = model.predict(input_data)[0] # its makes prediction using the loaded model

    # display result
    if prediction == "Y":
        st.success("The loan is likely to be approved.") # its displays a success message if loan is likely to be approved
    else:
        st.error("The loan is likely to be rejected.") # its displays an error message if loan is likely to be rejected
    