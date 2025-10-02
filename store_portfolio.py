# 1. Import necessary libraries
import chromadb

# 2. Define your project data here

projects_data = [
    # --- Data Analysis & Visualization ---
    {
        "name": "Customer Churn Prediction Model",
        "description": "Built a machine learning model to predict customer churn for a subscription service. The model achieved 88% accuracy, allowing the marketing team to target at-risk customers with retention campaigns.",
        "tech": "Python, Scikit-learn, Pandas, Matplotlib, Jupyter Notebook"
    },
    {
        "name": "Interactive Sales Dashboard",
        "description": "Developed a real-time sales dashboard using Tableau, connecting to a live SQL database. The dashboard visualized key performance indicators (KPIs) and helped management identify top-performing regions, leading to a 15% increase in targeted marketing ROI.",
        "tech": "Tableau, SQL, Data Warehousing, ETL"
    },
    {
        "name": "Geospatial Analysis of Urban Development",
        "description": "Utilized Python libraries like Geopandas and Folium to analyze and visualize urban growth patterns in a major city over 20 years. The resulting interactive map was used by city planners.",
        "tech": "Python, Geopandas, Folium, Streamlit, Jupyter"
    },
    
    # --- Web Development & Backend ---
    {
        "name": "RESTful API for a Mobile App",
        "description": "Designed and developed a secure and scalable RESTful API for a social media mobile app using FastAPI. The API handled user authentication, post creation, and real-time notifications for over 10,000 users.",
        "tech": "Python, FastAPI, PostgreSQL, Docker, JWT Authentication"
    },
    {
        "name": "E-commerce Website with Django",
        "description": "Built a full-featured e-commerce platform from scratch using Django. The site included product catalogs, a shopping cart, and payment gateway integration with Stripe. Managed the entire project lifecycle.",
        "tech": "Python, Django, HTML, CSS, JavaScript, Stripe API"
    },
    {
        "name": "URL Shortener Microservice",
        "description": "Created a high-performance URL shortener service, similar to Bitly. The service was built using Flask and Redis for fast lookups, capable of handling thousands of requests per minute.",
        "tech": "Python, Flask, Redis, Docker, REST APIs"
    },

    # --- AI & Machine Learning ---
    {
        "name": "Sentiment Analysis API",
        "description": "Developed a text sentiment analysis tool and exposed it as a REST API. The model could classify text as positive, negative, or neutral and was containerized using Docker for easy deployment.",
        "tech": "Python, NLTK, TextBlob, Flask, Docker"
    },
    {
        "name": "Image Recognition for Retail Inventory",
        "description": "Trained a convolutional neural network (CNN) with TensorFlow to identify and count products on retail shelves from images. This automated a previously manual inventory-checking process, reducing errors by 95%.",
        "tech": "Python, TensorFlow, Keras, OpenCV, Computer Vision"
    },
    {
        "name": "Movie Recommendation Engine",
        "description": "Built a collaborative filtering recommendation system using the MovieLens dataset. The engine could predict user ratings for unseen movies and suggest personalized recommendations.",
        "tech": "Python, Pandas, Surprise, Scikit-learn, Collaborative Filtering"
    },

    # --- Automation & Scripting ---
    {
        "name": "Web Scraping Bot for Price Monitoring",
        "description": "Created an automated web scraping bot using Scrapy and BeautifulSoup to monitor competitor prices on e-commerce websites. The collected data was saved to a CSV file and emailed daily.",
        "tech": "Python, Scrapy, BeautifulSoup, Pandas"
    },
    {
        "name": "Automated Report Generation",
        "description": "Wrote a Python script to automate the generation of weekly business reports. The script pulled data from multiple sources (Excel, SQL), performed calculations, and generated a formatted PDF report.",
        "tech": "Python, Pandas, Openpyxl, ReportLab, SQL"
    },
    {
        "name": "File Organizer Script",
        "description": "Developed a command-line tool that automatically organizes files in a directory (e.g., Downloads folder) into subfolders based on their file type (images, documents, etc.).",
        "tech": "Python, OS module, shutil"
    },
    
    # --- Cloud & DevOps ---
    {
        "name": "CI/CD Pipeline for a Web App",
        "description": "Implemented a complete Continuous Integration/Continuous Deployment (CI/CD) pipeline using GitHub Actions. The pipeline automatically tests, builds a Docker image, and deploys a web application to AWS Elastic Beanstalk on every push to the main branch.",
        "tech": "GitHub Actions, Docker, AWS, YAML, Pytest"
    },
    {
        "name": "Serverless Function for Data Processing",
        "description": "Wrote an AWS Lambda function in Python that triggers automatically whenever a new file is uploaded to an S3 bucket. The function processes the file, extracts key information, and stores it in a DynamoDB table.",
        "tech": "AWS Lambda, Amazon S3, DynamoDB, Python, Boto3"
    },
    {
        "name": "Infrastructure as Code (IaC) with Terraform",
        "description": "Defined and provisioned a complete cloud infrastructure (VPC, subnets, EC2 instances, security groups) on AWS using Terraform. This allowed for repeatable and version-controlled environment setup.",
        "tech": "Terraform, AWS, HCL, Infrastructure as Code"
    }
]

# 3. Set up the ChromaDB client
# This will create a folder named "db" where your data will be saved.
client = chromadb.PersistentClient(path="db")

# We are creating a collection named "portfolio_collection" (like a section in a library).
# `get_or_create_collection` means: use it if it exists, or create a new one.
collection = client.get_or_create_collection(name="portfolio_collection")

# 4. Prepare and store the projects in ChromaDB
# We will create a unique ID and a document (text) for each project.
project_documents = []
project_ids = []

for i, project in enumerate(projects_data):
    # In the document, we are combining all project information into a single string.
    document = f"Project Name: {project['name']}. Description: {project['description']}. Technologies Used: {project['tech']}."
    project_documents.append(document)
    
    # We are giving each project a simple ID, like project_1, project_2, etc.
    project_ids.append(f"project_{i+1}")

# Now, we add all the documents and IDs to the collection.
# Note: ChromaDB will automatically create the embeddings (vectors) for these documents.
collection.add(
    documents=project_documents,
    ids=project_ids
)

# 5. Print a confirmation message
print("Success! Your projects have been saved to the ChromaDB collection.")