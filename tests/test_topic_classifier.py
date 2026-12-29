from app.services.topic_classifier import TopicClassifier

def test_classifier_detects_data_engineering():
    tags = TopicClassifier().classify("Kafka and Spark pipelines are important for data platforms")
    assert "DataEngineering" in tags

def test_classifier_respects_requested_tags():
    tags = TopicClassifier().classify("random text", ["#AI", "Cloud Architecture"])
    assert tags == ["AI", "CloudArchitecture"]
