pipeline {
    agent any

    environment {
        AWS_REGION     = 'ap-south-1'
        ECR_REPO_NAME  = 'schemesathi'
        APP_CONTAINER  = 'schemesathi'
        APP_DIR        = '/home/ubuntu/schemesathi'
        APP_PORT       = '5001'
        GIT_REPO_URL   = 'https://github.com/rvamshi526-hub/schemesathi.git'
        GIT_BRANCH     = 'main'
    }

    stages {
        stage('Checkout') {
            steps {
                git branch: "${GIT_BRANCH}", url: "${GIT_REPO_URL}"
                script {
                    env.IMAGE_TAG = sh(script: 'git rev-parse --short HEAD', returnStdout: true).trim()
                }
            }
        }

        stage('Build & Push to ECR') {
            steps {
                withCredentials([string(credentialsId: 'aws-account-id', variable: 'AWS_ACCOUNT_ID')]) {
                    sh '''
                        set -e
                        ECR_REGISTRY="${AWS_ACCOUNT_ID}.dkr.ecr.${AWS_REGION}.amazonaws.com"
                        IMAGE_URI="${ECR_REGISTRY}/${ECR_REPO_NAME}"

                        aws ecr get-login-password --region ${AWS_REGION} | docker login --username AWS --password-stdin ${ECR_REGISTRY}
                        docker build -t ${IMAGE_URI}:${IMAGE_TAG} -t ${IMAGE_URI}:latest .
                        docker push ${IMAGE_URI}:${IMAGE_TAG}
                        docker push ${IMAGE_URI}:latest
                    '''
                }
            }
        }

        stage('Deploy to EC2') {
            steps {
                withCredentials([
                    string(credentialsId: 'aws-account-id', variable: 'AWS_ACCOUNT_ID'),
                    string(credentialsId: 'schemesathi-ec2-host', variable: 'EC2_HOST'),
                    sshUserPrivateKey(credentialsId: 'schemesathi-ec2-ssh', keyFileVariable: 'SSH_KEY', usernameVariable: 'SSH_USER')
                ]) {
                    sh '''
                        set -e
                        ECR_REGISTRY="${AWS_ACCOUNT_ID}.dkr.ecr.${AWS_REGION}.amazonaws.com"
                        IMAGE_URI="${ECR_REGISTRY}/${ECR_REPO_NAME}:${IMAGE_TAG}"
                        ECR_PASSWORD=$(aws ecr get-login-password --region ${AWS_REGION})

                        ssh -i "${SSH_KEY}" -o StrictHostKeyChecking=accept-new ${SSH_USER}@${EC2_HOST} "
                            set -e
                            echo '${ECR_PASSWORD}' | sudo docker login --username AWS --password-stdin ${ECR_REGISTRY} &&
                            sudo docker pull ${IMAGE_URI} &&
                            sudo docker rm -f ${APP_CONTAINER} || true &&
                            sudo docker run -d --name ${APP_CONTAINER} --restart unless-stopped \
                                --env-file ${APP_DIR}/.env \
                                -p ${APP_PORT}:${APP_PORT} \
                                ${IMAGE_URI} &&
                            sleep 5 &&
                            curl -sf http://127.0.0.1:${APP_PORT}/health
                        "
                    '''
                }
            }
        }
    }

    post {
        success {
            echo "SchemeSathi deployed successfully (tag: ${env.IMAGE_TAG})"
        }
        failure {
            echo "Pipeline failed - check Console Output."
        }
    }
}
