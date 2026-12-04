pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main', url: 'https://github.com/ВАШ_ЛОГІН/ВАШ_РЕПО.git'
            }
        }
        stage('Install Dependencies') {
            steps {
                sh 'python3 -m venv .venv'
                sh '. .venv/bin/activate && pip install -r requirements.txt'
            }
        }
        stage('Code Style (flake8)') {
            steps {
                sh '. .venv/bin/activate && flake8'
            }
        }
        stage('Run UI Tests') {
            steps {
                script {
                    catchError(buildResult: 'UNSTABLE', stageResult: 'FAILURE') {
                        sh '. .venv/bin/activate && pytest'
                    }
                }
            }
        }
    }

    post {
        always {
            allure includeProperties: false, jdk: '', results: [[path: 'reports/allure-results']]
        }
    }
}
