from model.model_controller import Model


def test_topics_are_reached_through_the_model(example_data):
    result = Model(example_data).example.get_ratio()

    assert result.index.tolist() == [2023, 2024, 2025]
