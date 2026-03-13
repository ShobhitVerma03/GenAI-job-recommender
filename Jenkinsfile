pipeline {
    agent any

    environment {
        IMAGE_NAME = 'job-recommender-app'
        CONTAINER_NAME = 'job-app'
        
        // Note: We no longer need AWS ECR configurations or EC2_PUBLIC_IP
        // because we are deploying directly on the Jenkins server.
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                script {
                    echo "Building Docker image: ${IMAGE_NAME}:latest"
                    sh "docker build -t ${IMAGE_NAME}:latest ."
                }
            }
        }

        stage('Deploy Locally') {
            steps {
                script {
                    // Grab Groq Key from Jenkins Secrets
                    withCredentials([string(credentialsId: 'groq-key', variable: 'GROQ_API_KEY')]) {
                        sh """
                        # Stop and remove existing container if it exists
                        docker stop ${CONTAINER_NAME} || true
                        docker rm ${CONTAINER_NAME} || true
                        
                        # Run new container with API Key, exposing port 8501
                        echo "Starting new container..."
                        docker run -d -p 8501:8501 --name ${CONTAINER_NAME} \
                            -e GROQ_API_KEY="\${GROQ_API_KEY}" \
                            ${IMAGE_NAME}:latest
                        """
                    }
                }
            }
        }
    }
}