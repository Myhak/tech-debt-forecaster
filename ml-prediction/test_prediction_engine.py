from prediction_engine import predict_debt

def test_predict_debt():
    event = {"payload": {"pr_merge_time_sec": 100000}}
    result = predict_debt(event)
    
    assert "td_30d" in result
    assert "risk" in result
    assert isinstance(result["td_30d"], float)