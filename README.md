# 🚀 Booster Pack Project  
*Centralized Log Monitoring and Cloud Resource Management for SMEs*  

![GitHub stars](https://img.shields.io/github/stars/Mangesh-Bhattacharya/canarie-aws-cloud-threat-intelligence-project?style=flat&color=yellow)
![GitHub forks](https://img.shields.io/github/forks/Mangesh-Bhattacharya/canarie-aws-cloud-threat-intelligence-project?style=flat&color=orange)
![GitHub contributors](https://img.shields.io/github/contributors/Mangesh-Bhattacharya/canarie-aws-cloud-threat-intelligence-project?style=flat&color=blue)
![GitHub last commit](https://img.shields.io/github/last-commit/Mangesh-Bhattacharya/canarie-aws-cloud-threat-intelligence-project?color=brightgreen)
![GitHub License](https://img.shields.io/github/license/Mangesh-Bhattacharya/canarie-aws-cloud-threat-intelligence-project?color=lightgrey)
![Docker](https://img.shields.io/badge/Docker-Enabled-blue)
![AWS](https://img.shields.io/badge/Deployed%20on-AWS-orange)
![Python](https://img.shields.io/badge/Python-3.10+-yellow)
![ELK Stack](https://img.shields.io/badge/ELK-Stack-success)
[![Security Scan](https://github.com/Mangesh-Bhattacharya/canarie-aws-cloud-threat-intelligence-project/actions/workflows/security.yml/badge.svg)](https://github.com/Mangesh-Bhattacharya/canarie-aws-cloud-threat-intelligence-project/actions/workflows/security.yml)

---

<p align="center">
  <img src="https://www.canarie.ca/wp-content/themes/canarie/img/logo.png" alt="CANARIE" height="60" />
  &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
  <img src="https://ameyacloud.in/wp-content/uploads/2021/05/cropped-Ameya-white-300x83.png" alt="Ameya Cloud Solutions Inc." height="60" />
</p>

---

## 🧩 Overview  

**Booster Pack** is a collaborative project between **Ameya Cloud Solutions** and **CANARIE** designed to help **Small and Medium Enterprises (SMEs)** monitor, manage, and secure their system resources using **AWS Cloud** and the **ELK Stack** (Elasticsearch, Logstash, Kibana).  

This solution provides **real-time observability**, **AI-driven log analytics**, and **automated alerting**, giving businesses the ability to detect performance issues and security anomalies before they impact operations.  

🔗 **GitHub Repository:** [github.com/your-username/booster-pack-project](https://github.com/your-username/booster-pack-project)

---

## 🧠 Problem Statement  

SMEs often struggle to efficiently manage system logs due to limited automation and resources, leading to delayed response times and revenue loss.  
The **Booster Pack Project** provides a **cost-effective, scalable, and automated** monitoring solution leveraging **AWS** and **open-source tools** to enhance system visibility and operational resilience.

---

## 💡 Solution Architecture  

The architecture integrates log collection, processing, visualization, and alerting within AWS infrastructure using Fluent Bit and the ELK Stack.

### 🏗️ System Architecture Diagram  

<img width="1536" height="1024" alt="image" src="https://github.com/user-attachments/assets/4d620f38-bb2a-42e5-aab2-5a15df3b488e" />


*Fluent Bit agents forward application logs into AWS, where Logstash parses and sends them to Elasticsearch for indexing. Kibana visualizes the data in real-time for end users.*

### 🔄 Workflow  

1. **Fluent Bit Agents:** Collect logs from servers, applications, and endpoints.  
2. **Logstash:** Parses, filters, and enriches log data before ingestion.  
3. **Elasticsearch:** Indexes and stores structured data for search and analysis.  
4. **Kibana:** Provides real-time visualizations and dashboards.  
5. **AWS Infrastructure:** EC2 hosts the stack, S3 manages backup storage, VPC ensures isolation, and IAM enforces access control.  

---

## ⚙️ Key Features  

✅ **Centralized Log Aggregation** — Collects logs from multiple AWS and on-prem sources.  
✅ **Real-Time Dashboards** — View infrastructure health, errors, and anomalies instantly.  
✅ **Custom Alerts** — Trigger alerts via email, Slack, or API when defined thresholds are breached.  
✅ **Automation Ready** — Deployed through **Docker** and **Ansible** for consistent environments.  
✅ **Compliance-Driven** — Supports policies under **NIST** and **GDPR** frameworks.  
✅ **AI Extensions (Future Scope)** — Integrate ML models for anomaly detection and predictive analysis.  

---

## 🧰 Tech Stack  

| Category | Tools & Technologies |
|-----------|----------------------|
| **Cloud** | AWS (EC2, S3, VPC, IAM) |
| **Monitoring Stack** | Elasticsearch, Logstash, Kibana, Fluent Bit |
| **Automation** | Ansible, Docker |
| **Programming** | Python, Bash, YAML |
| **Analytics** | Pandas, NumPy, Matplotlib |
| **Security Frameworks** | NIST, GDPR |
| **CI/CD (Optional)** | GitHub Actions |

---

## 🧪 Getting Started  

1️⃣ **Clone the Repository:**  
```bash
git clone https://github.com/your-username/booster-pack-project.git
cd booster-pack-project
````

2️⃣ **Deploy Containers:**

```bash
docker-compose up -d
```

3️⃣ **Configure Log Sources:**
Update your log inputs in `logstash.conf`.

4️⃣ **Access Kibana Dashboard:**

```bash
http://localhost:5601
```

---

## 📊 Use Cases

* Cloud Infrastructure Monitoring
* Application Performance Analytics
* Security Event Tracking (SIEM)
* Threat Detection and Incident Response
* Business Intelligence & Log Insights
* IoT Telemetry Visualization

---

## 🧭 Roadmap

* [ ] Add AI/ML-driven anomaly detection
* [ ] Integrate Azure Sentinel support
* [ ] Develop dynamic dashboard templates
* [ ] Enable data streaming with AWS Kinesis

---

## 📜 License

Licensed under [LICENSE.md](LICENSE.md) in accordance with **CANARIE’s open-use guidelines**.

---

## 👥 Authors

* **Ameya Cloud Solutions**
* **CANARIE**

---

## 🙌 Acknowledgments

Special thanks to the open-source community and contributors behind **Elasticsearch**, **Logstash**, **Kibana**, and **Fluent Bit** for enabling powerful and accessible observability solutions.

---

