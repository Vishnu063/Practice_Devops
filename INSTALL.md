# Ubuntu EC2 installation guide

Use a disposable Ubuntu 24.04 LTS (or 22.04 LTS) server. These commands are for a fresh host, not production. Other Ubuntu releases may lack vendor packages. Check before installing:

```bash
cat /etc/os-release
uname -m
free -h
df -h /
```

Recommended: 2 vCPU / 4 GiB RAM for single-node labs; 4 vCPU / 8–16 GiB for multi-node kind or concurrent services, 30–50 GiB disk. These are estimates, not guarantees. EC2 and storage may incur charges. Run one lab at a time.

## 1. Base tools (all incidents)

```bash
sudo apt-get update
sudo apt-get install -y git python3 python3-venv python3-pip make curl wget unzip ca-certificates gnupg jq procps iproute2 iputils-ping dnsutils netcat-openbsd lsof sqlite3 cron shellcheck
git --version
python3 --version
sqlite3 --version
ss -lnt
```

Cron drills emulate the scheduler; no system crontab changes are required.

## 2. Docker Engine and Compose v2

If Docker already works, skip installation. Do not mix Ubuntu docker.io packages with Docker CE packages. For a fresh Ubuntu host use the official repository:

```bash
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc
. /etc/os-release
echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu ${UBUNTU_CODENAME:-$VERSION_CODENAME} stable" | sudo tee /etc/apt/sources.list.d/docker.list >/dev/null
sudo apt-get update
sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
sudo systemctl enable --now docker
sudo usermod -aG docker "$USER"
```

Log out of SSH and reconnect before running these checks. Docker group membership is effectively root access; only grant it on your dedicated practice host.

```bash
docker version
docker compose version
docker context show
docker run --rm hello-world
```

Docs: https://docs.docker.com/engine/install/ubuntu/

## 3. Kubernetes: kind and kubectl

The native Kubernetes labs create their own kind clusters; do not install kubeadm, k3s or EKS for these labs. Download the official kind release for your CPU architecture. Example pinned release (not a claim of latest):

```bash
ARCH=$(dpkg --print-architecture)
case "$ARCH" in amd64|arm64) ;; *) echo "Unsupported architecture"; exit 1;; esac
TMP=$(mktemp -d)
curl -fL "https://kind.sigs.k8s.io/dl/v0.27.0/kind-linux-$ARCH" -o "$TMP/kind"
# Compare SHA256 with the official release before installing.
sha256sum "$TMP/kind"
```

Compare against https://github.com/kubernetes-sigs/kind/releases/tag/v0.27.0 then:

```bash
sudo install -m 0755 "$TMP/kind" /usr/local/bin/kind
kind version
KVER=v1.32.2
curl -fL "https://dl.k8s.io/release/$KVER/bin/linux/$ARCH/kubectl" -o "$TMP/kubectl"
curl -fL "https://dl.k8s.io/release/$KVER/bin/linux/$ARCH/kubectl.sha256" -o "$TMP/kubectl.sha256"
(cd "$TMP" && echo "$(cat kubectl.sha256)  kubectl" | sha256sum --check) && sudo install -m 0755 "$TMP/kubectl" /usr/local/bin/kubectl
kubectl version --client
rm -r "$TMP"
```

These example versions match the kind v0.27 default Kubernetes minor; older training versions are not recommended for production. For newer versions use matching supported releases (kubectl within one minor of API server). Docs: https://kind.sigs.k8s.io/docs/user/quick-start/ and https://kubernetes.io/docs/tasks/tools/install-kubectl-linux/

Optional isolated smoke test:

```bash
KCFG=$(mktemp)
kind create cluster --name install-smoke --kubeconfig "$KCFG"
kubectl --kubeconfig "$KCFG" get nodes
kind delete cluster --name install-smoke --kubeconfig "$KCFG"
rm -f "$KCFG"
```

## 4. Helm (incident 063)

