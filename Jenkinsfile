pipeline {
  agent { label 'linux' }
  options { timeout(time: 20, unit: 'MINUTES'); disableConcurrentBuilds() }
  parameters {
    string(name: 'DRILL', defaultValue: 'all', description: 'all for regression or 101 through 130 for a disposable fault demonstration')
  }
  stages {
    stage('Incident regression') {
      when { expression { params.DRILL == 'all' } }
      steps { sh 'bash tools/ci.sh' }
    }
    stage('Reproduce one incident') {
      when { expression { params.DRILL != 'all' } }
      steps { sh 'python3 tools/reproduce.py "$DRILL"' }
    }
  }
}
