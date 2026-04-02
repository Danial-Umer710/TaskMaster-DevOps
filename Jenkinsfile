pipeline {
    agent any

    stages {
        stage('Cleanup') {
            steps {
                echo 'Cleaning up old containers...'
                sh 'docker compose down || true'
            }
        }

        stage('Build & Deploy') {
            steps {
                echo 'Building and starting TaskMaster App...'
                // We use --build to make sure the Flask changes are captured
                sh 'docker compose up -d --build'
            }
        }

        stage('Health Check') {
            steps {
                echo 'Checking if the UI is alive...'
                sh 'curl -f http://localhost:80 || exit 1'
            }
        }
    }
}
