#
#
########################################################################
#
#
###### Ameya Cloud Solutions - Booster Pack Project ######
###### CEO Ganesan Vertiselvan      ######
###### Proj. Mgr. Pankaj Kaushika   ######
###### DS-Int. Mangesh Bhattachayra ######
#
#
########################################################################
# Automating Elasticsearch, Logstash, Kibana stack on Windows or Linux machine using Docker.

"""
Program to Automate ELK Stack Deployment using Docker

This program provides a function to automate the deployment of the ELK (Elasticsearch, Logstash, Kibana) stack on any Linux or Windows machine using Docker.

Prerequisites:
- Docker must be installed on the machine.
- Sufficient resources (CPU, memory, disk space) should be available for running the ELK stack.

"""

import subprocess
import logging

def automate_elk_stack_deployment() -> bool:
    """
    Automate ELK Stack Deployment using Docker

    This function automates the deployment of the ELK (Elasticsearch, Logstash, Kibana) stack on any Linux or Windows machine using Docker.

    Returns:
    bool: True if the deployment is successful, False otherwise.

    Examples:
    >>> automate_elk_stack_deployment()
    True
    """
    try:
        logging.info("Starting ELK stack deployment...")
        
        # Pulling the latest ELK stack Docker images
        subprocess.run(["docker", "pull", "docker.elastic.co/elasticsearch/elasticsearch:7.15.0"])
        subprocess.run(["docker", "pull", "docker.elastic.co/logstash/logstash:7.15.0"])
        subprocess.run(["docker", "pull", "docker.elastic.co/kibana/kibana:7.15.0"])
        
        # Running Elasticsearch container
        subprocess.run(["docker", "run", "-d", "--name", "elasticsearch", "-p", "9200:9200", "-p", "9300:9300", "docker.elastic.co/elasticsearch/elasticsearch:7.15.0"])
        
        # Running Logstash container
        subprocess.run(["docker", "run", "-d", "--name", "logstash", "-p", "5000:5000", "-v", "/path/to/logstash.conf:/usr/share/logstash/pipeline/logstash.conf", "docker.elastic.co/logstash/logstash:7.15.0"])
        
        # Running Kibana container
        subprocess.run(["docker", "run", "-d", "--name", "kibana", "-p", "5601:5601", "docker.elastic.co/kibana/kibana:7.15.0"])
        
        logging.info("ELK stack deployment completed successfully.")
        return True
    except Exception as e:
        logging.error(f"An error occurred during ELK stack deployment: {e}")
        return False

if __name__ == "__main__":
    if automate_elk_stack_deployment():
        print("ELK stack deployed successfully.")
    else:
        print("Failed to deploy ELK stack.")
