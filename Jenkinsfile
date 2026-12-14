// Pipeline CI/CD de l'API Tâches — TP Jenkins n°3
pipeline {
    agent any

    options {
        timestamps()                                    // heure sur chaque ligne de log
        buildDiscarder(logRotator(numToKeepStr: '10'))  // garder 10 builds par branche
        disableConcurrentBuilds()                       // un seul build à la fois par branche
    }

    environment {
        STAGING_DIR = '/opt/integ_continue/staging/api-taches'
    }

    stages {
        stage('Informations') {
            steps {
                echo "Branche : ${env.BRANCH_NAME} | Build : #${env.BUILD_NUMBER}"
                sh 'git log -1 --pretty="Commit : %h | Auteur : %an <%ae> | Message : %s"'
            }
        }

        stage('Installation') {
            steps {
                sh '''
                    python3 -m venv .venv
                    . .venv/bin/activate
                    pip install --quiet --upgrade pip
                    pip install --quiet -r requirements.txt
                '''
            }
        }

        stage('Qualité du code') {
            steps {
                sh '. .venv/bin/activate && flake8 app tests'
            }
        }

        stage('Tests') {
            steps {
                sh '. .venv/bin/activate && mkdir -p rapports && pytest -v --junitxml=rapports/tests.xml'
            }
            post {
                always {
                    junit 'rapports/tests.xml'
                }
            }
        }

        stage('Paquet') {
            steps {
                sh "mkdir -p dist && tar -czf dist/api-taches-${env.BRANCH_NAME.replace('/', '-')}-${env.BUILD_NUMBER}.tar.gz app requirements.txt"
                archiveArtifacts artifacts: 'dist/*.tar.gz', fingerprint: true
            }
        }

        stage('Test de fumée') {
            when { branch 'main' }
            steps {
                sh '''
                    . .venv/bin/activate
                    uvicorn app.main:app --host 127.0.0.1 --port 8001 &
                    PID=$!
                    trap "kill $PID" EXIT
                    sleep 4
                    python3 -c "import urllib.request; print(urllib.request.urlopen('http://127.0.0.1:8001/health').read().decode())"
                '''
            }
        }

        stage('Déploiement staging') {
            when { branch 'main' }
            steps {
                sh '''
                    rm -rf "$STAGING_DIR"
                    mkdir -p "$STAGING_DIR"
                    cp -r app requirements.txt "$STAGING_DIR"/
                    echo "Version déployée le $(date '+%d/%m/%Y %H:%M') - commit $GIT_COMMIT - build #$BUILD_NUMBER" > "$STAGING_DIR/VERSION.txt"
                    cat "$STAGING_DIR/VERSION.txt"
                '''
            }
        }
    }

    post {
        success { echo "Build vert : la branche ${env.BRANCH_NAME} peut être fusionnée." }
        failure { echo "Build rouge : ouvrir la console et corriger avant toute fusion." }
    }
}
