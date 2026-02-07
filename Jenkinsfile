pipeline {
    agent any

    stages {
        stage('Build') {
            steps {
                echo 'Building dokcer image'
                sh 'docker build -t gist-api .'
            }
        }
        stage('Test') {
            steps {
                echo 'running test cases'
                sh 'docker run -t gist-api pytest ...'
            }
        }
        stage('docker push') {
            steps {
                // sh 'docker login '
                sh 'docker tag gitst-api:latest gist-api:commitid'
                sh 'docker push gist-api:commitid'
            }
        }
        stage('k8s deploy') {
            steps {
                // sed -e deployment.deployment.ayml "gist-api:latest, gist-api:commitid"
                sh 'kubectl apply -f deployment/'
            }
        }
    }
}