```bash
ARCH=$(dpkg --print-architecture)
HVER=v3.17.3
TMP=$(mktemp -d)
curl -fL "https://get.helm.sh/helm-$HVER-linux-$ARCH.tar.gz" -o "$TMP/helm.tar.gz"
curl -fL "https://get.helm.sh/helm-$HVER-linux-$ARCH.tar.gz.sha256sum" -o "$TMP/checksum"
(cd "$TMP" && echo "$(awk '{print $1}' checksum)  helm.tar.gz" | sha256sum --check) && tar -xzf "$TMP/helm.tar.gz" -C "$TMP" && sudo install -m 0755 "$TMP/linux-$ARCH/helm" /usr/local/bin/helm
helm version
rm -r "$TMP"
```

Example Helm 3 release for the training chart; see https://helm.sh/docs/intro/install/ for supported versions.

## 5. Terraform (065–074)

```bash
curl -fsSL https://apt.releases.hashicorp.com/gpg | sudo gpg --dearmor -o /usr/share/keyrings/hashicorp-archive-keyring.gpg
. /etc/os-release
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/hashicorp-archive-keyring.gpg] https://apt.releases.hashicorp.com ${UBUNTU_CODENAME:-$VERSION_CODENAME} main" | sudo tee /etc/apt/sources.list.d/hashicorp.list
sudo apt-get update
sudo apt-get install -y terraform
terraform version
```

Requires >=1.5. Local labs do not provision AWS. Docs: https://developer.hashicorp.com/terraform/install

## 6. AWS CLI v2 (optional live exercises 146–148)

```bash
case "$(uname -m)" in x86_64) AWS_ARCH=x86_64;; aarch64) AWS_ARCH=aarch64;; *) echo "Unsupported architecture"; exit 1;; esac
TMP=$(mktemp -d)
curl -fL "https://awscli.amazonaws.com/awscli-exe-linux-$AWS_ARCH.zip" -o "$TMP/awscliv2.zip"
unzip -q "$TMP/awscliv2.zip" -d "$TMP"
sudo "$TMP/aws/install"
aws --version
rm -r "$TMP"
```

For an existing CLI v2 installation use the vendor update instructions. Verify the installer signature using https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html before executing on sensitive hosts. Prefer an authorized sandbox EC2 IAM role or IAM Identity Center profile (`aws configure sso`). Do not store keys in Git. Optional read-only check: `aws sts get-caller-identity`. Never share the account output publicly.

## 7. Prometheus and Grafana (076–077)

No separate installation needed: the Compose runner pulls the images. From repository root:

```bash
native/compose start 76
native/compose dc ps
native/compose dc port prom 9090
native/compose cleanup
native/compose start 77
native/compose dc port grafana 3000
native/compose cleanup
```

For browser access before cleanup, use SSH local forwarding to the displayed loopback port. Do not open monitoring ports to the internet.

## 8. Jenkins (optional actual controller)

101–130 are local drills and do not require Jenkins. For optional pipeline practice on a dedicated Docker host:

```bash
docker run -d --name practice-jenkins -p 127.0.0.1:8080:8080 -v practice-jenkins-home:/var/jenkins_home jenkins/jenkins:lts-jdk21
docker logs practice-jenkins
docker exec practice-jenkins cat /var/jenkins_home/secrets/initialAdminPassword
```

Keep the password private. From your laptop: `ssh -N -L 8080:127.0.0.1:8080 ubuntu@YOUR_EC2_HOST`, then visit http://localhost:8080. Install suggested plugins and configure a disposable Linux agent with Git, Bash, Python and procps and the label required by Jenkinsfile. The controller alone does not supply the agent dependencies. Do not mount the Docker socket into Jenkins. Stop with `docker stop practice-jenkins`; restart with `docker start practice-jenkins`. GitHub Actions requires no local installation; use the included workflow on GitHub.

## 9. Start practicing

```bash
git clone https://github.com/Vishnu063/Practice_Devops.git
cd Practice_Devops
./lab list
native/linux start 1
native/linux verify
native/linux cleanup
```

If already cloned, use `git pull --ff-only` instead of cloning again (after saving local work). See [FIELD.md](FIELD.md) for each native driver and [TESTING.md](TESTING.md) for test limitations. Do not run all installers or all labs blindly. The offline console needs only base tools. The commands in this guide have not been executed on your EC2 server.
