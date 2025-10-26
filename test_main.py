import unittest
from unittest.mock import patch, MagicMock, call
from main import Calculator, CalculatorUI


class TestCalculator(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()

    def test_calculator_initialization(self):
        self.assertIsInstance(self.calculator, Calculator)

    def test_add_returns_true(self):
        self.assertTrue(self.calculator.add(2.0, 3.0))

    def test_subtract_does_nothing(self):
        self.assertIsNone(self.calculator.subtract(5.0, 2.0))

    def test_multiply_does_nothing(self):
        self.assertIsNone(self.calculator.multiply(4.0, 6.0))

    def test_divide_does_nothing(self):
        self.assertIsNone(self.calculator.divide(10.0, 2.0))

    def test_getResult_returns_none(self):
        self.assertIsNone(self.calculator.getResult())

    def test_clear_does_nothing(self):
        self.assertIsNone(self.calculator.clear())


class TestCalculatorUI(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()
        self.calculator_ui = CalculatorUI(self.calculator)

    def test_calculatorui_initialization_with_calculator(self):
        self.assertIsInstance(self.calculator_ui, CalculatorUI)
        self.assertIsInstance(self.calculator_ui.calculator, Calculator)

    def test_calculatorui_initialization_without_calculator(self):
        ui = CalculatorUI()
        self.assertIsInstance(ui, CalculatorUI)

    def test_calculator_attribute_setting_in_main(self):
        ui = CalculatorUI()
        self.assertIsNone(getattr(ui, 'calculator', None))

    def test_start_does_nothing(self):
        self.assertIsNone(self.calculator_ui.start())

    def test_showMenu_does_nothing(self):
        self.assertIsNone(self.calculator_ui.showMenu())

    def test_getNumberInput_returns_none(self):
        self.assertIsNone(self.calculator_ui.getNumberInput("Enter a number: "))

    def test_performCalculation_does_nothing(self):
        self.assertIsNone(self.calculator_ui.performCalculation("add"))

    @patch('main.CalculatorUI.start')
    def test_main_execution_calls_start(self, mock_start):
        with patch('main.CalculatorUI.__init__', return_value=None) as mock_init:
            try:
                import main  # Re-import to execute the main block.
            except Exception as e:
                pass
            self.assertTrue(mock_start.called)

    @patch('main.CalculatorUI.start')
    def test_main_execution_handles_type_error(self, mock_start):
        with patch('main.CalculatorUI.__init__', side_effect=TypeError) as mock_init:
            try:
                import main  # Re-import to execute the main block.
            except Exception as e:
                pass

            self.assertTrue(mock_start.called)

    def test_getResult_returns_none(self):
        calculator = Calculator()
        self.assertIsNone(calculator.getResult())