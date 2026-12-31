from model.model_controller import Model


def test_topics_are_reached_through_the_model(sample):
    assert Model(sample).score.get_ranking().index.tolist() == ["A", "C", "B"]
