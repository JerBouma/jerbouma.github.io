from model.example.example_controller import Example


def test_get_ratio(example_data, recorder):
    recorder(Example(example_data).get_ratio())


def test_growth_is_part_of_the_topic(example_data):
    result = Example(example_data).get_numerator_growth()

    assert result.index.tolist() == [2023, 2024, 2025]
