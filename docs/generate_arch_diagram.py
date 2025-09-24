from diagrams import Diagram, Cluster
from diagrams.onprem.queue import Kafka
from diagrams.k8s.compute import Pod

with Diagram("Tech Debt Forecasting System", filename="docs/arch", show=False):
    with Cluster("Microservices"):
        collector = Pod("Data Collector")
        ml = Pod("ML Prediction")
        rec = Pod("Recommendation")
        dash = Pod("Dashboard")
    
    kafka = Kafka("Kafka")
    
    collector >> kafka
    kafka >> ml
    ml >> kafka
    kafka >> rec
    rec >> dash
