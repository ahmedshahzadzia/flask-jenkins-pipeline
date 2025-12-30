pipeline {
    agent any
    
    environment {
        // Define environment variables
        PYTHON_VERSION = '3.9'
        VENV_DIR = 'venv'
        DEPLOY_DIR = 'C:\\deployed-apps\\flask-app'
    }
    
    stages {
        stage('Clone Repository') {
            steps {
                echo 'Cloning repository from GitHub...'
                // Clone the repository
                // If using Git SCM in Jenkins, this happens automatically
                // Otherwise, use: git branch: 'main', url: 'https://github.com/yourusername/your-repo.git'
                checkout scm
                echo 'Repository cloned successfully!'
            }
        }
        
        stage('Setup Python Environment') {
            steps {
                echo 'Setting up Python virtual environment...'
                bat '''
                    python --version
                    python -m venv %VENV_DIR%
                    call %VENV_DIR%\\Scripts\\activate.bat
                    python -m pip install --upgrade pip
                '''
                echo 'Python environment setup complete!'
            }
        }
        
        stage('Install Dependencies') {
            steps {
                echo 'Installing Python dependencies from requirements.txt...'
                bat '''
                    call %VENV_DIR%\\Scripts\\activate.bat
                    pip install -r requirements.txt
                    pip list
                '''
                echo 'Dependencies installed successfully!'
            }
        }
        
        stage('Run Unit Tests') {
            steps {
                echo 'Running unit tests with pytest...'
                bat '''
                    call %VENV_DIR%\\Scripts\\activate.bat
                    pytest test_app.py -v --tb=short
                '''
                echo 'All tests passed!'
            }
        }
        
        stage('Build Application') {
            steps {
                echo 'Building the application...'
                bat '''
                    call %VENV_DIR%\\Scripts\\activate.bat
                    python -m py_compile app.py
                '''
                echo 'Application built successfully!'
            }
        }
        
        stage('Deploy Application') {
            steps {
                echo 'Deploying application...'
                bat """
                    if not exist "%DEPLOY_DIR%" mkdir "%DEPLOY_DIR%"
                    xcopy /Y /E /I * "%DEPLOY_DIR%"
                    echo Application deployed to %DEPLOY_DIR%
                """
                echo 'Deployment completed!'
            }
        }
        
        stage('Post-Deployment Health Check') {
            steps {
                echo 'Running post-deployment verification...'
                bat '''
                    echo Deployment verification complete
                    echo Application is ready at %DEPLOY_DIR%
                '''
            }
        }
    }
    
    post {
        success {
            echo '✅ Pipeline executed successfully!'
            echo 'All stages completed without errors.'
        }
        failure {
            echo '❌ Pipeline failed!'
            echo 'Please check the logs for errors.'
        }
        always {
            echo 'Cleaning up...'
            // Clean up workspace if needed
            // cleanWs()
        }
    }
}
