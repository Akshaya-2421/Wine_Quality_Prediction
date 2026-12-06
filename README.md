# 🍷 VINO – Wine Quality Prediction

## 1. Project Introduction

VINO – Wine Quality Prediction is a Machine Learning web application developed using Python and Flask.

The main objective of this project is to predict the quality of wine based on its chemical properties.

Users can enter different wine details, such as acidity, sugar, alcohol, density, and other chemical values. After entering all the details and clicking the **Predict Wine Quality** button, the application uses a trained Machine Learning model to predict the wine quality.

The project provides a simple and attractive dashboard that makes it easy for users to enter details and view the prediction.

## 2. Project Objectives

- To predict wine quality using Machine Learning.
- To understand the relationship between wine's chemical properties and its quality.
- To develop a user-friendly web application using Flask.
- To connect a trained Machine Learning model with a web dashboard.
- To display prediction results based on user inputs.

## 3. Technologies Used

The following technologies and tools are used in this project.

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Machine Learning | Wine quality prediction |
| Flask | Web application development |
| Pandas | Creating and handling input data |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning model support |
| HTML | Creating the dashboard structure |
| CSS | Dashboard design and styling |
| Pickle | Loading the trained ML model |
| Gunicorn | Running the application during deployment |
| Render | Web application hosting |
| GitHub | Project source code management |

## 4. Project Files and Folder Structure

The project contains the following files:

```text
VINO-Wine-Quality-Prediction/
│
├── app.py
│
├── Wine_Quality.pkl
│
├── requirements.txt
│
├── Procfile
│
├── templates/
│   └── index.html
│
├── static/
│   └── vino_dashboard.webp
│
└── README.md
```

### Explanation of Each File

**1. app.py**

This is the main Python file of the project.

It is responsible for:
- Importing the required libraries.
- Creating the Flask application.
- Loading the trained Machine Learning model.
- Receiving input values from the dashboard.
- Converting the input values into a Pandas DataFrame.
- Predicting wine quality using the trained model.
- Displaying the prediction result on the dashboard.

**2. Wine_Quality.pkl**

This file contains the trained Machine Learning model.

The model is loaded using the Pickle library and is used to predict wine quality based on the 11 input values.

**3. requirements.txt**

This file contains the Python libraries required to run the project.

It helps install the necessary dependencies during local setup and deployment.

**4. Procfile**

This file tells the hosting platform how to start the Flask application.

The project uses Gunicorn to run the application.

**5. templates/index.html**

This file contains the HTML and CSS code for the VINO dashboard.

It includes:
- Wine input fields.
- Dashboard background image.
- Predict Wine Quality button.
- Prediction result display.
- Error message display.

**6. static/vino_dashboard.webp**

This file contains the background dashboard image used in the project.

It gives the application its VINO wine-themed appearance.

**7. README.md**

This file provides complete information about the project, technologies, installation steps, and usage instructions.

## 5. Input Features

The application accepts 11 input values to predict wine quality.

| S.No | Input Feature | Description |
|---|---|---|
| 1 | Fixed Acidity | Measures the fixed acids present in wine |
| 2 | Volatile Acidity | Measures volatile acids present in wine |
| 3 | Citric Acid | Measures the amount of citric acid |
| 4 | Residual Sugar | Measures the remaining sugar in wine |
| 5 | Chlorides | Measures the salt content |
| 6 | Free Sulfur Dioxide | Measures free sulfur dioxide |
| 7 | Total Sulfur Dioxide | Measures total sulfur dioxide |
| 8 | Density | Measures the density of wine |
| 9 | pH | Measures the acidity or alkalinity |
| 10 | Sulphates | Measures the sulphate content |
| 11 | Alcohol | Measures the alcohol percentage |

All 11 values must be entered before clicking the prediction button.

## 6. Working Process of the Project

The project works through the following steps:

**Step 1: Open the Application**

The user opens the VINO Wine Quality Prediction dashboard in a web browser.

**Step 2: Enter Wine Details**

The user enters all 11 chemical properties into the available input fields.

**Step 3: Submit the Details**

The user clicks the Predict Wine Quality button.

**Step 4: Send Data to Flask**

The HTML form sends the entered values to the Flask application through a POST request.

**Step 5: Process the Input Values**

The Flask application receives the values and converts them into numerical values using Python.

