# Flask Jenkins Pipeline Demo

A demonstration of a complete CI/CD pipeline using Jenkins for a Flask web application.

## 📋 Project Overview

This project showcases a Jenkins pipeline that automates the entire software development lifecycle for a Flask REST API application, including:
- Code checkout from GitHub
- Dependency installation
- Automated testing
- Application building
- Deployment simulation

## 🏗️ Project Structure

```
jenkinsaa/
├── app.py              # Flask web application
├── test_app.py         # Unit tests using pytest
├── requirements.txt    # Python dependencies
├── Jenkinsfile        # Jenkins pipeline definition
├── .gitignore         # Git ignore rules
└── README.md          # This file
```

## 🚀 Features

### Flask Application
- **Home Route** (`/`): Welcome message with version info
- **Health Check** (`/health`): Service health status
- **Task API** (`/api/tasks`): RESTful API for task management
  - GET all tasks
  - GET specific task by ID
  - POST create new task

### Jenkins Pipeline Stages

1. **Clone Repository**: Pull latest code from GitHub
2. **Setup Python Environment**: Create virtual environment
3. **Install Dependencies**: Install packages from requirements.txt
4. **Run Unit Tests**: Execute pytest test suite
5. **Build Application**: Compile Python code
6. **Deploy Application**: Copy files to deployment directory
7. **Post-Deployment Health Check**: Verify deployment success

## 🛠️ Setup Instructions

### Prerequisites
- Jenkins installed and running on http://localhost:8080
- Python 3.9+ installed on the Jenkins server
- Git installed and configured

### Jenkins Configuration

#### Step 1: Install Required Plugins
1. Go to Jenkins Dashboard → Manage Jenkins → Manage Plugins
2. Install these plugins:
   - **Git Plugin**
   - **GitHub Plugin**
   - **Pipeline Plugin**
   - **Credentials Plugin**

#### Step 2: Create GitHub Repository
1. Create a new repository on GitHub
2. Push this project to the repository:
```bash
cd c:\Users\ahmds\OneDrive\Documents\jenkinsaa
git init
git add .
git commit -m "Initial commit: Flask Jenkins pipeline"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git push -u origin main
```

#### Step 3: Configure Jenkins Credentials (if using private repo)
1. Go to Jenkins Dashboard → Manage Jenkins → Manage Credentials
2. Add GitHub credentials:
   - Kind: Username with password
   - Username: Your GitHub username
   - Password: GitHub personal access token
   - ID: github-credentials

#### Step 4: Create Jenkins Pipeline Job
1. Go to Jenkins Dashboard → New Item
2. Enter name: `flask-app-pipeline`
3. Select: **Pipeline**
4. Click OK

#### Step 5: Configure Pipeline
1. In the job configuration:
   - **Description**: "Flask application CI/CD pipeline"
   
2. **Build Triggers**:
   - ✅ Check "GitHub hook trigger for GITScm polling" (for automatic builds on push)
   - Or check "Poll SCM" with schedule: `H/5 * * * *` (polls every 5 minutes)

3. **Pipeline Section**:
   - **Definition**: Pipeline script from SCM
   - **SCM**: Git
   - **Repository URL**: `https://github.com/YOUR_USERNAME/YOUR_REPO.git`
   - **Credentials**: Select your GitHub credentials (if private repo)
   - **Branch**: `*/main`
   - **Script Path**: `Jenkinsfile`

4. Click **Save**

#### Step 6: Configure GitHub Webhook (Optional - for automatic triggers)
1. Go to your GitHub repository → Settings → Webhooks
2. Click "Add webhook"
3. **Payload URL**: `http://YOUR_JENKINS_URL:8080/github-webhook/`
4. **Content type**: application/json
5. **Events**: Just the push event
6. Click "Add webhook"

## 🧪 Running the Pipeline

### Manual Build
1. Go to the pipeline job
2. Click "Build Now"
3. Monitor the build progress in the console output

### Automatic Build
- Push changes to GitHub
- Jenkins will automatically trigger the pipeline

## 📊 Testing Locally

### Install Dependencies
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### Run the Application
```bash
python app.py
```
Visit: http://localhost:5000

### Run Tests
```bash
pytest test_app.py -v
```

## 📁 Deployment Directory

The application deploys to: `C:\deployed-apps\flask-app`

You can modify this in the Jenkinsfile:
```groovy
environment {
    DEPLOY_DIR = 'C:\\deployed-apps\\flask-app'
}
```

## 🔧 Customization

### Modify Deployment
Edit the **Deploy Application** stage in [Jenkinsfile](Jenkinsfile) to:
- Deploy to a different directory
- Copy only specific files
- Deploy to a remote server
- Restart a Windows service
- Deploy to a container

Example - Deploy to a Windows Service:
```groovy
stage('Deploy Application') {
    steps {
        bat '''
            net stop FlaskAppService
            xcopy /Y /E /I * C:\\Services\\FlaskApp
            net start FlaskAppService
        '''
    }
}
```

### Add More Tests
Add additional test files in the project and update the test stage:
```groovy
stage('Run Unit Tests') {
    steps {
        bat '''
            call %VENV_DIR%\\Scripts\\activate.bat
            pytest tests/ -v --tb=short --cov=app
        '''
    }
}
```

## 📝 Pipeline Environment Variables

| Variable | Description | Default Value |
|----------|-------------|---------------|
| `PYTHON_VERSION` | Python version to use | 3.9 |
| `VENV_DIR` | Virtual environment directory | venv |
| `DEPLOY_DIR` | Deployment target directory | C:\\deployed-apps\\flask-app |

## 🐛 Troubleshooting

### Python not found
- Ensure Python is in the system PATH
- Or specify full path: `C:\\Python39\\python.exe`

### Permission denied during deployment
- Run Jenkins service with appropriate permissions
- Or modify deployment directory permissions

### Tests failing
- Check Python version compatibility
- Verify all dependencies are installed
- Review test output in Jenkins console

### GitHub connection issues
- Verify GitHub credentials in Jenkins
- Check network/firewall settings
- Ensure webhook URL is accessible

## 📚 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Welcome message |
| GET | `/health` | Health check |
| GET | `/api/tasks` | Get all tasks |
| GET | `/api/tasks/<id>` | Get task by ID |
| POST | `/api/tasks` | Create new task |

### Example API Usage

```bash
# Get all tasks
curl http://localhost:5000/api/tasks

# Create a new task
curl -X POST http://localhost:5000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"title":"Deploy to production","completed":false}'
```

## 🎯 Next Steps

- Add code quality checks (pylint, flake8)
- Integrate SonarQube for code analysis
- Add Docker containerization
- Deploy to cloud (AWS, Azure, GCP)
- Add notification (email, Slack)
- Implement blue-green deployment
- Add integration tests
- Set up monitoring and logging

## 📄 License

This is a demonstration project for educational purposes.

## 👨‍💻 Author

Created as a Jenkins CI/CD pipeline demonstration.

---

**Jenkins Dashboard**: http://localhost:8080

Happy Building! 🚀
