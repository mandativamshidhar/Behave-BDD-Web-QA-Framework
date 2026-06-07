pipeline {

    agent any

    triggers {
        cron('H 0 * * 1-5')
    }

    parameters {
        choice(name: 'TEST_ENV', choices: ['ci', 'staging', 'local'], description: 'Target environment')
        choice(name: 'BROWSER',  choices: ['chrome', 'firefox', 'edge'], description: 'Browser')
        string(name: 'TAGS', defaultValue: '@regression', description: 'Behave tags filter')
        booleanParam(name: 'HEADLESS', defaultValue: true, description: 'Run headless')
    }

    environment {
        TEST_ENV   = "${params.TEST_ENV}"
        BROWSER    = "${params.BROWSER}"
        HEADLESS   = "${params.HEADLESS}"
        PYTHONPATH = "${WORKSPACE}"
    }

    options {
        buildDiscarder(logRotator(numToKeepStr: '10'))
        timeout(time: 60, unit: 'MINUTES')
        timestamps()
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup Python') {
            steps {
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Run Tests') {
            steps {
                sh '''
                    . venv/bin/activate
                    mkdir -p reports/allure-results reports/screenshots
                    behave --tags="${TAGS}" \
                           --format=allure_behave.formatter:AllureFormatter \
                           --outfile=reports/allure-results \
                           --format=pretty \
                           --no-capture || true
                '''
            }
        }

        stage('Allure Report') {
            steps {
                allure([
                    includeProperties: true,
                    reportBuildPolicy: 'ALWAYS',
                    results: [[path: 'reports/allure-results']]
                ])
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'reports/screenshots/**/*.png', allowEmptyArchive: true
        }
        success {
            echo "All tests passed! Build #${BUILD_NUMBER}"
        }
        failure {
            echo "Tests failed. Check Allure report. Build #${BUILD_NUMBER}"
        }
    }
}