**Step 6: Create a DataFrame**

Pandas converts the input values into a DataFrame with the correct feature names and order.

**Step 7: Machine Learning Prediction**

The trained Machine Learning model predicts the wine quality using:

`model.predict(input_data)`

**Step 8: Display the Result**

The predicted result is sent back to the HTML page and displayed in the Your Prediction section.

### Project Workflow

```text
       User
        |
        v
  VINO Dashboard
        |
        v
 Enter 11 Wine Details
        |
        v
  Predict Button
        |
        v
   Flask Application
        |
        v
  Process Input Values
        |
        v
   Pandas DataFrame
        |
        v
 Trained ML Model
        |
        v
 Wine Quality Prediction
        |
        v
 Display Prediction Result
```

## 7. How to Run the Project on Your Local Computer

Follow these steps to run the project.

### Step 1: Install Python

Download and install Python on your computer.

Website: https://www.python.org/

### Step 2: Download the Project

Download the project from GitHub or clone the repository.

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Replace the URL with your actual GitHub repository URL.

### Step 3: Open the Project

Open the downloaded project folder in PyCharm or VS Code.

### Step 4: Install Required Libraries

Open the terminal inside the project folder.

Run:

```bash
pip install -r requirements.txt
```

This command installs the required Python libraries.

### Step 5: Check the Project Structure

Make sure the files are placed correctly:

- Python file: `app.py`
- Model file: `Wine_Quality.pkl`
- HTML file: `templates/index.html`
- Dashboard image: `static/vino_dashboard.webp`
- Requirements file: `requirements.txt`
- Procfile: `Procfile`

### Step 6: Run the Flask Application

Open the terminal and execute:

```bash
python app.py
```

### Step 7: Open the Dashboard

After running the Python file, open the following URL in your browser:

```text
http://127.0.0.1:5000/
```

The VINO dashboard will appear.

### Step 8: Predict Wine Quality

1. Enter all 11 wine details.
2. Click the Predict Wine Quality button.
3. Wait for the model to process the inputs.
4. View the predicted wine quality value in the prediction section.

## 8. How to Deploy the Project Using Render

The project can also be deployed online using Render.

Follow these steps:

1. Create an account on GitHub.
2. Upload all project files to a GitHub repository.
3. Make sure the Procfile is available in the main project directory.
4. Make sure requirements.txt contains all required dependencies.
5. Visit https://render.com/
6. Sign in to your Render account.
7. Click New and select Web Service.
8. Connect your GitHub repository.
9. Select the Python environment.
10. Enter the following build command:

```bash
pip install -r requirements.txt
```

11. Enter the following start command:

```bash
gunicorn app:app
```

12. Click Deploy Web Service.
13. Wait until the deployment is completed.
14. Open the generated website URL to access your application.

**Important:** Save `requirements.txt` in UTF-8 text format before uploading it to GitHub. Also ensure that the Procfile contains:

```text
web: gunicorn app:app
```

## 9. Expected Output

After successfully entering all 11 wine details and clicking the prediction button, the application displays the predicted wine quality value.

The output is displayed in the dashboard under the **YOUR PREDICTION** section.

If the user enters invalid numerical values, the application displays an error message.

## 10. Advantages of the Project

- Simple and user-friendly interface.
- Easy input of wine chemical properties.
- Automated wine quality prediction.
- Integration of Machine Learning with Flask.
- Attractive and responsive dashboard design.
- Can be accessed through a web browser.
- Can be deployed online using Render.

## 11. Future Enhancements

- Improve prediction accuracy by experimenting with different Machine Learning algorithms.
- Add graphical representations of wine properties.
- Display detailed wine quality analysis.
- Add prediction history.
- Improve dashboard responsiveness for mobile devices.
- Provide additional information about wine chemical properties.

## 12. Conclusion

The VINO – Wine Quality Prediction project demonstrates how Machine Learning can be integrated with a Flask web application to predict wine quality.

By entering 11 different chemical properties, users can obtain a predicted wine quality value through a simple and attractive dashboard.

This project helped in understanding Python programming, Machine Learning model integration, Flask application development, HTML, CSS, and web deployment.

---

**Project Name:** VINO – Wine Quality Prediction

**Project Type:** Machine Learning Web Application

**Programming Language:** Python

**Framework:** Flask

**Deployment Platform:** Render

**Repository:** GitHub
