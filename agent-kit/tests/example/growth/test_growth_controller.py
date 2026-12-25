from model.example.growth.growth_controller import Growth


def test_get_numerator_growth(example_data, recorder):
    recorder(Growth(example_data).get_numerator_growth())
